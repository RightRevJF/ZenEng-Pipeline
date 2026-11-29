"""design_judge.py (749.300): a build judged by rules for a good line and by its design. No song is read; each score has a rule's direction.
Sources: research vector D1 part 2 (reports/research_vectors/30_D1_a_line_written_to_a_shape.md) and studies/production/song32/HOW_SONG_32_WAS_MADE.md.

    lines = {(section, line): [note, ...]} with notes {on, dur, p, stress, text}; rules = the spec's line_rules; ctx = dict(bar, beats, scale_of, kind_of, tonic, title)
    gate(lines, rules) -> None or the reason a build is dropped;  score(lines, rules, ctx) -> (total, per-score dict);  line_score(...) for one line
"""
import collections
W = dict(S1=3, S2=3, S3=3, S4=2, S5=2, S6=2, S7=2, S8=2, S9=1, S10=3, S11=2, S12=2, S13=2, S14=2, S15=2)
def _pins(rules, key, n):
    r = rules.get(f"{key[0]}:{key[1]}", {}); p = {int(k) for k in (r.get("pin") or {})}
    if r.get("seed"): p |= set(range(min(r["seed"][2], n)))
    return p
def gate(lines, rules, copies=(), registers=None, leaps=True):
    for key, v in lines.items():
        if registers:      # the design's own ranges: a returning line must sit in the range of the section it returns in (a pitch the design asks may pass)
            r = registers.get(f"{key[0]}:{key[1]}") or registers.get(key[0]); pin = _pins(rules, key, len(v))
            if r and any((n["p"] < r[1] or n["p"] > r[2]) and j not in pin for j, n in enumerate(v)): return f"outside its section's range: {key[0]} line {key[1] + 1}"
        if key in copies or not leaps: continue      # 749.305: the leap rule here was mine, not the paper's; off on the paper's route
        ps = [n["p"] for n in v]; pin = _pins(rules, key, len(ps))
        for j, (a, b) in enumerate(zip(ps, ps[1:])):
            if j in pin and j + 1 in pin: continue
            d = b - a
            if abs(d) == 6 or abs(d) > 7: return f"a leap of {abs(d)} semitones inside {key[0]} line {key[1] + 1}"
    return None
def line_scores(v, rule, ctx):
    ps = [n["p"] for n in v]; mv = [b - a for a, b in zip(ps, ps[1:])]; out = {}; bar, beats = ctx["bar"], set(ctx["beats"]); onb = lambda n: (n["on"] % bar) in beats
    lp = [(j, d) for j, d in enumerate(mv) if abs(d) >= 5 and j + 1 < len(mv)]
    if lp: out["S1"] = sum(1 for j, d in lp if 0 < abs(mv[j + 1]) <= 2 and (mv[j + 1] > 0) != (d > 0)) / len(lp)
    if mv:
        st = sum(1 for d in mv if abs(d) <= 2) / len(mv); out["S2"] = 1.0 if 0.5 <= st <= 0.8 else max(0.0, (st - 0.2) / 0.3) if st < 0.5 else max(0.0, (1.0 - st) / 0.2)
    out["S3"] = 1.0 if max(ps) - min(ps) > 2 else 0.0
    sh = rule.get("shape")
    if sh and sh["kind"] in ("climb", "arch") and min(sh["peak"], len(ps) - 1) > 0:
        pk = min(sh["peak"], len(ps) - 1); rise = ps[pk] - min(ps[:pk + 1]); up = [d for d in mv[:pk] if d > 0]
        if rise > 0 and up: out["S4"] = max(0.0, 1.0 - max(up) / rise)
    if sh:
        pk = min(sh["peak"], len(ps) - 1); out["S5"] = 0.5 * onb(v[pk]) + 0.5 * (v[pk]["dur"] >= max(n["dur"] for n in v[:-1] or v))
    stn = [n for n in v if n.get("stress")]
    if stn: out["S6"] = 1.0 if onb(stn[-1]) else 0.0
    top = max(ps); at = [j for j, p in enumerate(ps) if p == top]; pin = set(int(k) for k in (rule.get("pin") or {}))
    out["S7"] = 0.0 if all(not v[j].get("stress") and j not in pin for j in at) else 1.0
    nz = [d for d in mv if d != 0]      # S14 (749.302): direction changes between 0.3 and 0.6 of moves; S15: repeats at most a quarter of moves
    if len(mv) >= 3:
        tr = sum(1 for a_, b_ in zip(nz, nz[1:]) if (a_ > 0) != (b_ > 0)) / len(mv); out["S14"] = 1.0 if 0.3 <= tr <= 0.6 else max(0.0, tr / 0.3) if tr < 0.3 else max(0.0, (0.9 - tr) / 0.3)
        rp = sum(1 for d in mv if d == 0) / len(mv); out["S15"] = 1.0 if rp <= 0.25 else max(0.0, (0.5 - rp) / 0.25)
    last = max(j for j, p in enumerate(ps) if p == top)      # S10 (749.301): the move after the line's highest note is a step down, or the line ends on it
    out["S10"] = 1.0 if last == len(ps) - 1 or -2 <= mv[last] < 0 else 0.0
    inw = [(j, d) for j, d in enumerate(mv) if v[j].get("text") and v[j].get("text") == v[j + 1].get("text") and not v[j + 1].get("word_start")]
    if inw: out["S11"] = sum(1 for j, d in inw if not (d < -5 or (d > 0 and not v[j + 1].get("stress")))) / len(inw)
    poly = [j for j in range(len(v)) if v[j].get("stress") and ((j + 1 < len(v) and v[j + 1].get("text") == v[j].get("text")) or (j and v[j - 1].get("text") == v[j].get("text")))]
    if poly: out["S13"] = min(1.0, (sum(1 for j in poly if onb(v[j])) / len(poly)) / 0.9)
    return out
