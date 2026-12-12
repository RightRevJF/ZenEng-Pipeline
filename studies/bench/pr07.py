"""pr07.py: PR07, the beat must stay entrained, as the bench reads it (pr07/PREDICTION.md, committed before this file).

analyse(rec, R) -> for each stream (voice and parts; voice alone) the oscillator's run over the onsets, its slips and sung time;
place_cost / song_cost per channel (SLIPS, SLIPS_V). Ticks throughout; the record's beat is oh_measures.Rec.beat."""
import math

CHANNELS = ("SLIPS", "SLIPS_V"); OF_RECORD = "SLIPS"
B2 = [dict(channel="SLIPS", breaks=[("probe", "P07_line_late", 1)], control=("probe", "P05_tempo_ctrl", 1), tol=1e-9),
      dict(channel="SLIPS_V", breaks=[("probe", "P07_line_late", 1)], control=("probe", "P05_tempo_ctrl", 1), tol=1e-9)]
B3_SIGN = None          # the page makes no claim on arousal
ALPHA, BETA = 0.85, 0.1  # CONSTANTS.md (alpha of record); beta stated


def onsets(rec, R, with_parts):
    ts = {n["on"] for n in R.notes}                                  # sung lead notes, dur > 0 (Rec keeps those only)
    if with_parts:
        for k, ev in (rec.get("parts") or {}).items():
            for e in ev or []:
                if e.get("dur", 0) > 0 and "on" in e: ts.add(e["on"])
        if "lead" not in rec and isinstance(rec.get("bass"), list):
            for e in rec["bass"]:
                if e.get("dur", 0) > 0 and "on" in e: ts.add(e["on"])
    return sorted(ts)


def true_offset(R, x):
    """distance from tick x to the nearest true beat of the bar holding x, in that bar's beats, in (-1/2, 1/2]"""
    i = R.bar_of(x); s = R.bars[i][0]; bt = R.beat(s)
    u = (x - s) / bt
    return u - math.ceil(u - 0.5)


def run(R, ts, alpha=ALPHA, beta=BETA):
    """the page's oscillator: e in (-1/2, 1/2]; phi <- b + alpha e T; T <- T (1 + beta e); d after the correction"""
    if not ts: return []
    phi = float(R.bars[0][0]); T = float(R.beat(R.bars[0][0])); out = []
    for t in ts:
        k = math.ceil((t - phi) / T - 0.5); b = phi + k * T; e = (t - b) / T
        phi = b + alpha * e * T; T = T * (1.0 + beta * e)
        out.append(dict(t=t, e=e, d=true_offset(R, phi), bar=R.bar_of(t), T=T))
    return out


def slips(R, steps):
    n = len(steps); slipped = [False] * n
    i = 0                                                             # condition 1: three or more successive |e| > 1/4
    while i < n:
        if abs(steps[i]["e"]) > 0.25:
            j = i
            while j < n and abs(steps[j]["e"]) > 0.25: j += 1
            if j - i >= 3:
                for q in range(i, j): slipped[q] = True
            i = j
        else: i += 1
    bybar = {}                                                        # condition 2: every onset of a bar has |d| > 1/4
    for q, s in enumerate(steps): bybar.setdefault(s["bar"], []).append(q)
    for b, qs in bybar.items():
        if all(abs(steps[q]["d"]) > 0.25 for q in qs):
            for q in qs: slipped[q] = True
    runs = []; q = 0                                                  # a slip: a maximal run of successive slipped onsets
    while q < n:
        if slipped[q]:
            r = q
            while r < n and slipped[r]: r += 1
            runs.append((q, r)); q = r
        else: q += 1
    return slipped, runs


def sung_spans(R):
    sp = []
    for sec, ns in R.sections():
        sp.append((min(n["on"] for n in ns), max(n["on"] + n["dur"] for n in ns)))
    return sp


def in_spans(t, sp):
    return any(a <= t < b for a, b in sp)


def analyse(rec, R, alpha=ALPHA, beta=BETA):
    sp = sung_spans(R); A = dict(spans=sp, streams={})
    for ch, wp in (("SLIPS", True), ("SLIPS_V", False)):
        ts = onsets(rec, R, wp); st = run(R, ts, alpha, beta); sl, runs = slips(R, st)
        first = [st[a] for a, b in runs]
        A["streams"][ch] = dict(n_onsets=len(ts), steps=st, runs=runs,
                                sung_slips=[f for f in first if in_spans(f["t"], sp)],
                                drift=max([abs(s["d"]) for s in st if in_spans(s["t"], sp)] or [None]) if st else None)
    return A


def place_cost(A, bars0, ch):
    S = A["streams"][ch]
    if not any(s["bar"] in bars0 for s in S["steps"]): return None
    return float(sum(1 for (a, b) in S["runs"] if S["steps"][a]["bar"] in bars0))


def song_cost(A, ch):
    return float(len(A["streams"][ch]["sung_slips"]))
