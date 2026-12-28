"""Judging research, 28 Dec 2026, the 10:17 pass: the records of the second reading, part B2 (P1 with teeth; RULES_B2.md).
Building reads no object. Every line is seven notes, six of one beat and the last of two beats (every line end is marked
alike), and every line ends on degree class 2 (E), except where a form changes that (moved). Notes are C major degrees
0..13 (cents = scale + 1200 * octave), as in B1. A fresh line is a walk of six steps from {-3,-2,-1,1,2,3}; within a
record no two different lines share a run of three steps, except where a form keeps part of its pool line on purpose.

Three parts:
  T  the match table: 12 beginnings (6 pairs of pool lines 0..5, each as X Y X Y and as X Y f f) x 12 endings
     (three fresh lines and one pool line j = 0..5, returned as it was at ending line 1 or 3): 144 records of 56 notes.
  F  the forms and the limit: for each of 12 pool lines p and each distance k = 1..8, a record of nine lines (63 notes):
     line 0 is p; line k is one of five forms of p (as it was, moved, changed early, changed late, decoy) or the fresh
     control line c_p; every other line is fresh, the same fresh lines in the same order for every k and form of p.
     12 x 8 x 6 = 576 records. Also two short records per pool line for S (the price of p when new): [f1_p] and [f1_p, p].
  P  the pair (O_k, E_k; k = 3, 4): for each pool line p and distance d in {1, 4}, a record of eight lines (56 notes):
     line 0 is p; line d is O_k or E_k of p (held), O_k or E_k of q = p + 1 mod 12 (not held: the incidence control),
     or the fresh control line; every other line fresh. 12 x 2 x 9 = 216 records.
Writes records_b2.json (with each record's meta: never given to an object) and BUILD_B2.txt."""
import random, json, hashlib, os, itertools
HERE = os.path.dirname(os.path.abspath(__file__))
SCALE = [0, 200, 400, 500, 700, 900, 1100]; END = 2; STEPS = (-3, -2, -1, 1, 2, 3)
SEED = 20261228 + 1017
def runs(st, r=3): return {tuple(st[i:i + r]) for i in range(len(st) - r + 1)}
def steps_of(d): return [b - a for a, b in zip(d, d[1:])]
def walk(rng, n_steps, used, end=END, start=None, tries=20000):
    for _ in range(tries):
        st = [rng.choice(STEPS) for _ in range(n_steps)]
        if runs(st) & used: continue
        rel = [0]
        for s in st: rel.append(rel[-1] + s)
        lo, hi = min(rel), max(rel)
        if start is None:
            starts = [s0 for s0 in range(-lo, 14 - hi) if end is None or (s0 + rel[-1]) % 7 == end]
            if not starts: continue
            s0 = rng.choice(starts)
        else:
            s0 = start
            if s0 + lo < 0 or s0 + hi > 13 or (end is not None and (s0 + rel[-1]) % 7 != end): continue
        return [s0 + r for r in rel]
    raise RuntimeError("no line")
