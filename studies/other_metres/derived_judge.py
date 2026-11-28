"""749.271 (PREDICTION_271.md): the derived judge's five quantities, read on notes alone. No table of songs.
notes: [(bar, pos, midi)], pos in quarters from the bar line; metre '6/8' or '3/4'. sections: list of such lists (a tune of one stanza is one section)."""
import collections
J1 = {8: (2, 3), 12: (3, 5), 16: (3, 6)}
def j1(sec):
    bars = collections.OrderedDict()
    for b, p, m in sorted(sec): bars.setdefault(b, []).append(round(p * 12))
    pats = [tuple(v) for v in bars.values()]; n = 16 if len(pats) >= 16 else 12 if len(pats) >= 12 else 8 if len(pats) >= 8 else None
    if n is None: return None
    d = len(set(pats[:n])); lo, hi = J1[n]; return dict(bars=n, rhythms=d, inside=lo <= d <= hi)
def read(sections, metre, voice=None):
    ns = [x for s in sections for x in s]; ns.sort(); p = [m for _, _, m in ns]; out = {}
    s1 = [j1(s) for s in sections]; s1 = [x for x in s1 if x]; out["J1"] = dict(sections=s1, inside=all(x["inside"] for x in s1) if s1 else None)
    rng = max(p) - min(p); pcs = len(set(x % 12 for x in p)); floor = 9 if pcs <= 5 else 10; out["J2"] = dict(range=rng, pitch_classes=pcs, floor=floor, inside=bool(rng >= floor and (voice is None or (min(p) >= voice[0] and max(p) <= voice[1]))))
    pos = collections.Counter(round(q * 12) for _, q, _ in ns)
    if metre == "6/8":
        e = [pos.get(6 * i, 0) for i in range(6)]; rest = (e[1] + e[2] + e[4] + e[5]) / 4.0; out["J3"] = dict(first=e[0], fourth=e[3], others_mean=rest, inside=bool(e[0] >= e[3] >= rest))
    else:
        b = [pos.get(12 * i, 0) for i in range(3)]; off = [pos.get(12 * i + 6, 0) for i in range(3)]; out["J3"] = dict(beats=b, off_beats=off, inside=bool(b[0] >= b[1] and b[0] >= b[2] and sum(b) / 3.0 >= sum(off) / 3.0))
    top = max(collections.Counter(p).values()) / len(p); out["J4"] = dict(share=top, notes=len(p), inside=(bool(top <= 0.43) if len(p) >= 32 else None))
    mv = [abs(a - b) for a, b in zip(p, p[1:]) if a != b]; st = sum(1 for d in mv if d <= 2) / len(mv) if mv else None; out["J5"] = dict(step_share_of_moves=st, inside=(bool(st > 0.5) if st is not None else None))
    out["watched"] = dict(distinct_pitches=len(set(p)), repeated_notes=sum(1 for a, b in zip(p, p[1:]) if a == b) / max(1, len(p) - 1))
    read_ = [k for k in ("J1", "J2", "J3", "J4", "J5") if out[k]["inside"] is not None]; out["passes"] = all(out[k]["inside"] for k in read_); out["read"] = read_
    return out
