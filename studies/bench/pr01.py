"""pr01.py: PR01, the voice is the protected stream, as the bench reads it (pr01/PREDICTION.md, committed before this file).

analyse(rec, R) -> per-note cover and per-tick stream counts; place_cost / song_cost per channel (CLEAR, OVER)."""
import math, collections

CHANNELS = ("CLEAR", "OVER"); OF_RECORD = "CLEAR"
B2 = [dict(channel="CLEAR", breaks=[("probe", "P01_band", 1), ("probe", "P01_band", 2)], control=("probe", "P01_band_ctrl", 1), tol=0.01),
      dict(channel="OVER", breaks=[("probe", "P01_fourth", 1), ("probe", "P01_fourth", 2)], control=("probe", "P01_fourth_ctrl", 1), tol=1e-9)]
B3_SIGN = None          # no claim on arousal; CoCoPops holds no parts


def is_drums(name):
    n = name.lower(); return "drum" in n or "kit" in n or "perc" in n


def voice(rec):
    ns = rec["lead"] if "lead" in rec else rec["melody"]["notes"]
    return sorted([(n["on"], n["dur"], n["midi"]) for n in ns if n["dur"] > 0])


def accompaniment(rec):
    """degrade.py's acc_streams(), drums left out (rule file)"""
    out = {}
    for k, ev in (rec.get("parts") or {}).items():
        if not ev or "harm" in k.lower() or any("text" in e for e in ev) or is_drums(k): continue
        es = sorted([(e["on"], e["dur"], tuple(e["p"])) for e in ev if e.get("dur", 0) > 0 and e.get("p")])
        if es: out[k] = es
    if "lead" not in rec and isinstance(rec.get("bass"), list) and rec["bass"] and "midi" in rec["bass"][0]:
        es = sorted([(e["on"], e["dur"], (e["midi"],)) for e in rec["bass"] if e.get("dur", 0) > 0])
        if es: out["bass (record's bass line)"] = es
    return out


def bpm_of(rec):
    if rec.get("qbpm"): return float(rec["qbpm"])
    if rec.get("bpm"): return float(rec["bpm"])
    t = rec.get("tempo")
    if isinstance(t, list) and t and t[0].get("quarter"): return float(t[0]["quarter"])
    return 100.0


def band(p):
    f = 440.0 * 2 ** ((p - 69) / 12.0); erb = 24.7 * (4.37 * f / 1000.0 + 1.0)
    return 12.0 * math.log2(1.0 + erb / f)


def merged_streams(acc, delta):
    names = list(acc); parent = {n: n for n in names}
    def find(x):
        while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            A, B = (acc[a], acc[b]) if len(acc[a]) <= len(acc[b]) else (acc[b], acc[a])
            byon = collections.defaultdict(list)
            for on, d, ps in B: byon[on].append(ps)
            hit = 0
            for on, d, ps in A:
                ok = False
                for t in range(on - delta, on + delta + 1):
                    for qs in byon.get(t, ()):
                        if min(abs(p - q) for p in ps for q in qs) <= 12: ok = True; break
                    if ok: break
                hit += ok
            if A and hit / len(A) >= 0.8: parent[find(a)] = find(b)
    groups = collections.defaultdict(list)
    for n in names: groups[find(n)].append(n)
    return list(groups.values())


def analyse(rec, R):
    V = voice(rec); acc = accompaniment(rec)
    delta = int(math.floor(0.030 * bpm_of(rec) * 12 / 60.0))
    notes = []
    nxt = {acc_k: {} for acc_k in acc}
    for k, es in acc.items():
        for j, e in enumerate(es): nxt[k][j] = es[j + 1] if j + 1 < len(es) else None
    for i, (on, dur, p) in enumerate(V):
        off = on + dur; B = band(p); dv = (V[i + 1][2] - p) if i + 1 < len(V) else 0; cov = False
        for k, es in acc.items():
            for j, (ao, ad, ps) in enumerate(es):
                if ao >= off: break
                if ao + ad <= on: continue
                for q in ps:
                    if abs(p - q) < B: cov = True; break
                    if abs(p - q) % 12 in (0, 7) and abs(on - ao) <= delta and dv != 0 and nxt[k][j] is not None:
                        q2 = min(nxt[k][j][2], key=lambda x: abs(x - q))
                        if q2 - q == dv: cov = True; break
                if cov: break
            if cov: break
        notes.append(dict(on=on, dur=dur, bar=R.bar_of(on), cover=cov))
    groups = merged_streams(acc, delta)
    sounding = []
    for g in groups:
        s = set()
        for k in g:
            for ao, ad, ps in acc[k]: s.update(range(ao, ao + ad))
        sounding.append(s)
    for n in notes:
        over = 0
        for t in range(n["on"], n["on"] + n["dur"]):
            if 1 + sum(1 for s in sounding if t in s) > 3: over += 1
        n["over"] = over
    return dict(notes=notes, has_acc=bool(acc), streams=len(groups), parts=sorted(acc))


def _cost(A, ns, ch):
    if not A["has_acc"] or not ns: return None
    tot = sum(n["dur"] for n in ns)
    if tot <= 0: return None
    if ch == "CLEAR": return sum(n["dur"] for n in ns if n["cover"]) / tot
    return sum(n["over"] for n in ns) / tot


def place_cost(A, bars0, ch):
    return _cost(A, [n for n in A["notes"] if n["bar"] in bars0], ch)


def song_cost(A, ch):
    return _cost(A, A["notes"], ch)