def notes_of(lines):
    out = []
    for d in lines:
        for i, x in enumerate(d): out.append([2.0 if i == 6 else 1.0, float(SCALE[x % 7] + 1200 * (x // 7)), 0.0])
    return out
def check_record(lines, allowed_pairs=()):
    """no two different lines share a run of three steps, except the declared (i, j) pairs (a form and its pool line)"""
    for i, j in itertools.combinations(range(len(lines)), 2):
        if lines[i] == lines[j] or (i, j) in allowed_pairs or (j, i) in allowed_pairs: continue
        if runs(steps_of(lines[i])) & runs(steps_of(lines[j])): return False
    return True
def fresh_set(rng, n, used0):
    used = set(used0); out = []
    for _ in range(n):
        d = walk(rng, 6, used); out.append(d); used |= runs(steps_of(d))
    return out, used
# ---------- the forms ----------
def moved(p):
    for m in (2, -2, 1, -1, 3, -3):
        q = [x + m for x in p]
        if min(q) >= 0 and max(q) <= 13: return q, m
    raise RuntimeError
def changed(rng, p, i):
    opts = [y for y in range(14) if y != p[i] and (y - p[i - 1]) in STEPS and (p[i + 1] - y) in STEPS]
    y = rng.choice(opts); q = list(p); q[i] = y; return q
def decoy(rng, p, used_other):
    st = steps_of(p); bad = {tuple(st), tuple(-s for s in st), tuple(st[::-1]), tuple(-s for s in st[::-1])}
    perms = sorted(set(itertools.permutations(st))); rng.shuffle(perms)
    for q in perms:
        if q in bad: continue
        if runs(list(q), 2) & runs(st, 2): continue           # no run of three notes' steps shared with the pool line
        if runs(list(q)) & used_other: continue
        d = [p[0]]
        for s in q: d.append(d[-1] + s)
        if min(d) < 0 or max(d) > 13: continue
        if any(d[i] == p[i] for i in range(1, 6)): continue    # first and last note equal (same start, same steps' sum)
        return d
    return None
def pair_form(rng, p, k, kind, used):
    """O_k: p's first k notes, then 7 - k new notes; E_k: 7 - k new notes, then p's last k notes (rhythm kept)"""
    for _ in range(20000):
        if kind == "O":
            st = [rng.choice(STEPS) for _ in range(7 - k)]; d = list(p[:k])
            for s in st: d.append(d[-1] + s)
            if d[-1] % 7 != END: continue
        else:
            st = [rng.choice(STEPS) for _ in range(7 - k)]; tail = p[7 - k:]
            head = [tail[0]]
            for s in reversed(st): head.insert(0, head[0] - s)
            d = head[:-1] + tail
        if min(d) < 0 or max(d) > 13: continue
        sd = steps_of(d); kept = steps_of(p[:k]) if kind == "O" else steps_of(p[7 - k:])
        newst = sd[k - 1:] if kind == "O" else sd[:7 - k]     # the steps that touch a new note
        if runs(newst) & used: continue
        if runs(newst) & runs(steps_of(p)): continue          # the new part shares no run of three steps with p
        return d
    raise RuntimeError("no pair form")
def main():
    rng = random.Random(SEED); R = {}; log = []
    # pool: 12 lines, runs globally distinct
    pool, used_pool = [], set()           # 12 pool lines, runs globally distinct, each one admitting a decoy
    while len(pool) < 12:
        d = walk(rng, 6, used_pool)
        if decoy(random.Random(0), d, set()) is None: continue
        if not all([y for y in range(14) if y != d[i] and (y - d[i - 1]) in STEPS and (d[i + 1] - y) in STEPS] for i in (1, 5)): continue
        pool.append(d); used_pool |= runs(steps_of(d))
    # ---------- T ----------
    pairs = [(0, 1), (2, 3), (4, 5), (0, 2), (1, 4), (3, 5)]
    bfresh, used_b = fresh_set(rng, 12, used_pool)
    begs = []
    for i, (a, b) in enumerate(pairs):
        begs.append(dict(name="b%02d_XYXY" % (2 * i), lines=[pool[a], pool[b], pool[a], pool[b]], holds={a: 2, b: 2}))
        begs.append(dict(name="b%02d_XYff" % (2 * i + 1), lines=[pool[a], pool[b], bfresh[2 * i], bfresh[2 * i + 1]], holds={a: 1, b: 1}))
    ends = []
    for slot in (1, 3):
        for j in range(6):
            fr, _ = fresh_set(rng, 3, used_b)
            ln = list(fr); ln.insert(slot, pool[j])
            ends.append(dict(name="e_j%d_at%d" % (j, slot), lines=ln, ret=j, slot=slot))
    for bi, b in enumerate(begs):
        for ei, e in enumerate(ends):
            lines = b["lines"] + e["lines"]; assert check_record(lines), (b["name"], e["name"])
            R["T_%s_%s" % (b["name"], e["name"])] = dict(part="T", notes=notes_of(lines),
                meta=dict(beg=bi, end=ei, ret=e["ret"], slot=e["slot"], n_held=b["holds"].get(e["ret"], 0)))
    # ---------- F ----------
    Fmeta = {}
    for pi, p in enumerate(pool):
        for _ in range(500):
            used = set(runs(steps_of(p)))
            mv, m = moved(p); ce = changed(rng, p, 1); cl = changed(rng, p, 5)
            dc = decoy(rng, p, set())
            if dc is None: raise RuntimeError("no decoy for pool %d" % pi)
            used |= runs(steps_of(dc)) | runs(steps_of(ce)) | runs(steps_of(cl))
            try: fr, used2 = fresh_set(rng, 8, used)
            except RuntimeError: continue
            ctrl, rest = fr[0], fr[1:]          # the control line and the seven fresh lines (in order)
            forms = dict(as_it_was=p, moved=mv, changed_early=ce, changed_late=cl, decoy=dc, control=ctrl)
            ok = True
            for k in range(1, 9):
                for fn, fl in forms.items():
                    lines = [p] + rest[:k - 1] + [fl] + rest[k - 1:]
                    allowed = {(0, k)} if fn in ("moved", "changed_early", "changed_late") else set()
                    if not check_record(lines, allowed): ok = False
            if ok: break
        else: raise RuntimeError("F build failed for pool %d" % pi)
        Fmeta[pi] = dict(moved_by=m, decoy_steps=steps_of(dc))
        for k in range(1, 9):
            for fn, fl in forms.items():
                lines = [p] + rest[:k - 1] + [fl] + rest[k - 1:]
                R["F_p%02d_k%d_%s" % (pi, k, fn)] = dict(part="F", notes=notes_of(lines), meta=dict(pool=pi, k=k, form=fn))
        R["S_p%02d_f1" % pi] = dict(part="S", notes=notes_of([rest[0]]), meta=dict(pool=pi, which="f1"))
        R["S_p%02d_f1p" % pi] = dict(part="S", notes=notes_of([rest[0], p]), meta=dict(pool=pi, which="f1+p"))
    # ---------- P ----------
    for pi, p in enumerate(pool):
        qi = (pi + 1) % 12; q = pool[qi]
        for _ in range(500):
            used = set(runs(steps_of(p))) | runs(steps_of(q))
            fm = {}
            for src, sl in (("held", p), ("unheld", q)):
                for k in (3, 4):
                    for kind in ("O", "E"):
                        fm["%s_%s%d" % (src, kind, k)] = pair_form(rng, sl, k, kind, used)
            for v in fm.values(): used |= runs(steps_of(v))
            try: fr, _ = fresh_set(rng, 8, used)
            except RuntimeError: continue
            ctrl, rest = fr[0], fr[1:]
            fm["control"] = ctrl
            ok = True
            for d in (1, 4):
                for fn, fl in fm.items():
                    lines = [p] + rest[:d - 1] + [fl] + rest[d - 1:7 - 1]
                    assert len(lines) == 8
                    allowed = {(0, d)} if fn.startswith("held") else set()
                    if fn.startswith("unheld"): allowed = set()
                    if not check_record(lines, allowed): ok = False
            if ok: break
        else: raise RuntimeError("P build failed for pool %d" % pi)
        for d in (1, 4):
            for fn, fl in fm.items():
                lines = [p] + rest[:d - 1] + [fl] + rest[d - 1:6]
                R["P_p%02d_d%d_%s" % (pi, d, fn)] = dict(part="P", notes=notes_of(lines), meta=dict(pool=pi, d=d, form=fn, other=qi))
    for k, r in R.items(): r["sha256"] = hashlib.sha256(json.dumps(r["notes"]).encode()).hexdigest()
    s = json.dumps(R, sort_keys=True)
    open(os.path.join(HERE, "records_b2.json"), "w").write(s)
    sha = hashlib.sha256(s.encode()).hexdigest()
    cnt = {}
    for r in R.values(): cnt[r["part"]] = cnt.get(r["part"], 0) + 1
    log.append("records_b2.json sha256 %s" % sha)
    log.append("records by part: %s" % json.dumps(cnt, sort_keys=True))
    log.append("pool lines (degrees): " + "; ".join(" ".join(map(str, p)) for p in pool))
    log.append("moved by (degrees) per pool line: " + ", ".join(str(Fmeta[i]["moved_by"]) for i in range(12)))
    # the incidence rank the build forecasts for T (no object read)
    import numpy as np
    inc = np.array([[1.0 if e["ret"] in b["holds"] else 0.0 for e in ends] for b in begs])
    I = inc - inc.mean(1, keepdims=True) - inc.mean(0, keepdims=True) + inc.mean()
    sv = np.linalg.svd(I, compute_uv=False)
    log.append("T incidence: centred singular values %s; rank at .05 of the largest: %d" % (list(np.round(sv / sv[0], 3)), int((sv > .05 * sv[0]).sum())))
    open(os.path.join(HERE, "BUILD_B2.txt"), "w").write("\n".join(log) + "\n")
    print("\n".join(log))
if __name__ == "__main__": main()
