"""'I Took Him for the Gardener V4': step 1 of coord/PLAN_breakthrough.md. Song 32 written again the way the original was written
(studies/production/song32/HOW_SONG_32_WAS_MADE.md): the design and the key lines written note by note by the songwriting session, the
free lines filled by the ORIGINAL's own search (songs/p32/melody_p32.py: its rhythm walk, its cell grammar, its deaths, its design checks
and its composite), then a read-through (finalize_v4.py) and parts with a job for each player (build_v4.py).

What is the original's, kept as its design decisions: the form, the lyric, the chords, the caps' staircase, the title cell, the seed, the
summit on EARTH (A5), the turn of mode on MARY and of meaning on 'and he was', the silences, verse 4, the last line.

What is new in V4, each a judgement written here with its reason:
  1. THE REFRAIN'S LAST LINE IS DESIGNED: just(G4) | TELL(A4) me(C5) WHERE(D5) he's(A4) | GONE(A4), the original's own edit 1 written
     in from the start: the question word takes the refrain's peak and GONE stops on A over A, the half cadence. Lines 2 and 3 are
     searched, as the original's were (a first try designed them too and the original's composite scored that refrain 0.18 for
     realness against the search's 0.50; the session's two lines are kept as candidates for the read-through, finalize_v4.py,
     which did not choose them).
  2. THE NAME, LINE 3 IS DESIGNED: and(F4) then(G4) he(A4) ON(C5)-ly(C5) | SAID(Bb4) my(G4) NAME(A4). It climbs to 'only' and then falls
     into the silent bar, so the room empties while she is still falling. (The search's line sat on G4 and B-flat 4.)
  3. 'MARY' IS SUNG AS A CALL (finding 105): MA on F#5, '-ry' a third down on D5, like a name spoken across a garden. The anchor line is
     exempt from rule 21.7a (the feminine tail repeating its stress's pitch), as finding 105 asks; no other line is.
  4. 'AND I SAID' IS NO LONGER FORCED TO B4 (finding 100): and(A4) I(B4) SAID(D5) after the voice's silence, rising into the answer;
     rab(A4) BO(E5) ni(C#5): the stress on the dominant, and the last syllable falls to the leading note, so the song is not over.
  5. REFRAIN 3, LINE 4 IS DESIGNED: come(E5) back(D5) to(B4) TEND(E5) his(D5) OWN(C#5). The original's walked line sat on E5 five times
     after the summit; this one comes down from the summit with one turn and stops open on the leading note, over A.
The refrain's lines 2-3, the verse lines 2-4 and the Name's lines 1-2 are the search's, read through afterwards (finalize_v4.py)."""
import collections, hashlib, json, math, os, pickle, random, sys
sys.path[:0] = ["/home/claude/p32", "/home/claude/carol", "/home/claude/pop"]
import melody_p32 as M

OUT = "/home/claude/p32/v4"
os.makedirs(OUT, exist_ok=True)
to_major = M.to_major
TITLE_CELL, SEED8, SEED_V1 = M.TITLE_CELL, M.SEED8, M.SEED_V1
GOD, V4L2, V4L3, V4L4, EARTH = M.GOD, M.V4L2, M.V4L3, M.V4L4, M.EARTH
R_L2 = [(-1, 1, 72), (0, 2, 70), (2, 1, 69), (3, 2, 67), (5, 1, 65), (6, 4, 69)]                       # the | FIRST one OUT at | DAWN
R_L3 = [(-1, 1, 65), (0, 2, 69), (3, 1, 72), (4, 1, 70), (5, 1, 69), (6, 1, 67), (7, 1, 67), (8, 1, 64)]  # i | SAID, SIR if you | CAR-ried him
R_L4 = [(-1, 1, 67), (0, 2, 69), (2, 1, 72), (3, 2, 74), (5, 1, 69), (6, 4, 69)]                       # just | TELL me WHERE he's | GONE
NAME3 = [(0, 1, 65), (1, 1, 67), (2, 1, 69), (3, 1, 72), (4, 1, 72), (6, 1, 70), (7, 2, 67), (9, 2, 69)]  # and then he ON-ly | SAID my NAME
MARY = [(0, 4, 78), (4, 1, 74), (13, 1, 69), (14, 1, 71), (15, 1, 74), (17, 1, 69), (18, 2, 76), (20, 1, 73)]  # MA-ry | . | and I SAID, rab-BO-ni
R3_L4 = [(0, 1, 76), (1, 1, 74), (2, 1, 71), (3, 2, 76), (5, 1, 74), (6, 4, 73)]                       # COME BACK to TEND his OWN
LAST5 = M.LAST5
EXEMPT_TAIL = {("The Name", 3)}                                                                    # finding 105: the anchor calls

