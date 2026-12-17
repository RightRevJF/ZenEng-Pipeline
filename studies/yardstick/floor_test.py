"""The floor reading of the whole-song yardstick (WHOLE_SONG_YARDSTICK.md, amendment 16 Dec 17:4x). Test songs, 16 Dec,
written before any floor module was opened. Generator songs only (clone_test.GEN); never our songs.

A floor module supplies:
  PASSES(song, world) -> bool     the song is itself enough against `world` (a list of other songs, clone_test form)
  optional G(song) -> bool        the give-back and floors (default: clone_test.default_G)
  optional MOVES                  list of move(song, rng) -> song or None (default: clone_test.DEFAULT_MOVES)
  optional SCORE(song, world)     a graded value behind the floor, used only for mark 5 if given

Reading:
  (a')  clones kept out: for each seed i, 20 near copies of another seed j (j transposed by 1 to 11 semitones, then three
        single moves); world = all seeds. At least 0.95 of the 800 must fail PASSES. Fresh generator songs' pass share
        (200 songs, world = all seeds) printed beside; if it is under 0.10 the floor keeps everything out and (a') is void.
  (a'') random walk: from each seed that passes (world = the other seeds), 500 accepted single moves that stay at or above
        the floor and G (at most 20 000 tries). Room rule: the median seed passes 0.25 of 200 single moves and three seeds
        in four pass 0.10, else void. Marks 1, 2, 4 on the walkers' ends; mark 3 not read; mark 5: Spearman of
        SCORE (or pass, 0/1) with closeness to each of 5 templates over the 200 fresh songs, at most 1 of 5 >= 0.3.
  (b-gen) gross damage: every passing seed with its pitches shuffled must fail (world = the other seeds).
PASS = (a') and (a'') marks and (b-gen), unless void.
"""
import sys, json, random, copy, itertools, importlib.util
import numpy as np
import clone_test as CT


def transpose(song, k):
    s = copy.deepcopy(song)
    for sec in s["sections"]:
        sec["lines"] = [[(d, m + k) for d, m in ln] for ln in sec["lines"]]
    return s


def shuffle_pitches(song, rng):
    s = copy.deepcopy(song); ps = [m for sec in s["sections"] for ln in sec["lines"] for _, m in ln]; rng.shuffle(ps); it = iter(ps)
    for sec in s["sections"]:
        sec["lines"] = [[(d, next(it)) for d, _ in ln] for ln in sec["lines"]]
    return s


def shuffle_lengths(song, rng):
    s = copy.deepcopy(song); ds = [d for sec in s["sections"] for ln in sec["lines"] for d, _ in ln]; rng.shuffle(ds); it = iter(ds)
    for sec in s["sections"]:
        sec["lines"] = [[(next(it), m) for _, m in ln] for ln in sec["lines"]]
    return s


def _one(song, moves, rng):
    for _ in range(20):
        y = rng.choice(moves)(song, rng)
        if y is not None: return y
    return song