def score(lines, rules, ctx, copies=()):
    tot = collections.defaultdict(float); cnt = collections.defaultdict(int)
    for key, v in lines.items():
        if key in copies: continue
        for k, x in line_scores(v, rules.get(f"{key[0]}:{key[1]}", {}), ctx).items(): tot[k] += x; cnt[k] += 1
    t = ctx.get("title")      # S8, S9: the refrain under a designed title
    if t and t in lines:
        topc = max(n["p"] for n in lines[t]); oth = [v for k, v in lines.items() if k[0] == t[0] and k != t]
        if oth: tot["S8"] += 1.0 if any(max(n["p"] for n in v) >= topc - 2 for v in oth) else 0.0; cnt["S8"] += 1
        l2 = lines.get((t[0], 1))
        if l2 is not None: tot["S9"] += 0.0 if l2[-1]["p"] % 12 == ctx["tonic"] else 1.0; cnt["S9"] += 1
    lastk = max(lines, key=lambda k: lines[k][-1]["on"]); lv = [n["p"] for n in lines[lastk]]      # S12 (749.301): the song's last sung note is reached by step
    if len(lv) > 1: tot["S12"] += 1.0 if 0 < abs(lv[-1] - lv[-2]) <= 2 else 0.0; cnt["S12"] += 1
    per = {k: tot[k] / cnt[k] for k in tot}
    if ctx.get("paper"):      # 749.303: these four were private rules; Part XII's checklist stands in their place
        for k in ("S2", "S4", "S14", "S15"): per.pop(k, None)
    w = sum(W[k] for k in per)
    return (sum(W[k] * per[k] for k in per) / w if w else 0.0), per
def checklist(lines, ctx, copies=()):
    """749.303, Part XII's melodic contour checklist read on a build. ctx: kind_of {section: verse|refrain|chorus|bridge}, summit (section, line) or None,
    hooks {(section, line)}: the title lines and the design's hook moment. Returns {item: True|False|None}; None where the item does not apply."""
    kind = ctx["kind_of"]; mv = lambda v: [b["p"] - a["p"] for a, b in zip(v, v[1:])]
    V = [d for k, v in lines.items() if kind.get(k[0]) == "verse" for d in mv(v)]
    out = {"verse mostly by step": (sum(1 for d in V if abs(d) <= 2) / len(V) >= 0.5) if V else None}
    R = collections.OrderedDict()
    for k, v in lines.items():
        if kind.get(k[0]) in ("refrain", "chorus"): R.setdefault(k[0], []).append(any(abs(b["p"] - a["p"]) in (5, 7) and b.get("stress") for a, b in zip(v, v[1:])))
    rules = ctx.get("rules") or {}; free = collections.Counter(k[0] for k in lines if k not in copies and not (rules.get(f"{k[0]}:{k[1]}") or {}).get("shape") and not (rules.get(f"{k[0]}:{k[1]}") or {}).get("seed"))
    R = {s_: x for s_, x in R.items() if free[s_] >= 2 or any(x)}      # a refrain the design has written all but one line of is the design's: the item is read where the engine had two lines of its own
    out["each refrain leaps a 4th or 5th onto a weighted word"] = all(any(x) for x in R.values()) if R else None
    big = max(lines, key=lambda k: max([abs(d) for d in mv(lines[k])] or [0])); bigv = max([abs(d) for d in mv(lines[big])] or [0])
    at = {k for k in lines if max([abs(d) for d in mv(lines[k])] or [0]) == bigv}
    hot = set(ctx.get("hooks") or ()) | ({ctx["summit"]} if ctx.get("summit") else set()) | {k for k in lines if kind.get(k[0]) in ("refrain", "chorus")}
    out["the largest leap is in a refrain, at the hook or at the summit"] = bool(at & hot)
    top = max(n["p"] for v in lines.values() for n in v)
    out["the highest pitch is at the summit"] = (max(n["p"] for n in lines[ctx["summit"]]) == top) if ctx.get("summit") in lines else None
    turned = [any((a > 0) != (b > 0) for a, b in zip([d for d in mv(v) if d], [d for d in mv(v) if d][1:])) for k, v in lines.items() if k not in copies and len(v) >= 4]
    out["lines turn (three in four change direction)"] = (sum(turned) / len(turned) >= 0.75) if turned else None
    return out

