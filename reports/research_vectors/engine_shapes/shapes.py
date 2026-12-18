import sys, random, itertools
sys.path.insert(0, "/home/claude/fwt/reports/formulas/code"); sys.path.insert(0, "/home/claude/mainwt/studies/yardstick")
sys.path.insert(0, "/home/claude/rv/reports/research_vectors/join"); sys.path.insert(0, "/home/claude/rv/reports/research_vectors/equations")
import numpy as np, equations_join as EJ, path_test as PT
SCALE = [0, 2, 4, 5, 7, 9, 11]
def pitch(deg): return 60 + 12 * (deg // 7) + SCALE[deg % 7]
def song(metre, held, tail, summit, seed):
    rng = random.Random(seed); beats = {"4/4": 4, "3/4": 3, "6/8": 2}[metre]
    if metre == "6/8": cell = [2/3, 1/3] * 2        # one bar of 6/8 in two
    else: cell = [1.0] * beats
    secs = []
    for si in range(4):
        lift = 4 if ((summit == "late" and si == 2) or (summit == "early" and si == 0)) else 0
        lines, chords = [], []
        for li in range(4):
            deg = rng.choice([0, 2, 4]) + lift; ln = []
            durs = cell + cell
            for k, d in enumerate(durs):
                ln.append([d, pitch(deg)]); deg = max(-3, min(11, deg + rng.choice([-1, 1, 1, -1, 2, -2])))
            if held:
                ln[-1] = [durs[-1] + beats * 0.5, pitch(0 + 7 * (lift > 0 and False))]
                ln[-2:-1] = []                          # the held note takes the place of the last two
            if tail: ln.append([1.0 if metre != "6/8" else 2/3, None])
            tot = sum(d for d, m in ln); bars = tot / beats
            chords.append([[beats, rng.choice([0, 3, 4])] for _ in range(int(bars) - 1)] + [[tot - beats * (int(bars) - 1), 0]])
            lines.append(ln)
        secs.append({"kind": "AB"[si % 2], "lines": lines, "chords": chords})
    return {"key": 0, "beats": beats, "sections": secs}
rows = []
for metre, held, tail, summit in itertools.product(("4/4", "3/4", "6/8"), (False, True), (False, True), ("early", "late")):
    hi = 0
    for seed in range(12):
        s = song(metre, held, tail, summit, seed); b = PT.backwards(s)
        hi += EJ.Q(b) > EJ.Q(s)
    rows.append((metre, held, tail, summit, hi / 12)); print(f"{metre} held={held!s:5} tail={tail!s:5} summit={summit:5}: backwards higher on {hi}/12", flush=True)
import collections
for i, name in enumerate(("metre", "held", "tail", "summit")):
    g = collections.defaultdict(list)
    for r in rows: g[r[i]].append(r[4])
    print(name, {k: round(float(np.mean(v)), 2) for k, v in g.items()})