def run(PASSES, G=CT.default_G, moves=CT.DEFAULT_MOVES, SCORE=None, n_seeds=CT.N_SEEDS, walk=500, n_copies=20, n_fresh=200, verbose=True, n_room=200, n_fresh4=400, max_tries=20_000, multi_stream=False):
    seeds, s = [], 0
    while len(seeds) < n_seeds:
        x = CT.GEN(CT.GEN_SEED + s); s += 1
        if G(x): seeds.append(x)
    others = lambda i: [x for j, x in enumerate(seeds) if j != i]
    # (a') clones kept out
    rng = random.Random(8_000_000); kept_out = tot = 0
    for i in range(len(seeds)):
        for _ in range(n_copies):
            j = rng.choice([k for k in range(len(seeds)) if k != i]); y = transpose(seeds[j], rng.randint(1, 11))
            for _ in range(3): y = _one(y, moves, rng)
            kept_out += not PASSES(y, seeds); tot += 1
    fresh = []; f = 0
    while len(fresh) < n_fresh:
        x = CT.GEN(50_000_000 + f); f += 1
        if G(x): fresh.append(x)
    fresh_pass = [bool(PASSES(x, seeds)) for x in fresh]
    a1_void = float(np.mean(fresh_pass)) < 0.10
    a1 = kept_out / tot >= 0.95
    # (a'') room and walk
    seed_pass = [bool(PASSES(x, others(i))) for i, x in enumerate(seeds)]
    room = []
    for i, x in enumerate(seeds):
        r = random.Random(7_000_000 + i); ok = 0
        for _ in range(n_room):
            y = r.choice(moves)(x, r); ok += (y is not None and G(y) and PASSES(y, others(i)))
        room.append(ok / n_room)
    room_ok = bool(np.median(room) >= 0.25 and np.mean([v >= 0.10 for v in room]) >= 0.75)
    starts, ends, accepted = [], [], []
    for i, x in enumerate(seeds):
        if not seed_pass[i]: continue
        r = random.Random(6_000_000 + i); cur, acc, tries = x, 0, 0
        while acc < walk and tries < max_tries:
            tries += 1; y = r.choice(moves)(cur, r)
            if y is None or not G(y) or not PASSES(y, others(i)): continue
            cur, acc = y, acc + 1
        starts.append(x); ends.append(cur); accepted.append(acc)
    marks = {}
    if len(ends) >= 10:
        S0 = [CT.SHAPE(x) for x in seeds]; S1 = [CT.SHAPE(x) for x in ends]
        md = lambda S: float(np.mean([CT.DIST(a, b)[0] for a, b in itertools.combinations(S, 2)]))
        D0, D1 = md(S0), md(S1)
        dm = np.array([[CT.DIST(a, b)[0] for b in S1] for a in S1]); med = int(np.argmin(dm.sum(1)))
        near = float(np.mean(dm[med] <= 0.25 * D0))
        P0 = np.array([CT.PART_VALUES(x) for x in S0]); P1 = np.array([CT.PART_VALUES(x) for x in S1])
        ratio = (P1.std(0) / np.maximum(P0.std(0), 1e-12)).tolist()
        marks["1 no collapse (D1 >= 0.8 D0)"] = D1 >= 0.8 * D0
        marks["2 no single attractor (<= 0.2 near the medoid)"] = near <= 0.2
        marks["4 no part collapses (each spread >= half)"] = all(v >= 0.5 for v in ratio)
    else:
        D0 = D1 = near = None; ratio = []
        marks["walk: at least 10 seeds pass their own floor"] = False
    rk = lambda v: np.argsort(np.argsort(v, kind="stable"), kind="stable")
    val = [SCORE(x, seeds) for x in fresh] if SCORE else [float(p) for p in fresh_pass]
    rhos = []
    for t in range(5):
        T = CT.SHAPE(CT.GEN(9_000_000 + t)); dT = [-CT.DIST(CT.SHAPE(x), T)[0] for x in fresh]
        rhos.append(float(np.corrcoef(rk(val), rk(dT))[0, 1]) if np.std(val) > 0 else 0.0)
    # mark 5 with note count held (amendment 16:05, as the yardstick says; fixed 18:2x)
    nn = [sum(len(ln) for s_ in x["sections"] for ln in s_["lines"]) for x in fresh]; rhos_len = []
    for t in range(5):
        T = CT.SHAPE(CT.GEN(9_000_000 + t)); dT = [-CT.DIST(CT.SHAPE(x), T)[0] for x in fresh]
        if np.std(val) > 0:
            c = np.corrcoef([rk(val), rk(dT), rk(nn)]); a_, b_, g_ = c[0, 1], c[0, 2], c[1, 2]
            rhos_len.append(float((a_ - b_ * g_) / max(np.sqrt((1 - b_ * b_) * (1 - g_ * g_)), 1e-12)))
        else: rhos_len.append(0.0)
    marks["5 no template wins, length held (at most 1 of 5 rho >= 0.3)"] = sum(r >= 0.3 for r in rhos_len) <= 1
    # mark 4' (amendment 18:2x): pass share by the generator's section form and by quarter of returning lines
    fresh4, f4 = [], 0
    while len(fresh4) < n_fresh4:
        x = CT.GEN(60_000_000 + f4); f4 += 1
        if G(x): fresh4.append(x)
    p4 = np.array([bool(PASSES(x, seeds)) for x in fresh4], float); overall = float(p4.mean())
    sform = ["".join(sec["kind"] for sec in x["sections"]) for x in fresh4]
    def ret_share(x):
        ls = [tuple(ln) for sec in x["sections"] for ln in sec["lines"]]; return 1 - len(set(ls)) / len(ls)
    rs = np.array([ret_share(x) for x in fresh4]); q = np.argsort(np.argsort(rs, kind="stable"), kind="stable") * 4 // len(rs)
    by_form = {k: (int(sum(1 for s_ in sform if s_ == k)), float(p4[[s_ == k for s_ in sform]].mean())) for k in sorted(set(sform))}
    by_quarter = {int(k): float(p4[q == k].mean()) for k in range(4)}
    ok4 = overall > 0 and all(v >= 0.5 * overall for n_, v in by_form.values() if n_ >= 20) and all(v >= 0.5 * overall for v in by_quarter.values())
    marks.pop("4 no part collapses (each spread >= half)", None)
    marks["4' floor leaves form free (each form group passes >= half the overall share)"] = ok4
    marks["a' clones kept out (>= 0.95)"] = a1
    # (b-gen) gross damage
    rd = random.Random(5_000_000); dmg_p = [not PASSES(shuffle_pitches(x, rd), others(i)) for i, x in enumerate(seeds) if seed_pass[i]]
    if multi_stream:   # amendment 19:3x: gross damage scrambles every stream the measure reads; pitch alone printed beside
        rd = random.Random(5_000_001); dmg = [not PASSES(shuffle_lengths(shuffle_pitches(x, rd), rd), others(i)) for i, x in enumerate(seeds) if seed_pass[i]]
    else: dmg = dmg_p
    marks["b gross damage falls below on every passing seed"] = bool(dmg) and all(dmg)
    void = a1_void or not room_ok
    out = {"clones_kept_out": kept_out / tot, "fresh_pass_share": float(np.mean(fresh_pass)), "seeds_passing_own_floor": float(np.mean(seed_pass)),
           "room_median": float(np.median(room)), "room_share_seeds_ge_0.10": float(np.mean([v >= 0.10 for v in room])),
           "walk_accepted_median": float(np.median(accepted)) if accepted else 0.0, "D0": D0, "D1": D1, "near_medoid": near,
           "part_spread_ratio": dict(zip(CT.PART_NAMES, ratio)), "template_rhos": rhos, "template_rhos_length_held": rhos_len, "mark4p_overall": overall, "mark4p_by_section_form": by_form,
           "mark4p_by_quarter_of_returning_lines": by_quarter, "walk_part_spread_ratio_VOID_for_form": None,
           "damage_fell": float(np.mean(dmg)) if dmg else None, "damage_fell_pitch_alone": float(np.mean(dmg_p)) if dmg_p else None, "VOID": void, "void_reason": ("fresh songs almost never pass" if a1_void else "") + (" no room to move" if not room_ok else ""),
           "marks": marks, "PASS": (all(marks.values()) if not void else None),
           "note": "a floor does not rank sound songs; mark 3 is not read for a floor"}
    if verbose: print(json.dumps(out, indent=1))
    return out


