"""k2_measures.py: TURN_SALIENCE (research vectors 66, T1) and NEWNESS_SHAPE (68, M3) on a record; the k2 floor run.
Rule: PREDICTION_k2.md (committed before any reading).   python3 k2_measures.py <luthier-v8-stage1 worktree>"""
import sys, os, json, glob, math, statistics, collections
from scipy.stats import binom
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import oh_measures as O
import run_floor as F

FIFTHS = {pc: (pc * 7) % 12 for pc in range(12)}


def fifths_dist(a, b):
    d = abs(FIFTHS[a] - FIFTHS[b]) % 12
    return min(d, 12 - d)


def bar_events(R):
    """per bar index: voice notes and part events (part, onset in bar, pcs)"""
    voice = collections.defaultdict(list); parts = collections.defaultdict(list)
    for n in R.notes: voice[R.bar_of(n["on"])].append(n)
    for name, evs in R.parts.items():
        if not isinstance(evs, list): continue
        for e in evs:
            if e.get("dur", 0) > 0 and e.get("p"): parts[R.bar_of(e["on"])].append((name, e["on"], tuple(e["p"])))
    return voice, parts


def turn_salience(R):
    secs = R.sections(); kinds = [R.kind(s) for s, _ in secs]
    if "bridge" in kinds: ti = kinds.index("bridge")
    elif "chorus" in kinds: ti = len(kinds) - 1 - kinds[::-1].index("chorus")
    else: return None
    if ti == 0: return None
    voice, parts = bar_events(R)
    rows = []
    for i, (sec, ns) in enumerate(secs):
        if i == 0: continue
        b = R.bar_of(ns[0]["on"])
        bef = range(max(0, b - 4), b); aft = range(b, min(len(R.bars), b + 4))
        vb = [n for k in bef for n in voice[k]]; va = [n for k in aft for n in voice[k]]
        pitch = abs(statistics.median(x["midi"] for x in va) - statistics.median(x["midi"] for x in vb)) if vb and va else 0.0
        dens = abs(math.log((len(va) + 1) / (len(vb) + 1)))
        mode = float(R.barkey[max(0, b - 1)][1] != R.barkey[b][1])
        pb = {e[0] for k in bef for e in parts[k]}; pa = {e[0] for k in aft for e in parts[k]}
        layer = 1 - len(pb & pa) / len(pb | pa) if (pb | pa) else 0.0
        c1 = R.chord_at(R.bstarts[b] - 1) if b > 0 else None; c2 = R.chord_at(R.bstarts[b])
        chord = (fifths_dist(c1[0], c2[0]) + len(c2[1] - c1[1])) if (c1 and c2) else 0.0
        rows.append((i, [pitch, dens, mode, layer, chord]))
    if len(rows) < 2: return None
    z = []
    for ax in range(5):
        vals = [r[1][ax] for r in rows]; mu = statistics.mean(vals); sd = statistics.pstdev(vals)
        z.append([(v - mu) / sd if sd > 0 else 0.0 for v in vals])
    sal = {rows[j][0]: sum(z[ax][j] for ax in range(5)) for j in range(len(rows))}
    order = sorted(sal, key=lambda k: -sal[k])
    return 1.0 / (order.index(ti) + 1)


def newness_shape(R):
    voice, parts = bar_events(R)
    ton = R.barkey[0][0]
    bars = sorted(set(voice) | set(parts))
    tok = {}
    for b in bars:
        s = R.bstarts[b]; t = set()
        for n in voice[b]: t.add(("v", n["on"] - s, (n["midi"] - ton) % 12, n["dur"]))
        for name, on, ps in parts[b]: t.add((name, on - s, tuple(sorted({(p - ton) % 12 for p in ps}))))
        tok[b] = t
    new = []
    for i, b in enumerate(bars):
        best = 0.0
        for a in bars[max(0, i - 64):i]:
            u = tok[a] | tok[b]
            if u: best = max(best, len(tok[a] & tok[b]) / len(u))
        new.append(1 - best if i else 1.0)
    n = len(new)
    if n < 20: return None
    dec = [statistics.mean(new[int(n * d / 10):int(n * (d + 1) / 10)]) for d in range(10)]
    return dict(LATE_NOVELTY=max(dec[5:9]), FLOOR=statistics.mean(dec[7:10]),
                EARLY_REPEAT=statistics.mean(dec[0:5]) - statistics.mean(dec[5:10]), deciles=dec)


def read(r, key, turns):
    R = O.Rec(r, key, turns)
    ns = newness_shape(R) or {}
    return dict(TURN_SALIENCE=turn_salience(R), LATE_NOVELTY=ns.get("LATE_NOVELTY"), FLOOR=ns.get("FLOOR"),
                EARLY_REPEAT=ns.get("EARLY_REPEAT"))


def main(L):
    L = L.rstrip("/") + "/"; pairs = []
    for name, path, key, turns in F.songs(L):
        o = read(O.load(path), key, turns)
        for f in sorted(glob.glob(L + f"studies/framework/degraded/{name}/{name}__*.json.gz")):
            tag = os.path.basename(f).split("__")[1].replace(".json.gz", ""); k = tag.split("_")[0]
            pairs.append(dict(song=name, copy=tag, k=k, orig=o, dam=read(O.load(f), key, turns)))
    res = {}
    for m in ["TURN_SALIENCE", "LATE_NOVELTY", "FLOOR", "EARLY_REPEAT"]:
        for scope in ["k2", "other"]:
            rows = [p for p in pairs if (p["k"] == "k2") == (scope == "k2")]
            r = w = t = 0; bys = []
            for p in rows:
                a, b = p["orig"][m], p["dam"][m]
                if a is None or b is None: continue
                ok = a > b + 1e-12; r += ok; w += b > a + 1e-12; t += abs(a - b) <= 1e-12
                if scope == "k2": bys.append(f"{p['song']} {p['copy'][-2:]}: {a:.2f} vs {b:.2f}")
            n = r + w + t; sh = r / n if n else None; pv = binom.sf(r - 1, n, 0.5) if n else None
            judged = scope == "k2" and m in ("TURN_SALIENCE", "LATE_NOVELTY")
            v = ("PASS" if sh >= 0.75 and pv < 0.025 else "out" if sh < 0.60 else "unsettled") if (judged and n) else "reading"
            res[f"{m} [{scope}]"] = dict(n=n, right=r, wrong=w, tie=t, share=sh, p=pv, verdict=v, pairs=bys)
    return pairs, res


if __name__ == "__main__":
    pairs, res = main(sys.argv[1]); here = os.path.dirname(os.path.abspath(__file__))
    json.dump(dict(result=res, pairs=pairs), open(os.path.join(here, "result_k2.json"), "w"), indent=1, default=str)
    for k, v in res.items():
        print(k, {x: (round(y, 3) if isinstance(y, float) else y) for x, y in v.items() if x != "pairs"})
        for s in v["pairs"]: print("    ", s)
