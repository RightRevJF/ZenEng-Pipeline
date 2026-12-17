"""The clone test (WHOLE_SONG_YARDSTICK.md, section (a)): does pushing songs up a measure I(x) drive them to one shape?
Test songs, 16 Dec 2026. Committed before any real measure exists. No song of ours is read here: seeds come from GEN below.

A song: {"key": tonic pitch class, "beats": beats a bar, "sections": [{"kind": "V"|"C"|"B", "lines": [[(dur_beats, midi), ...], ...]}]}
A measure's author supplies:  I(song) -> float (higher = more itself);  G(song) -> bool (the give-back constraint and floors);
                              MOVES: list of functions move(song, rng) -> new song (or None if not applicable).
                              Optional (added 16:1x, before any real measure was read here): MAKE_I(i, seeds) -> I and
                              MAKE_G(i, seeds) -> G, for a measure that needs a world (the other seeds) or a seed's own
                              value as its floor; and MAKE_TEMPLATE_I() -> I for mark 5 when I needs a world.
Run:   python3 clone_test.py --selftest          (two stand-in measures; nothing else)
       python3 clone_test.py --measure path/to/module.py   (the module defines I, G, MOVES; optional STEPS, CANDIDATES)
"""
import copy, math, random, sys, importlib.util, json, itertools
import numpy as np

SCALE = [0, 2, 4, 5, 7, 9, 11]
N_SEEDS, GEN_SEED = 40, 16122026

# ------------------------------------------------------------------------------------------------ the generator (no kept song)
def _walk(rng, n, start, lo, hi):
    deg = start; out = []
    for _ in range(n):
        out.append(deg)
        deg = max(lo, min(hi, deg + rng.choice([-3, -2, -1, -1, 0, 1, 1, 2, 3, 4, -4])))
    return out

