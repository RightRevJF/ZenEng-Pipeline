"""harmony.py (749.290): harmony voices written as lines, in any key and metre, from the design's `harmony[]` (songs/DESIGN_FORM.md).

    from harmony import write
    harm, honoured = write(rec, design)        # {"harmony high": [...], "harmony low": [...]}

749.9 (songs/p62/harm68.py, song 52) made general: the bar and the beats are the record's (`bar`, `beats`), the scale at each note is
the design's key at that point, the chord tones are the record's (`bar_tones` [set per bar, or a pair for two halves], else parsed from
`bar_chords` / `chords`), and the ranges are options. The costs and rules are harm68's, unchanged:
  high: sings the words with the lead, a third to a sixth above, one line by least cost over the span (small moves and held notes cheap;
        contrary and oblique motion cheaper than similar; parallel fifths and octaves with the lead costed out; no tritone; a non-chord
        tone only on a weak short note, from the scale).
  low:  'ooh' under the lead, one note a beat at most, held while it fits; chord tones only; never a second, seventh or tritone against
        a lead note an eighth or longer.
Positions resolve through design.where / bars_of. Nothing in the engine calls this module until the maintainer wires it in."""
import re, collections
from design import where, bars_of, section_starts, DesignError
PC = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
QUAL = {"": (0, 4, 7), "m": (0, 3, 7), "7": (0, 4, 7, 10), "maj7": (0, 4, 7, 11), "m7": (0, 3, 7, 10), "sus4": (0, 5, 7), "7sus4": (0, 5, 7, 10),
        "add9": (0, 4, 7, 2), "sus2": (0, 2, 7), "dim": (0, 3, 6), "m9": (0, 3, 7, 10, 2), "9": (0, 4, 7, 10, 2), "maj9": (0, 4, 7, 11, 2), "6": (0, 4, 7, 9), "m6": (0, 3, 7, 9)}
def chord_tones(c):
    base = c.partition("/")[0]; m = re.fullmatch(r"([A-G])([b#]?)(.*)", base)
    if not m or m.group(3) not in QUAL: raise DesignError(f"chord not understood: {c!r}")
    r = (PC[m.group(1)] + {"b": -1, "#": 1, "": 0}[m.group(2)]) % 12
    return {(r + i) % 12 for i in QUAL[m.group(3)]}
MAJOR, MINOR = (0, 2, 4, 5, 7, 9, 11), (0, 2, 3, 5, 7, 8, 10)
def scale_of(key):
    name, _, mode = key.partition(" "); t = (PC[name[0]] + {"b": -1, "#": 1}.get(name[1:2], 0)) % 12
    return {(t + i) % 12 for i in (MINOR if mode.startswith("minor") else MAJOR)}
def _ic(h, l): return abs(h - l) % 12
NODE_HI = {3: 0.0, 4: 0.0, 8: 0.4, 9: 0.4, 5: 1.2, 7: 1.6}
W = dict(move=0.3, hold=0.15, contrary=0.9)
def _trans(hp, lp, h, l, linked=True):
    m = abs(h - hp); c = W["move"] * m + (2.0 if m > 4 else 0) + (6.0 if m > 7 else 0)
    if m == 0: c -= W["hold"]
    if not linked: return 0.5 * c
    dl, dh = l - lp, h - hp
    if dl and dh and (dl > 0) == (dh > 0):
        c += 0.7
        if _ic(h, l) in (0, 7) and _ic(hp, lp) == _ic(h, l): c += 25.0
    elif dl and dh: c -= W["contrary"]
    elif dl and not dh: c -= 0.3
    return c
