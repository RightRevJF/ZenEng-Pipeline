"""J4-oh (PREDICTION.md): oh_measures.py's order and chord measures on the 20 Hooktheory songs and their T1 copies, scored by the rule file.
The guard runs first and refuses, before any record is read, unless PREDICTION.md and this file are committed, unmodified and pushed on
judging-research, and the worktree's oh_measures.py is blob cf55fd62. --dry pairs each song with itself (reads no damaged copy).
Usage: python3 run.py [--dry]   (expects /home/claude/lv8 = origin/luthier-v8-stage1, the 20 records in /home/claude/dl/real20 and their
copies in /home/claude/dl/real20_damage)."""
import os, sys, json, subprocess, collections
import numpy as np
from scipy.stats import binom
HERE = os.path.dirname(os.path.abspath(__file__)); FW = os.path.dirname(HERE); JR = os.path.dirname(FW)
sys.path[:0] = [os.path.join(JR, "run12", "experiments")]
import common12 as C12
LV8 = "/home/claude/lv8"; REAL = "/home/claude/dl/real20"; REALD = "/home/claude/dl/real20_damage"
OHP = os.path.join(LV8, "studies/framework/order_harmony/oh_measures.py"); OH_BLOB = "cf55fd6215a91871625c532f13a1599d32d23833"
DRY = "--dry" in sys.argv
if not DRY:
    for p in (os.path.join(HERE, "PREDICTION.md"), os.path.join(HERE, "run.py")):
        if not C12._pushed_clean(p): raise SystemExit(f"REFUSED: {p} not committed, unmodified and pushed: no record read")
blob = subprocess.run(["git", "hash-object", OHP], capture_output=True, text=True).stdout.strip()
if blob != OH_BLOB: raise SystemExit(f"REFUSED: oh_measures.py blob {blob} is not {OH_BLOB}")
sys.path.insert(0, os.path.dirname(OHP)); import oh_measures as O

K = 6; ALPHA = 0.05 / K
ALLK = ["k1", "k2", "k3", "k5", "k6", "k9a", "k9b", "k12", "k13"]
SCOPE = dict(DOWNBEAT_FIT="k1 k5 k6 k9a k9b k12 k13".split(), HELD_FIT="k1 k5 k6 k9a k9b k12 k13".split(), LINE_END_HOLD=["k5"],
             CADENCE_ARRIVAL="k1 k6 k9a k9b".split(), CADENCE_IN="k1 k6 k9a k9b".split(), OH_COMPOSITE=ALLK)
COUNTED = list(SCOPE)
REPORTED = ["CADENCE", "REFRAIN_CLIMB"]                      # read and shown, never counted
NAMES = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"]


def key_and_turns(r):
    """the per-clip key as the rule says: tonic, minor when the scale's intervals start 2, 1; a turn at each later clip's first bar"""
    kd = {k["section"]: NAMES[k["tonic_pc"] % 12] + ("m" if list(k["intervals"][:2]) == [2, 1] else "") for k in r["keys"]}
    bar = 1; key = None; turns = {}
    for f in r["form"]:
        k = kd[f[0]]
        if key is None: key = k
        else: turns[bar] = k
        bar += f[2]
    return key, turns


def read(r):
    key, turns = key_and_turns(r)
    R = O.Rec(r, key, turns or None)
    out = {k: f(R) for k, f in O.FUNCS.items()}
    out["OH_COMPOSITE"] = O.share([v for v in out.values()])
    out["CADENCE_ARRIVAL"] = O.cadence_arrival(R); out["CADENCE_IN"] = O.cadence_in(R)
    return out