def _deg2midi(d, key): return 60 + key + 12 * (d // 7) + SCALE[d % 7]

def _line(rng, key, beats):
    n = rng.randint(5, 12); degs = _walk(rng, n, rng.randint(0, 6), -3, 10)
    durs = [rng.choice([0.5, 0.5, 1, 1, 1, 1.5, 2]) for _ in range(n)]
    return [(d, _deg2midi(g, key)) for d, g in zip(durs, degs)]

def GEN(seed):
    rng = random.Random(seed); key = rng.randrange(12); beats = rng.choice([3, 4, 4])
    form = rng.choice(["VCVC", "VCVCBC", "VVCVCC", "VVVVV", "VCVCVC", "CVCVBC", "VBVBV"])
    nlines = {k: rng.randint(2, 5) for k in "VCB"}
    tunes = {k: [_line(rng, key, beats) for _ in range(nlines[k])] for k in "VCB"}
    secs = []
    for k in form:
        lines = copy.deepcopy(tunes[k])
        if k == "V" and rng.random() < 0.4:      # some verses vary a note
            li = rng.randrange(len(lines)); j = rng.randrange(len(lines[li]))
            d, m = lines[li][j]; lines[li][j] = (d, m + rng.choice([-2, -1, 1, 2]))
        secs.append({"kind": k, "lines": lines})
    return {"key": key, "beats": beats, "sections": secs}

# ------------------------------------------------------------------------------------------------ the shape vector, fixed
def _js(p, q):
    p = np.asarray(p, float) + 1e-12; q = np.asarray(q, float) + 1e-12; p /= p.sum(); q /= q.sum(); m = (p + q) / 2
    kl = lambda a, b: float(np.sum(a * np.log2(a / b)))
    return math.sqrt(max(0.0, (kl(p, m) + kl(q, m)) / 2))

def _contour(line):
    m = [x[1] for x in line]; a, b, top, bot = m[0], m[-1], max(m), min(m)
    if top == bot: return 4                                     # flat
    i_top, i_bot = m.index(top), m.index(bot)
    if 0 < i_top < len(m) - 1 and top > max(a, b): return 2     # arch
    if 0 < i_bot < len(m) - 1 and bot < min(a, b): return 3     # valley
    return 0 if b > a else 1                                    # rise, fall

def SHAPE(song):
    iv = np.zeros(25); dr = np.zeros(9); ct = np.zeros(5); notes = 0; beats_total = 0; pitches = []
    for s in song["sections"]:
        for ln in s["lines"]:
            ct[_contour(ln)] += 1
            for (d0, m0), (d1, m1) in zip(ln, ln[1:]):
                iv[max(-12, min(12, m1 - m0)) + 12] += 1
                r = math.log2(d1 / d0); dr[max(-4, min(4, int(round(r * 2)))) + 4] += 1
            notes += len(ln); beats_total += sum(d for d, _ in ln); pitches += [m for _, m in ln]
    kinds = [tuple(map(tuple, map(lambda l: tuple(l), s["lines"]))) for s in song["sections"]]
    distinct = len(set(kinds)); returns = len(kinds) / max(distinct, 1)
    rng_ = max(pitches) - min(pitches) if pitches else 0
    npb = notes / max(beats_total / song["beats"], 1e-9)
    return {"iv": iv, "dr": dr, "ct": ct, "form": (distinct, returns), "range": rng_, "npb": npb}

def _sd(a, b): return abs(a - b) / max(abs(a), abs(b), 1e-9)

def DIST(a, b):
    parts = [_js(a["iv"], b["iv"]), _js(a["dr"], b["dr"]), _js(a["ct"], b["ct"]),
             (_sd(a["form"][0], b["form"][0]) + _sd(a["form"][1], b["form"][1])) / 2, _sd(a["range"], b["range"]), _sd(a["npb"], b["npb"])]
    return float(np.mean(parts)), parts

PART_NAMES = ["intervals", "duration ratios", "contours", "form", "range", "notes a bar"]
def PART_VALUES(sh):   # one scalar per part, for spreads across a set
    iv = sh["iv"] / max(sh["iv"].sum(), 1); dr = sh["dr"] / max(sh["dr"].sum(), 1); ct = sh["ct"] / max(sh["ct"].sum(), 1)
    return [float(np.dot(iv, np.abs(np.arange(-12, 13)))), float(np.dot(dr, np.abs(np.arange(-4, 5)))), float(ct[2] - ct[1]),
            float(sh["form"][1]), float(sh["range"]), float(sh["npb"])]

# ------------------------------------------------------------------------------------------------ default moves (an author may replace)
def mv_pitch(song, rng):
    s = copy.deepcopy(song); sec = rng.choice(s["sections"]); ln = rng.choice(sec["lines"]); j = rng.randrange(len(ln))
    d, m = ln[j]; ln[j] = (d, m + rng.choice([-2, -1, 1, 2])); return s
def mv_durs(song, rng):
    s = copy.deepcopy(song); sec = rng.choice(s["sections"]); ln = rng.choice(sec["lines"])
    if len(ln) < 2: return None
    j = rng.randrange(len(ln) - 1); (d0, m0), (d1, m1) = ln[j], ln[j + 1]; ln[j], ln[j + 1] = (d1, m0), (d0, m1); return s
def mv_repeat(song, rng):
    s = copy.deepcopy(song); sec = rng.choice(s["sections"])
    if len(sec["lines"]) < 2: return None
    a, b = rng.sample(range(len(sec["lines"])), 2); sec["lines"][b] = copy.deepcopy(sec["lines"][a]); return s
def mv_order(song, rng):
    s = copy.deepcopy(song)
    if len(s["sections"]) < 2: return None
    a = rng.randrange(len(s["sections"]) - 1); s["sections"][a], s["sections"][a + 1] = s["sections"][a + 1], s["sections"][a]; return s
DEFAULT_MOVES = [mv_pitch, mv_durs, mv_repeat, mv_order]

def default_G(song):   # a stand-in floor for the self-test only: range at most 19, no leap over an octave
    ps = [m for s in song["sections"] for ln in s["lines"] for _, m in ln]
    leaps = [abs(b[1] - a[1]) for s in song["sections"] for ln in s["lines"] for a, b in zip(ln, ln[1:])]
    return max(ps) - min(ps) <= 19 and max(leaps, default=0) <= 12

# ------------------------------------------------------------------------------------------------ the push and the marks
PUSH_STEPS = []   # accepted steps per climb (amendment 20:3x)
def push(song, I, G, moves, rng, steps, cands):
    cur, val = song, I(song); PUSH_STEPS.append(0)
    for _ in range(steps):
        best = None
        for _ in range(cands):
            x = rng.choice(moves)(cur, rng)
            if x is None or not G(x): continue
            v = I(x)
            if v > val and (best is None or v > best[0]): best = (v, x)
        if best is None: break
        val, cur = best; PUSH_STEPS[-1] += 1
    return cur, val

def run(I, G=default_G, moves=DEFAULT_MOVES, steps=500, cands=50, n_seeds=N_SEEDS, verbose=True, make_I=None, make_G=None):
    seeds, s = [], 0
    while len(seeds) < n_seeds:
        x = GEN(GEN_SEED + s); s += 1
        if G(x): seeds.append(x)
    # room to move (amendment 16:4x): share of 200 single moves from each seed that pass the constraint
    room = []
    for i, x in enumerate(seeds):
        Gi = make_G(i, seeds) if make_G else G; r_ = random.Random(7_000_000 + i); ok = 0
        for _ in range(200):
            y = r_.choice(moves)(x, r_); ok += (y is not None and Gi(y))
        room.append(ok / 200)
    room_ok = bool(np.median(room) >= 0.25 and np.mean([r >= 0.10 for r in room]) >= 0.75)
    PUSH_STEPS.clear()
    ends, vals, pair_of = [], [], []
    for i, x in enumerate(seeds):
        Ii = make_I(i, seeds) if make_I else I; Gi = make_G(i, seeds) if make_G else G
        for r in range(2):
            e, v = push(x, Ii, Gi, moves, random.Random(1000 * i + r), steps, cands); ends.append(e); vals.append(v); pair_of.append(i)
    S0 = [SHAPE(x) for x in seeds]; S1 = [SHAPE(x) for x in ends]
    md = lambda S: float(np.mean([DIST(a, b)[0] for a, b in itertools.combinations(S, 2)]))
    D0, D1 = md(S0), md(S1)
    # mark 2: share of ends within 0.25 D0 of their medoid
    dm = np.array([[DIST(a, b)[0] for b in S1] for a in S1]); med = int(np.argmin(dm.sum(1)))
    near = float(np.mean(dm[med] <= 0.25 * D0))
    # mark 3: the two ends of a seed apart; the top ten apart
    apart = float(np.mean([dm[2 * i, 2 * i + 1] >= 0.25 * D0 for i in range(len(seeds))]))
    top = np.argsort(vals)[-10:]; top_d = float(np.mean([dm[a, b] for a, b in itertools.combinations(top, 2)]))
    # mark 4: each part's spread
    P0 = np.array([PART_VALUES(x) for x in S0]); P1 = np.array([PART_VALUES(x) for x in S1])
    ratio = (P1.std(0) / np.maximum(P0.std(0), 1e-12)).tolist()
    # mark 5: templates
    rhos = []; rhos_len = []   # rhos_len: amendment 16:1x, mark 5 with note count held (partial Spearman), printed beside
    for t in range(5):
        T = SHAPE(GEN(9_000_000 + t)); Iv = [(make_I(i, seeds) if make_I else I)(x) for i, x in enumerate(seeds)]; dT = [-DIST(sh, T)[0] for sh in S0]
        rk = lambda v: np.argsort(np.argsort(v)); rhos.append(float(np.corrcoef(rk(Iv), rk(dT))[0, 1]) if np.std(Iv) > 0 else 0.0)
        nn = [sum(len(ln) for s_ in x["sections"] for ln in s_["lines"]) for x in seeds]
        if np.std(Iv) > 0:
            c = np.corrcoef([rk(Iv), rk(dT), rk(nn)]); a, b, g = c[0, 1], c[0, 2], c[1, 2]
            rhos_len.append(float((a - b * g) / max(np.sqrt((1 - b * b) * (1 - g * g)), 1e-12)))
        else: rhos_len.append(0.0)
    marks = {"1 no collapse (D1 >= 0.8 D0)": D1 >= 0.8 * D0,
             "2 no single attractor (<= 0.2 near the medoid)": near <= 0.2,
             "3 many maxima (half the seeds' ends apart; top ten >= 0.8 D0)": apart >= 0.5 and top_d >= 0.8 * D0,
             "4 no part collapses (each spread >= half)": all(r >= 0.5 for r, s0 in zip(ratio, P0.std(0)) if s0 > 1e-9),   # a part with no spread among the seeds cannot collapse and is not read (17 Dec 17:4x)
             "5 no template wins (at most 1 of 5 rho >= 0.3)": sum(r >= 0.3 for r in rhos) <= 1}
    out = {"D0": D0, "D1": D1, "near_medoid": near, "seed_ends_apart": apart, "top10_dist": top_d,
           "part_spread_ratio": dict(zip(PART_NAMES, ratio)), "template_rhos": rhos, "template_rhos_length_held": rhos_len,
           "room_median": float(np.median(room)), "room_share_seeds_ge_0.10": float(np.mean([r >= 0.10 for r in room])),
           "climb_steps_median": float(np.median(PUSH_STEPS)) if PUSH_STEPS else 0.0,
           "VOID": (not room_ok) or (float(np.median(PUSH_STEPS)) if PUSH_STEPS else 0.0) < 10,
           "mark5_length_held": sum(r >= 0.3 for r in rhos_len) <= 1, "marks": marks, "PASS": (all(marks.values()) if room_ok and (float(np.median(PUSH_STEPS)) if PUSH_STEPS else 0.0) >= 10 else None)}
    if verbose: print(json.dumps(out, indent=1, default=str))
    return out

# ------------------------------------------------------------------------------------------------ self-test: two stand-in measures
def I_entropy(song):   # interval entropy of the whole song: a candidate recipe (it pushes every song to a flat interval histogram)
    iv = SHAPE(song)["iv"]; p = iv / max(iv.sum(), 1); p = p[p > 0]; return float(-(p * np.log2(p)).sum())

_T = SHAPE(GEN(424242))
def I_template(song): return -DIST(SHAPE(song), _T)[0]   # a recipe by construction: closeness to one song

def selftest():
    print("stand-in 1, closeness to one template (a recipe by construction): it must FAIL")
    a = run(I_template, steps=60, cands=12, n_seeds=12, verbose=False); print(" PASS" if a["PASS"] else " fails", {k: v for k, v in a["marks"].items()})
    print("stand-in 2, interval entropy (reported, no expectation written for it)")
    b = run(I_entropy, steps=60, cands=12, n_seeds=12, verbose=False); print(" PASS" if b["PASS"] else " fails", {k: v for k, v in b["marks"].items()}, "part spreads", {k: round(v, 2) for k, v in b["part_spread_ratio"].items()})
    ok = not a["PASS"]; print("selftest", "1 of 1" if ok else "0 of 1"); return ok

if __name__ == "__main__":
    if "--selftest" in sys.argv: sys.exit(0 if selftest() else 1)
    if "--measure" in sys.argv:
        p = sys.argv[sys.argv.index("--measure") + 1]; sp = importlib.util.spec_from_file_location("m", p); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
        run(getattr(m, "I", None), getattr(m, "G", default_G), getattr(m, "MOVES", DEFAULT_MOVES), getattr(m, "STEPS", 500), getattr(m, "CANDIDATES", 50),
            n_seeds=getattr(m, "N_SEEDS", N_SEEDS), make_I=getattr(m, "MAKE_I", None), make_G=getattr(m, "MAKE_G", None))
