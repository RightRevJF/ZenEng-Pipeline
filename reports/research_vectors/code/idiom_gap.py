"""Idiom gap (research vector 54, the maintainer's H2): a song-only model against the pool's own idiom.

Research code, not engine code. Reads a pool file of the form {bar, lines: [[section, line] per note],
pool: [{fp, charge, notes: [[on, dur, pitch], ...]}]} and prints, per build, the idiom-gap reading.

Events: one per note after the first in each line: (interval in semitones, capped at +-12; duration ratio to
the previous note, as a small set of classes). Two viewpoints are modelled separately and their IC summed.

Models: variable-order Markov, orders 0 to 3, PPM with Witten-Bell escape (as Window 46 describes its own).
  IC_short: the build's own notes so far (counts start empty for each build; a note is predicted, then added).
  IC_long:  the other 999 builds (pool counts minus this build's counts: leave-one-out), so "long" means the
            engine's own idiom, not an outside corpus.
Figures: n-grams of 3 to 5 events (both viewpoints) stated at least 3 times in the build; a figure's gap is the
  mean over its 2nd and later statements of (IC_long - IC_short) per event.
  With --record song.json, figures are also matched on the scale's ladder (moves in scale steps on each section's
  own scale from spec.scale and spec.scale_by, with the duration class), so a figure restated at another degree
  counts as the same figure; such figures are printed with the tag 'ladder'.
"""
import gzip, json, math, sys, collections, time, bisect

MAXO = 3
def dur_class(a, b):
    r = b / a if a else 1.0
    for lim, c in ((0.6, "s"), (0.9, "s-"), (1.12, "="), (1.7, "l-")):
        if r < lim: return c
    return "l"

def events(notes, lines):
    out = []                      # per note index: (iv, dc) or None at a line start
    for j, (on, du, p) in enumerate(notes):
        if j == 0 or lines[j] != lines[j - 1]: out.append(None); continue
        iv = max(-12, min(12, p - notes[j - 1][2])); out.append((iv, dur_class(notes[j - 1][1], du)))
    return out

class Counts:
    def __init__(self): self.c = collections.defaultdict(collections.Counter)
    def add(self, ctx, sym, k=1):
        for o in range(0, MAXO + 1):
            if o <= len(ctx): self.c[tuple(ctx[len(ctx) - o:])][sym] += k
    def prob(self, ctx, sym, alphabet, sub=None):
        """Interpolated Witten-Bell from the highest order down; sub = counts to subtract (leave-one-out)."""
        p = 1.0 / alphabet
        for o in range(0, MAXO + 1):
            if o > len(ctx): break
            key = tuple(ctx[len(ctx) - o:]); cnt = self.c.get(key)
            if not cnt: continue
            if sub is not None:
                s = sub.c.get(key, {}); cnt = {k: v - s.get(k, 0) for k, v in cnt.items() if v - s.get(k, 0) > 0}
                if not cnt: continue
            n = sum(cnt.values()); t = len(cnt); lam = n / (n + t)
            p = lam * cnt.get(sym, 0) / n + (1 - lam) * p
        return p

def ladder_steps(notes, lines, scale_of):
    """Per note (None at a line start): the move in scale steps on the section's own scale (vector 55, ladder).
    scale_of(section) -> sorted pitch classes; a note off the scale is placed on the nearest scale degree below."""
    out = []
    def idx(p, pcs):
        lad = [o * 12 + pc for o in range(0, 11) for pc in pcs]
        return bisect.bisect_right(lad, p) - 1
    for j, (on, du, p) in enumerate(notes):
        if j == 0 or lines[j] != lines[j - 1]: out.append(None); continue
        pcs = scale_of(lines[j][0]); out.append((idx(p, pcs) - idx(notes[j - 1][2], pcs), dur_class(notes[j - 1][1], du)))
    return out

def build_events(b, lines):
    ev = events(b["notes"], lines); seqs = []; cur = []
    for e in ev:
        if e is None:
            if cur: seqs.append(cur)
            cur = []
        else: cur.append(e)
    if cur: seqs.append(cur)
    return ev, seqs

def count_build(seqs):
    cs = [Counts(), Counts()]
    for s in seqs:
        for v in (0, 1):
            sym = [e[v] for e in s]
            for i, x in enumerate(sym): cs[v].add(sym[max(0, i - MAXO):i], x)
    return cs