def main():
    man = json.load(open(os.path.join(LV8, "studies/framework/degraded/MANIFEST.json")))
    songs = collections.OrderedDict()
    for e in man:
        s = e["song"]
        if not s.startswith("real"): continue
        songs.setdefault(s, [])
        if e["file"]: songs[s].append(dict(kind=e["kind"], k=e["kind"].split("_")[0], strength=e["strength"], clean=e["clean"],
                                           file=os.path.join(REALD, e["file"].replace("outside the repo: ", ""))))
    res = dict(rule="PREDICTION.md", dry=DRY, K=K, alpha=ALPHA, oh_blob=OH_BLOB, originals={}, pairs=[])
    for s, cps in songs.items():
        o = read(json.load(open(os.path.join(REAL, f"{s}.song.json")))); res["originals"][s] = o
        for c in cps:
            d = o if DRY else read(json.load(open(c["file"])))
            res["pairs"].append(dict(song=s, kind=c["kind"], k=c["k"], strength=c["strength"], clean=c["clean"], copy=d))
    print(len(res["pairs"]), "pairs", flush=True)
    V = {}
    for m in COUNTED + REPORTED:
        sc = SCOPE.get(m, ALLK); per = collections.defaultdict(list); left = 0; ties = 0; wrong = 0
        byk = collections.defaultdict(lambda: [0, 0, 0])
        for p in res["pairs"]:
            if p["k"] not in sc: continue
            a, b = res["originals"][p["song"]][m], p["copy"][m]
            if a is None or b is None: left += 1; continue
            ok = a - b > 1e-12; t = abs(a - b) <= 1e-12
            per[p["song"]].append(ok); ties += t; wrong += (not ok and not t)
            key = f"{p['k']} s{p['strength']}"; byk[key][0] += ok; byk[key][1] += 1; byk[key][2] += t
        N = len(per); tells = sum(1 for v in per.values() if sum(v) > len(v) / 2)
        allr = [x for v in per.values() for x in v]; n = len(allr); right = sum(allr)
        share = right / n if n else None
        if N:
            kc = next((k for k in range(N + 1) if binom.sf(k - 1, N, 0.5) <= ALPHA), None)
            power = float(binom.sf(kc - 1, N, 0.8)) if kc is not None else 0.0
            pv = float(binom.sf(tells - 1, N, 0.5))
        else: kc, power, pv = None, 0.0, None
        if share is None: verdict = "unreadable (no defined pairs)"
        elif m not in COUNTED: verdict = "reported only"
        elif power >= 0.2 and pv < ALPHA and share >= 0.75: verdict = "passes the floor"
        elif share < 0.60 or tells <= N / 2: verdict = "out"
        else: verdict = "unsettled"
        p_pairs = float(binom.sf(right - 1, n, 0.5)) if n else None
        defined = [v[m] for v in res["originals"].values() if v[m] is not None]
        V[m] = dict(scope=sc, N_songs=N, tells=tells, k_crit=kc, power=round(power, 3), p_songs=pv, pairs=n, right=right, wrong=wrong, ties=ties,
                    left_out=left, share=None if share is None else round(share, 3), p_pairs=p_pairs, verdict=verdict,
                    originals_defined=len(defined), originals_mean=round(float(np.mean(defined)), 3) if defined else None,
                    originals_zero=sum(1 for x in defined if x == 0),
                    by_kind={k: dict(right=v[0], n=v[1], ties=v[2]) for k, v in sorted(byk.items(), key=lambda kv: (int(kv[0].split()[0][1:].rstrip("ab")), kv[0]))})
    res["verdicts"] = V
    json.dump(res, open(os.path.join(HERE, "result_dry.json" if DRY else "result.json"), "w"), indent=1)
    L = ["| measure | N songs | tell | power | p (songs) | pairs | right | wrong | ties | left out | share | p (pairs) | verdict |", "|---|" * 13]
    L[1] = "|" + "---|" * 13
    for m in COUNTED + REPORTED:
        v = V[m]; f = lambda x: "-" if x is None else ("%.1e" % x if isinstance(x, float) and x < 0.01 else ("%.3f" % x if isinstance(x, float) else str(x)))
        L.append(f"| {m} | {v['N_songs']} | {v['tells']} | {v['power']} | {f(v['p_songs'])} | {v['pairs']} | {v['right']} | {v['wrong']} | {v['ties']} | {v['left_out']} | {f(v['share'])} | {f(v['p_pairs'])} | {v['verdict']} |")
    L += ["", "By kind and strength (right / n, ties)", ""]
    for m in COUNTED + REPORTED:
        L.append(f"- {m}: " + ", ".join(f"{k} {d['right']}/{d['n']} ({d['ties']} tie)" for k, d in V[m]["by_kind"].items()))
    L += ["", "On the 20 originals (how often there is something to damage): " + "; ".join(
        f"{m} defined on {V[m]['originals_defined']}, mean {V[m]['originals_mean']}, zero on {V[m]['originals_zero']}" for m in COUNTED + REPORTED)]
    open(os.path.join(HERE, "table_dry.md" if DRY else "table.md"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