def selftest():
    print("stand-in 1: a floor everything passes (must not PASS: clones get in)")
    a = run(lambda s, w: True, n_seeds=12, walk=60, n_copies=5, n_fresh=60, verbose=False)
    print("  PASS" if a["PASS"] else "  not a pass", a["marks"].get("a' clones kept out (>= 0.95)"), "void" if a["VOID"] else "")
    print("stand-in 2: a floor nothing passes (must be void or fail)")
    b = run(lambda s, w: False, n_seeds=12, walk=60, n_copies=5, n_fresh=60, verbose=False)
    print("  PASS" if b["PASS"] else "  not a pass", "void:", b["void_reason"])
    ok = not a["PASS"] and not b["PASS"]; print("selftest", "2 of 2" if ok else "fails"); return ok


if __name__ == "__main__":
    if sys.argv[1:2] == ["--selftest"]: selftest()
    elif sys.argv[1:2] == ["--floor"]:
        spec = importlib.util.spec_from_file_location("fm", sys.argv[2]); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        run(m.PASSES, getattr(m, "G", CT.default_G), getattr(m, "MOVES", CT.DEFAULT_MOVES), getattr(m, "SCORE", None), n_seeds=getattr(m, "N_SEEDS", CT.N_SEEDS),
            walk=getattr(m, "WALK", 500), n_copies=getattr(m, "N_COPIES", 20), n_fresh=getattr(m, "N_FRESH", 200),
            n_room=getattr(m, "N_ROOM", 200), n_fresh4=getattr(m, "N_FRESH4", 400), max_tries=getattr(m, "MAX_TRIES", 20_000), multi_stream=getattr(m, "MULTI_STREAM", False))