put, join_ok, retry, shift, draw, PRIORS = M.put, M.join_ok, M.retry, M.shift, M.draw, M.PRIORS
SECS, STARTS, SINGS, CAP, rng_of = M.SECS, M.STARTS, M.SINGS, M.CAP, M.rng_of


def generate(rng):
    out, plans, log = {}, {}, []
    def pk_of(ns, sec):
        st = STARTS[sec][1]; return max(0, st - min(n[0] for n in ns))
    T = put("Refrain 1", 0, TITLE_CELL); L4 = put("Refrain 1", 3, R_L4)
    drawn = draw(rng, PRIORS)
    if drawn[3] == drawn[0]: drawn = drawn[:3] + "D"
    def refrain():                                                              # lines 2-3 searched as the original's were
        rb = rng.uniform(67.0, 69.5)
        cens = [None, lambda j, n: rb, lambda j, n: rb + 1.5 * math.sin(j / max(1, n - 1) * math.pi), None]
        r = M.build_cells("Refrain 1", rng, cens, 62, CAP["Refrain 1"], 7, drawn, 2, skip=(0, 3),
                          fixed_by_line={1: {-1: 69}}, first_maxpk=3,
                          conds={1: lambda sl: sl[-1] == 6 and sl[0] >= -2, 3: lambda sl: sl[0] == -1}, log=log, after_pk=0)
        if r is None: return None
        ns = sorted(T + r[0] + L4, key=lambda n: n[0])
        for i in range(3):
            if not join_ok([n for n in ns if n[4] == i], [n for n in ns if n[4] == i + 1]): return None
        return ns
    R1 = retry(refrain, 12)
    if R1 is None: return None, "refrain"
    out["Refrain 1"] = R1; out["Refrain 2"] = shift(R1, "Refrain 1", "Refrain 2")
    plans["Refrain 1"] = f"{drawn} (line 1 the title cell; line 4 designed: WHERE on D5, GONE on A4 over A); DAWN on A4 over F (aimed)"
    plans["Refrain 2"] = "refrain 1's notes (by construction)"
    l2 = [n for n in R1 if n[4] == 1]; d2 = SECS["Refrain 3"][1]["at"] - SECS["Refrain 1"][1]["at"]
    R3 = put("Refrain 3", 0, [(o, d, to_major(p)) for o, d, p in TITLE_CELL]) + [(o + d2, d, to_major(p), x, 1) for o, d, p, x, _ in l2]
    R3 += put("Refrain 3", 2, EARTH) + put("Refrain 3", 3, R3_L4) + put("Refrain 3", 4, LAST5)
    R3.sort(key=lambda n: n[0])
    for i in range(4):
        if not join_ok([n for n in R3 if n[4] == i], [n for n in R3 if n[4] == i + 1]): raise SystemExit(f"design: refrain 3 join {i + 1}")
    out["Refrain 3"] = R3
    plans["Refrain 3"] = "designed whole: the cell and line 2 in D major; EARTH on A5; come back to tend his own falls with one turn to C#5 over A; the cell, a bar's silence, and he WAS"
    V4 = put("Verse 4", 0, GOD) + put("Verse 4", 1, V4L2) + put("Verse 4", 2, V4L3) + put("Verse 4", 3, V4L4)
    out["Verse 4"] = V4; plans["Verse 4"] = "designed (the original's climb): EVE on D5, MADE on E5, CALLED on E5, AN- on F#5, NAME on C#5 over A"
    for sec, nx in [("The Name", "Verse 4"), ("Verse 3", "The Name"), ("Verse 2", "Refrain 2"), ("Verse 1", "Refrain 1")]:
        apk = pk_of(out[nx], nx); lo, cap = rng_of(sec)
        n_ = len(SECS[sec]); pl = draw(rng, PRIORS)[:n_]
        vb = rng.uniform(lo + 2.5, lo + 5.0)                                                       # the verses low: the dark
        if sec == "The Name": vb = rng.uniform(68.0, 70.0)
        offs = [rng.choice([-1, 0, 0.5, 1]) for _ in range(n_)]
        cens = [lambda j, m, o=o: vb + o + 1.0 * math.sin(j / max(1, m - 1) * math.pi) for o in offs]
        conds, skip = {}, ()
        if sec.startswith("Verse"):
            skip = (0,); conds = {1: (lambda sl: sl[0] >= 0) if sec == "Verse 1" else (lambda sl: sl[0] >= -1)}
        if sec == "The Name": skip = (2, 3); conds = {2: lambda sl: sl[0] >= 0}                         # line 3 (designed) starts on its downbeat
        rr = retry(lambda: M.build_cells(sec, rng, cens, lo, cap, 7, pl, 2, after_pk=(apk if sec != "The Name" else 0),
                                         log=log, first_maxpk=3, conds=conds, skip=skip, fixed_by_line={}), 10)
        if rr is None: return None, sec
        ns = rr[0]
        if sec == "The Name":
            l3 = put(sec, 2, NAME3); m = put(sec, 3, MARY); l2 = [n for n in ns if n[4] == 1]
            if not join_ok(l2, l3): return None, "the Name: into line 3"
            if not join_ok(m, [n for n in out["Verse 4"] if n[4] == 0]): return None, "the Name: into verse 4"
            ns = sorted(ns + l3 + m, key=lambda n: n[0]); plans[sec] = f"lines 1-2 {pl[:2]}; line 3 designed (ON-ly on C5, falling into the silent bar to NAME on A4); MARY designed (a call: F#5 to D5)"
        else:
            sd = put(sec, 0, SEED_V1 if sec == "Verse 1" else SEED8); l2_ = [n for n in ns if n[4] == 1]
            if not join_ok(sd, l2_): return None, f"{sec}: seed join"
            ns = sorted(ns + sd, key=lambda n: n[0]); plans[sec] = f"line 1 the seed (designed); lines 2-4 {pl[1:]}"
        out[sec] = ns
    allz = sorted([(o, d, p, x, (s_, i), s_) for s_ in SINGS for o, d, p, x, i in out[s_]], key=lambda n: n[0])
    for j in range(len(allz) - 1):
        a, b = allz[j], allz[j + 1]
        if b[0] <= a[0]: return None, f"join:{a[5]}>{b[5]}"
        if a[4] != b[4] and a[0] + a[1] > b[0] - 1:
            nd = b[0] - 1 - a[0]
            if nd < 1: return None, f"join:{a[5]}>{b[5]}"
            allz[j] = (a[0], nd) + a[2:]
    for s_ in SINGS: out[s_] = [(o, d, p, x, k_[1]) for o, d, p, x, k_, ss in allz if ss == s_]
    out["plans"] = plans; out["cell_log"] = log
    return out, None


