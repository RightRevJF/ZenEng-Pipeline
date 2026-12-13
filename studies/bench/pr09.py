"""pr09.py: PR09, a group fits the present; a line holds four, as the bench reads it (pr09/PREDICTION.md, committed before this file).

analyse(rec, R) -> the voice (one note an onset, the highest), its boundaries (rest; long note; leap of 7+ after a step), groups with
spans in seconds, and each line's group count; place_cost / song_cost per channel (GROUP_SPAN of record; OVERFULL; reported variants)."""
from pr01 import bpm_of


def quarter_bpm(rec):
    """the record's quarter tempo (rule file), mended after run 1 (RUNS.md): a print-chain record in a compound metre states "bpm" in
    dotted quarters (the engine's own convention: lib/luthier/band.py, unit 18 ticks; its MIDI writes bpm x 1.5), so x 1.5; a record
    that states no tempo has none (bpm_of's 100 is a default, not the record's), so its seconds are not read: None."""
    if not any(rec.get(k) for k in ("qbpm", "bpm", "tempo")): return None
    if "lead" not in rec and not rec.get("qbpm") and rec.get("bpm") and rec.get("metre") in ("6/8", "9/8", "12/8"):
        return 1.5 * float(rec["bpm"])
    return bpm_of(rec)

P, C = 3.0, 4                                                       # CONSTANTS.md: the heard present 3 s; working memory 4 chunks
CHANNELS = ("GROUP_SPAN", "OVERFULL", "GROUP_SPAN_P2", "OVERFULL_C3", "OVERFULL_C5"); OF_RECORD = "GROUP_SPAN"
SPAN_P = {"GROUP_SPAN": 3.0, "GROUP_SPAN_P2": 2.0}
LINE_C = {"OVERFULL": 4, "OVERFULL_C3": 3, "OVERFULL_C5": 5}
B2 = [dict(channel="GROUP_SPAN", breaks=[("probe", "P09_groups_fused", 1)], control=("probe", "P09_ctrl", 1), tol=1e-9)]
B3_SIGN = None                                                      # the page makes no claim on arousal


def voice_notes(R):
    by = {}
    for n in R.notes:                                                # sung lead notes, dur > 0 (Rec keeps those only)
        if n["on"] not in by or n["midi"] > by[n["on"]]["midi"]: by[n["on"]] = n
    return [by[t] for t in sorted(by)]


def boundaries(v):
    """kinds of boundary after note i (between i and i+1)"""
    out = []
    for i in range(len(v) - 1):
        k = []
        if v[i]["on"] + v[i]["dur"] < v[i + 1]["on"]: k.append("rest")
        nb = [v[j]["dur"] for j in (i - 1, i + 1) if 0 <= j < len(v)]
        if v[i]["dur"] >= 2.0 * sum(nb) / len(nb): k.append("long")
        if i >= 1 and abs(v[i + 1]["midi"] - v[i]["midi"]) >= 7 and 1 <= abs(v[i]["midi"] - v[i - 1]["midi"]) <= 2: k.append("leap")
        out.append(k)
    return out


def analyse(rec, R):
    v = voice_notes(R); bd = boundaries(v); qb = quarter_bpm(rec); spt = None if qb is None else 60.0 / (12.0 * qb)
    groups = []; cur = []
    for i, n in enumerate(v):
        cur.append(i)
        if i == len(v) - 1 or bd[i]:
            groups.append(cur); cur = []
    gof = {}; G = []
    for g, idx in enumerate(groups):
        a = v[idx[0]]["on"]; z = v[idx[-1]]["on"] + v[idx[-1]]["dur"]
        G.append(dict(first=a, end=z, n=len(idx), span=None if spt is None else (z - a) * spt, bars={R.bar_of(v[i]["on"]) for i in idx}))
        for i in idx: gof[v[i]["on"]] = g
    L = []
    for (sec, li), ns in R.lines():
        gs = {gof[n["on"]] for n in ns if n["on"] in gof}            # a dropped lower note at an onset belongs to that onset's group
        L.append(dict(sec=sec, line=li, groups=len(gs), bars={R.bar_of(n["on"]) for n in ns}, first=min(n["on"] for n in ns)))
    return dict(groups=G, lines=L, bpm=qb, n_voice=len(v),
                kinds={k: sum(1 for b in bd if k in b) for k in ("rest", "long", "leap")})


def _share(xs):
    return (sum(xs) / len(xs)) if xs else None


def _cost(A, ch, keep):
    if ch in SPAN_P:
        if any(g["span"] is None for g in A["groups"]): return None          # no tempo in the record: seconds not read
        return _share([1.0 if g["span"] > SPAN_P[ch] else 0.0 for g in A["groups"] if keep(g)])
    return _share([1.0 if l["groups"] > LINE_C[ch] else 0.0 for l in A["lines"] if keep(l)])


def place_cost(A, bars0, ch):
    return _cost(A, ch, lambda x: bool(x["bars"] & bars0))


def song_cost(A, ch):
    return _cost(A, ch, lambda x: True)