BANDS = dict(steps=(0.394, 0.578), leaps=(0.087, 0.195), gapfill=(0.43, 0.73), tessitura=(0.44, 0.58))      # Module 0.4 (Window 51): "a melody outside them is outside melody"
def invariants(lines):
    """749.305: Module 0.4's invariants read on a build, as luthier_judge6 reads motion (a step is 1 or 2 semitones, a leap 5 or more). Returns (readings, {band: inside?})."""
    import statistics
    ps = [n["p"] for v in lines.values() for n in v]; mv = [[b["p"] - a["p"] for a, b in zip(v, v[1:])] for v in lines.values()]; iv = [d for m in mv for d in m]; n = max(1, len(iv))
    lp = [(m, k) for m in mv for k in range(len(m) - 1) if abs(m[k]) >= 5]
    r = dict(steps=sum(1 for d in iv if 1 <= abs(d) <= 2) / n, leaps=sum(1 for d in iv if abs(d) >= 5) / n, repeats=sum(1 for d in iv if d == 0) / n, thirds=sum(1 for d in iv if 3 <= abs(d) <= 4) / n,
             gapfill=(sum(1 for m, k in lp if m[k + 1] != 0 and (m[k + 1] > 0) != (m[k] > 0)) / len(lp)) if lp else 0.0, tessitura=(statistics.median(ps) - min(ps)) / max(1, max(ps) - min(ps)))
    return {k: round(v, 3) for k, v in r.items()}, {k: lo <= r[k] <= hi for k, (lo, hi) in BANDS.items()}

def old_deaths(lines, rules, ctx, copies=()):
    """749.306b: the deaths of song 32's own evaluate and the two rules drawn from its maker's hand edits (HOW_SONG_32_WAS_MADE.md section 3), on lines the design has not written.
    ctx: bar, beats, tonic, title (section, line) or None, kind_of. Returns None or the reason."""
    bar, beats = ctx["bar"], set(ctx["beats"]); off = 0; kind = ctx.get("kind_of") or {}
    designed = lambda k: bool((rules.get(f"{k[0]}:{k[1]}") or {}).get("shape")) or k == ctx.get("title")
    for k, v in lines.items():
        if k in copies or designed(k): continue
        ps = [n["p"] for n in v]; pin = _pins(rules, k, len(ps)); top = max(ps)
        if all(not v[j].get("stress") and j not in pin for j in range(len(ps)) if ps[j] == top): return f"the peak on an unstressed syllable: {k[0]} line {k[1] + 1}"
        if len(ps) >= 4 and max(ps) - min(ps) <= 2 and not pin: return f"a line that stays within a tone: {k[0]} line {k[1] + 1}"
        st = [n for n in v if n.get("stress")]
        if st and (st[-1]["on"] % bar) not in beats: off += 1
    if off > 3: return f"{off} lines end their last stress off the beat"
    t = ctx.get("title")
    if t and t in lines:
        topc = max(n["p"] for n in lines[t]); oth = [v for k, v in lines.items() if k[0] == t[0] and k != t and not designed(k)]
        if oth and not any(max(n["p"] for n in v) >= topc - 2 for v in oth): return "no walked refrain line reaches within a step of the title's top"
        l2 = lines.get((t[0], 1))
        if l2 is not None and l2[-1]["p"] % 12 == ctx["tonic"]: return "the refrain's second line ends on the tonic"
    return None