def main(path, pick=None, record=None):
    t0 = time.time(); d = json.load(gzip.open(path)); lines = [tuple(x) for x in d["lines"]]
    scale_of = None
    if record:
        sp = json.load(open(record))["spec"]; base = sorted(sp["scale"]); by = {k: sorted(v) for k, v in (sp.get("scale_by") or {}).items()}
        scale_of = lambda sec: by.get(sec, base)
    builds = d["pool"]; per = [build_events(b, lines) for b in builds]
    pool = [Counts(), Counts()]; own = []
    for ev, seqs in per:
        cs = count_build(seqs); own.append(cs)
        for v in (0, 1):
            for k, cnt in cs[v].c.items():
                for s, n in cnt.items(): pool[v].c[k][s] += n
    A = (25, 5)
    rows = []
    for bi, (ev, seqs) in enumerate(per):
        stm = [Counts(), Counts()]; ics = []; icl = []
        for s in seqs:
            for i, e in enumerate(s):
                a = s_ic = l_ic = 0.0
                for v in (0, 1):
                    sym = [x[v] for x in s]; ctx = sym[max(0, i - MAXO):i]
                    s_ic += -math.log2(stm[v].prob(ctx, sym[i], A[v]))
                    l_ic += -math.log2(pool[v].prob(ctx, sym[i], A[v], sub=own[bi][v]))
                    stm[v].add(ctx, sym[i])
                ics.append(s_ic); icl.append(l_ic)
        # figures: 3- to 5-event n-grams stated 3+ times (positions by flat event index)
        flat = [e for s in seqs for e in s]; starts = collections.defaultdict(list)
        bounds = set(); k = 0
        for s in seqs:
            for i in range(len(s)):
                for n in (3, 4, 5):
                    if i + n <= len(s): starts[tuple(s[i:i + n])].append(k + i)
            k += len(s)
        if scale_of:
            lad = ladder_steps(builds[bi]["notes"], lines, scale_of); lseqs = []; cur = []
            for e in lad:
                if e is None:
                    if cur: lseqs.append(cur)
                    cur = []
                else: cur.append(e)
            if cur: lseqs.append(cur)
            lstarts = collections.defaultdict(list); k = 0
            for s2 in lseqs:
                for i in range(len(s2)):
                    for n in (3, 4, 5):
                        if i + n <= len(s2): lstarts[("ladder",) + tuple(s2[i:i + n])].append(k + i)
                k += len(s2)
            for g, pos in lstarts.items():
                if g not in starts: starts[g] = pos
        figs = []
        for g, pos in starts.items():
            if len(pos) < 3: continue
            later = pos[1:]; n = len(g) - (1 if g and g[0] == "ladder" else 0)
            gap = sum(icl[p + j] - ics[p + j] for p in later for j in range(n)) / (len(later) * n)
            first_long = sum(icl[pos[0] + j] for j in range(n)) / n
            figs.append((gap, first_long, len(pos), g))
        figs.sort(key=lambda f: f[0], reverse=True)
        rows.append(dict(fp=builds[bi]["fp"], mean_long=sum(icl) / len(icl), mean_short=sum(ics) / len(ics), figs=figs))
    # thresholds from the pool itself
    allgaps = sorted(f[0] for r in rows for f in r["figs"])
    T = allgaps[int(0.9 * len(allgaps))] if allgaps else 0.0
    ml = sorted(r["mean_long"] for r in rows); q1, q3 = ml[len(ml) // 4], ml[3 * len(ml) // 4]
    for r in rows: r["n_large"] = sum(1 for f in r["figs"] if f[0] >= T)
    print(f"builds {len(rows)}; seconds {time.time() - t0:.1f}; figure-gap 90th percentile T = {T:.2f} bits; mean IC_long quartiles {q1:.2f}, {q3:.2f}")
    dist = collections.Counter(min(r["n_large"], 6) for r in rows); print("builds by count of figures with gap >= T:", dict(sorted(dist.items())))
    if pick:
        r = next((r for r in rows if r["fp"] == pick), None)
        if r:
            pct = sum(1 for x in rows if x["n_large"] < r["n_large"]) / len(rows)
            print(f"pick {pick}: mean IC_long {r['mean_long']:.2f}, IC_short {r['mean_short']:.2f}, figures with gap >= T: {r['n_large']} (above {pct:.0%} of builds)")
            for f in r["figs"][:5]: print("   gap %.2f  first IC_long %.2f  stated %d  %s" % f)

if __name__ == "__main__":
    a = sys.argv[1:]; rec = None
    if "--record" in a: i = a.index("--record"); rec = a[i + 1]; del a[i:i + 2]
    main(a[0], a[1] if len(a) > 1 else None, rec)