DESIGNED = set(M.DESIGNED) | {("Refrain 1", 3), ("Refrain 2", 3), ("The Name", 2), ("Refrain 3", 3)}


def evaluate(c):
    """The original's evaluate, unchanged but for two things the design asks: the newly designed lines count as designed (as the
    original's designed lines did: no death for a weak syllable on a designed peak, no count for a designed line's ending), and the
    anchor line ('Mary. And I said, Rabboni.') is exempt from 21.7a's feminine tail, as finding 105 asks."""
    saved = (M.DESIGNED, M.fem_tail)
    M.DESIGNED = DESIGNED
    real_tail = M.fem_tail
    anchor = list(SECS["The Name"][3]["syl"])
    def fem(syl):                                                  # the anchor line is given no feminine tail (finding 105)
        return 0 if list(syl) == anchor else real_tail(syl)
    M.fem_tail = fem
    try:
        return M.evaluate(c)
    finally:
        M.DESIGNED, M.fem_tail = saved


def fingerprint(c): return M.fingerprint(c)


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 600
    rng = random.Random(20261129 + 32)                                                              # V4's own seed, written before the run
    made, deaths, alive, tries, unb = 0, collections.Counter(), [], 0, 0
    while made < N and tries < N * 40:
        tries += 1
        c, err = generate(rng)
        if err: deaths["generate:" + err] += 1; unb += 1; continue
        made += 1
        cert, meas = evaluate(c)
        if cert: deaths[cert[0]] += 1; continue
        c["meas"] = meas; c["fp"] = fingerprint(c); alive.append(c)
    alive.sort(key=lambda c: -c["meas"]["composite"])
    order_fp = hashlib.sha1("".join(c["fp"] for c in alive).encode()).hexdigest()[:12]
    print(f"built {made} (attempts {tries}, unbuildable {unb}), survivors {len(alive)}, order frozen {order_fp}")
    for k, v in deaths.most_common(20): print(f"   {v:6d}  {k}")
    for c in alive[:6]:
        m = c["meas"]
        print(f"{c['fp']} comp {m['composite']:.3f} real {m['realness']:.2f} IC {m['IC']:.2f} CMP {m['CMP']:.2f} M {m['M_horizon']:.2f} fit {m['fit']:.2f} lift {m['lift']:+.1f}")
    pickle.dump(dict(alive=alive, deaths=deaths, made=made, tries=tries, order_fp=order_fp, survivors=len(alive)), open(f"{OUT}/melody_result_v4.pkl", "wb"))