class _Ctx:
    def __init__(self, rec, design):
        self.rec, self.design, self.B = rec, design, rec["bar"]
        self.beats = sorted(rec.get("beats") or [0]); self.split = rec.get("chord_split", self.B // 2)
        if rec.get("bar_tones"): self.tones = [x if isinstance(x, (list, tuple)) else (x, x) for x in rec["bar_tones"]]
        else:
            if rec.get("bar_chords"): bc = [x if isinstance(x, (list, tuple)) else (x, x) for x in rec["bar_chords"]]
            else:
                bc = []
                for name, _k, nb in rec["form"]:
                    for k in range(nb): c = rec["chords"][name][k].split(); bc.append((c[0], c[-1]))
            self.tones = [(chord_tones(a), chord_tones(b)) for a, b in bc]
        self.turns = sorted((where(t["at"], rec)["tick"], scale_of(t["to"])) for t in design.get("key", {}).get("turns", []))
        self.home = scale_of(design.get("key", {}).get("start", "C major"))
    def tones_at(self, t):
        a, b = self.tones[min(len(self.tones) - 1, t // self.B)]; return set(a if t % self.B < self.split else b)
    def scale_at(self, t):
        s = self.home
        for tick, sc in self.turns:
            if tick <= t: s = sc
        return s
    def on_beat(self, t): return t % self.B in self.beats
def high(ctx, span, lo=57, hi=79):
    cands = []
    for n in span:
        ct = ctx.tones_at(n["on"]); sc = ctx.scale_at(n["on"]); strong = n.get("stress") or n["dur"] >= 12 or ctx.on_beat(n["on"])
        pcs = ct if (strong or ct - sc) else (sc | ct)
        cs = [(p, NODE_HI[_ic(p, n["midi"])] + (0 if p % 12 in ct else 0.8)) for p in range(n["midi"] + 3, n["midi"] + 10)
              if lo <= p <= hi and p % 12 in pcs and _ic(p, n["midi"]) in NODE_HI]
        if not cs: cs = [(min((p for p in range(n["midi"] + 3, n["midi"] + 10) if p % 12 in ct), default=n["midi"] + 4), 5.0)]
        cands.append(cs)
    best = [{p: (c, None) for p, c in cands[0]}]
    for k in range(1, len(span)):
        a, b = span[k - 1], span[k]; linked = (a["sec"], a["line"]) == (b["sec"], b["line"]); row = {}
        for p, c in cands[k]:
            row[p] = min(((best[-1][q][0] + _trans(q, a["midi"], p, b["midi"], linked) + c, q) for q in best[-1]), key=lambda x: x[0])
        best.append(row)
    p = min(best[-1], key=lambda q: best[-1][q][0]); out = [p]
    for k in range(len(span) - 1, 0, -1): p = best[k][p][1]; out.append(p)
    return out[::-1]
def low(ctx, span, lo=55, hi=69):
    lines = collections.OrderedDict()
    for n in span: lines.setdefault((n["sec"], n["line"]), []).append(n)
    out = []; B = ctx.B
    for key, ln in lines.items():
        t0, t1 = ln[0]["on"], ln[-1]["on"] + ln[-1]["dur"]
        cuts = [t0] + [t for t in range(t0 + 1, t1) if ctx.on_beat(t)] + [t1]
        if len(cuts) > 2 and cuts[1] - cuts[0] < 12: cuts = cuts[1:]
        segs = []
        for a, b in zip(cuts, cuts[1:]):
            snd = [n for n in ln if n["on"] < b and n["on"] + n["dur"] > a]
            if snd: segs.append((a, b, snd))
        cands = []
        for a, b, snd in segs:
            ct = ctx.tones_at(a); top = min(n["midi"] for n in snd); cs = []
            for p in range(max(lo, top - 9), min(hi, top - 3) + 1):
                if p % 12 not in ct: continue
                bad = sum(1 for n in snd if n["dur"] >= 6 and _ic(n["midi"], p) in (1, 2, 6, 10, 11))
                cs.append((p, 6.0 * bad + (0 if _ic(top, p) in (3, 4, 8, 9) else 0.8)))
            if not cs:                                                    # 749.290b: the nearest chord tone under the lead within an octave, the floor widened by up to a third; else a rest
                near = [p for p in range(max(lo - 4, top - 12), top) if p % 12 in ct]
                cs = [(max(near), 6.0)] if near else [(None, 6.0)]
            cands.append(cs)
        best = [{p: (c, None) for p, c in cands[0]}]
        for k in range(1, len(segs)):
            la, lb = segs[k - 1][2][-1]["midi"], segs[k][2][0]["midi"]; row = {}
            for p, c in cands[k]:
                row[p] = min(((best[-1][q][0] + (_trans(q, la, p, lb) if p is not None and q is not None else 0) - (0.8 if q == p else 0) + c, q) for q in best[-1]), key=lambda x: x[0])
            best.append(row)
        p = min(best[-1], key=lambda q: best[-1][q][0]); ps = [p]
        for k in range(len(segs) - 1, 0, -1): p = best[k][p][1]; ps.append(p)
        ps = ps[::-1]
        for (a, b, snd), p in zip(segs, ps):
            if p is None: continue                                        # 749.290b: a rest for that beat
            if out and out[-1]["key"] == key and out[-1]["midi"] == p and out[-1]["on"] + out[-1]["dur"] == a: out[-1]["dur"] = b - out[-1]["on"]
            else: out.append(dict(on=a, dur=b - a, midi=p, key=key, sec=key[0], line=key[1], text="ooh"))
    return out
def _span(rec, entry, notes):
    if "places" in entry:                                              # several places sung as one line (one choice over all of them)
        got = {id(n): n for pl in entry["places"] for n in _span(rec, pl, notes)}
        return sorted(got.values(), key=lambda n: n["on"])
    if "lines" in entry and "sections" in entry:
        keep = {(s, li - 1) for s in entry["sections"] for li in entry["lines"]}
        return [n for n in notes if (n["sec"], n["line"]) in keep]
    bars = set(bars_of(entry, rec)) if ("at" in entry or "bars" in entry) else set(); B = rec["bar"]
    secs = set(entry.get("sections", []))
    return [n for n in notes if (n["sec"] in secs and "bars" not in entry) or n["on"] // B in bars]
def write(rec, design):
    ctx = _Ctx(rec, design)
    notes = sorted((n for n in rec["melody"]["notes"] if n.get("melisma") != "second" and n.get("first", True)), key=lambda n: n["on"])
    harm = collections.defaultdict(list); honoured = []
    for e in design.get("harmony", []):
        if e.get("job") not in ("line", "ooh") or e.get("voice") not in ("high", "low"): raise DesignError(f"harmony entry not understood: {e!r}")
        span = _span(rec, e, notes)
        if not span: raise DesignError(f"harmony entry places no sung note: {e!r}")
        o = e.get("options", {})
        if e["job"] == "line":
            ps = high(ctx, span, o.get("low", 57), o.get("high", 79))
            harm["harmony high"] += [dict(on=n["on"], dur=n["dur"], midi=p, sec=n["sec"], line=n["line"], text=n.get("text", "")) for n, p in zip(span, ps)]
        else:
            harm["harmony low"] += low(ctx, span, o.get("low", 55), o.get("high", 69))
        honoured.append((e["voice"], e["job"], sorted({n["on"] // rec["bar"] for n in span})))
    return dict(harm), honoured
