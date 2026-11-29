"""peak16 readings added after the single run (no outcome): means, and how much the gaps move when the 8 engine songs are resampled.
Reads /home/claude/dl/run16/peak16_songs.json (peak.py's per-song output); adds key 'readings_after_run' to result.json."""
import os, json, random
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
S = json.load(open("/home/claude/dl/run16/peak16_songs.json")); R = json.load(open(os.path.join(HERE, "result.json")))
G = {g: [r for k, r in S.items() if k.startswith(g + ":")] for g in "HEL"}
ES = {}
for k, r in S.items():
    if k.startswith("E:"): ES.setdefault(k.split(":")[1], []).append(r)
f = lambda v, m: [r[m] for r in v if np.isfinite(r[m])]
# the pooled residual of P2, recomputed the same way (OLS on joint_rep4 and note count over Hooktheory + engine)
ok = [r for r in G["H"] + G["E"] if np.isfinite(r["i1"]) and np.isfinite(r["jrep4"])]
X = np.array([[1, r["jrep4"], r["n"]] for r in ok]); y = np.array([r["i1"] for r in ok]); b = np.linalg.lstsq(X, y, rcond=None)[0]
for r, e in zip(ok, y - X @ b): r["res"] = float(e)
out = {"means_points_real_minus_engine": {m: 100 * (np.mean(f(G["H"], m)) - np.mean(f(G["E"], m))) for m in ("i1", "i2", "i3", "res")},
       "means": {g: {m: float(np.mean(f(G[g], m))) for m in ("i1", "i2", "i3", "i1_shuf")} for g in "HEL"},
       "engine_songs_i1_median_range": [min(np.median(f(v, "i1")) for v in ES.values()), max(np.median(f(v, "i1")) for v in ES.values())]}
rng = random.Random(16); boot = {m: [] for m in ("i1", "res", "i3", "i2")}; songs = sorted(ES)
H = {m: np.array(f(G["H"], m)) for m in boot}
for _ in range(400):
    pick = [rng.choice(songs) for _ in songs]; E = {m: np.array([x for s in pick for x in f(ES[s], m)]) for m in boot}
    for m in boot:
        h = H[m][np.array([rng.randrange(len(H[m])) for _ in range(len(H[m]))])]
        boot[m].append(100 * (np.median(h) - np.median(E[m])))
out["bootstrap_95_median_gap_points (engine resampled by song, real by song)"] = {m: [float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))] for m, v in boot.items()}
R["readings_after_run"] = out; json.dump(R, open(os.path.join(HERE, "result.json"), "w"), indent=1); print(json.dumps(out, indent=1))
