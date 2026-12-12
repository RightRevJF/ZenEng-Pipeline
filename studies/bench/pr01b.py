"""pr01b.py: PR01b, the voice kept clear with register in the formula, as the bench reads it (pr01b/PREDICTION.md, committed before this file).

analyse(rec, R) -> per-note cover and per-tick stream counts; place_cost / song_cost per channel (CLEAR, OVER).
The voice, accompaniment, drums and delta are pr01.py's, unchanged; the band and the stream links are PR01b's."""
import math, collections
from pr01 import voice, accompaniment, bpm_of, is_drums

CHANNELS = ("CLEAR", "OVER"); OF_RECORD = "CLEAR"
B2 = [dict(channel="CLEAR", breaks=[("probe", "P01_band", 1), ("probe", "P01_band", 2)], control=("probe", "P01b_N2_up", 1), tol=0.02),
      dict(channel="OVER", breaks=[("probe", "P01_fourth", 1), ("probe", "P01_fourth", 2)], control=("probe", "P01_fourth_ctrl", 1), tol=1e-9)]
B3_SIGN = None          # no claim on arousal; CoCoPops holds no parts
VEL_DEFAULT = 80        # an event with no velocity (rule file)


def hz(p):
    return 440.0 * 2 ** ((p - 69) / 12.0)


def z(f):
    return 21.4 * math.log10(4.37 * f / 1000.0 + 1.0)


def level(vel):
    return 40.0 + 40.0 * (VEL_DEFAULT if vel is None else vel) / 127.0


def reach(fa, L):
    den = 24.0 + 0.23 / (fa / 1000.0) - 0.2 * L
    return float("inf") if den <= 0 else 27.0 / den


def covers(p, q, L):
    fv, fa = hz(p), hz(q)
    if q > p: return z(fa) - z(fv) < 1.0
    return z(fv) - z(fa) < reach(fa, L)


def acc_with_vel(rec):
    """accompaniment() with each event's velocity kept (same parts, same events, same order)"""
    out = {}
    for k, ev in (rec.get("parts") or {}).items():
        if not ev or "harm" in k.lower() or any("text" in e for e in ev) or is_drums(k): continue
        es = sorted([(e["on"], e["dur"], tuple(e["p"]), e.get("vel")) for e in ev if e.get("dur", 0) > 0 and e.get("p")])
        if es: out[k] = es
    if "lead" not in rec and isinstance(rec.get("bass"), list) and rec["bass"] and "midi" in rec["bass"][0]:
        es = sorted([(e["on"], e["dur"], (e["midi"],), e.get("vel")) for e in rec["bass"] if e.get("dur", 0) > 0])
        if es: out["bass (record's bass line)"] = es
    return out


def streams(acc, delta):
    names = sorted(acc); ons = {k: sorted({e[0] for e in acc[k]}) for k in names}
    onset_set = {k: set(v) for k, v in ons.items()}
    def share(a, b):
        A = ons[a]
        if not A: return 0.0
        hit = sum(1 for t in A if any((t + d) in onset_set[b] for d in range(-delta, delta + 1)))
        return hit / len(A)
    S = {(a, b): share(a, b) for a in names for b in names if a != b}
    linked = lambda a, b: S[(a, b)] >= 0.8 or S[(b, a)] >= 0.8
    def doubling(a, b):      # the part with fewer onsets; equal counts: the later name
        na, nb = len(ons[a]), len(ons[b])
        return a if na < nb or (na == nb and a > b) else b
    edges = {frozenset((a, b)) for i, a in enumerate(names) for b in names[i + 1:] if linked(a, b)}
    drop = set()
    for d in names:
        srcs = [s for s in names if s != d and frozenset((d, s)) in edges and doubling(d, s) == d]
        apart = any(not linked(b, c) for i, b in enumerate(srcs) for c in srcs[i + 1:])
        if len(srcs) >= 2 and apart:
            best = sorted(srcs, key=lambda s: (-S[(d, s)], -len(ons[s]), s))[0]
            drop |= {frozenset((d, s)) for s in srcs if s != best}
    kept = edges - drop
    parent = {n: n for n in names}
    def find(x):
        while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for e in kept:
        a, b = sorted(e); parent[find(a)] = find(b)
    groups = collections.defaultdict(list)
    for n in names: groups[find(n)].append(n)
    return sorted(groups.values())


def analyse(rec, R):
    V = voice(rec); acc = acc_with_vel(rec)
    delta = int(math.floor(0.030 * bpm_of(rec) * 12 / 60.0))
    nxt = {k: {j: (es[j + 1] if j + 1 < len(es) else None) for j in range(len(es))} for k, es in acc.items()}
    secs = {}
    src = rec["lead"] if "lead" in rec else rec["melody"]["notes"]
    for n in src:
        if n["dur"] > 0: secs.setdefault((n["on"], n["dur"], n["midi"]), n.get("sec"))
    notes = []
    for i, (on, dur, p) in enumerate(V):
        off = on + dur; dv = (V[i + 1][2] - p) if i + 1 < len(V) else 0; by = set()
        for k, es in acc.items():
            for j, (ao, ad, ps, vel) in enumerate(es):
                if ao >= off: break
                if ao + ad <= on: continue
                L = level(vel); hit = False
                for q in ps:
                    if covers(p, q, L): hit = True; break
                    if abs(p - q) % 12 in (0, 7) and abs(on - ao) <= delta and dv != 0 and nxt[k][j] is not None:
                        q2 = min(nxt[k][j][2], key=lambda x: abs(x - q))
                        if q2 - q == dv: hit = True; break
                if hit: by.add(k); break
        notes.append(dict(on=on, dur=dur, bar=R.bar_of(on), cover=bool(by), by=sorted(by), sec=secs.get((on, dur, p))))
    groups = streams(acc, delta)
    sounding = []
    for g in groups:
        s = set()
        for k in g:
            for ao, ad, ps, vel in acc[k]: s.update(range(ao, ao + ad))
        sounding.append(s)
    for n in notes:
        n["over"] = sum(1 for t in range(n["on"], n["on"] + n["dur"]) if 1 + sum(1 for s in sounding if t in s) > 3)
    return dict(notes=notes, has_acc=bool(acc), streams=len(groups), groups=groups, parts=sorted(acc))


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


def part_cost(A, ns, part):
    """the covered share of the given notes' sung time counting only one part (the warned case's print)"""
    tot = sum(n["dur"] for n in ns)
    return None if tot <= 0 else sum(n["dur"] for n in ns if part in n["by"]) / tot
