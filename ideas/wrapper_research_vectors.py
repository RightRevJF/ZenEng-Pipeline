"""Research vectors' wrapper to judging research's interface for the 27th.
(studies/judging_research/framework/P_join_interface/INTERFACE.md on branch judging-research, with its addenda of
25 Dec 10:40 and 10:55 ET.) Written by the research vectors window on 25 Dec 2026; to be read by test songs.

A thin wrapper over this folder's scripts (open_load, one_page_check, the_beat_check, the_frame_check, the_return,
online_signs). It was RUN ON NO INSTRUMENT. It sees a song only through adapters.stream: onsets, lengths and cents,
with NO line ends. No chance is used, so two runs are the same to the last bit.

WHAT IT DECLARES (the interface's table, column "Research vectors")
  V            H, the slot-seconds held open (ONE_PAGE line 6): the sum, over every group the listener holds (each line
               until its end is certain, and each stanza), of the seconds it stays open. SIGN: lower is easier to hold.
               The system claims no more than that: it does not claim that easier is better.
  LINE ENDS    FOUND, from the stream alone: the beat (from seconds), lengths in beats, the frame (pitch classes as
               peaks at 20 cents, from cents), then line ends where a long note, a silence (the gap to the next onset)
               or a return of the line's opening figure falls (the_return.cut_with_return). The last note always ends.
  SILENCES     heard as the gap between a note's end and the next onset; one of the end-signs.
  PITCH        steps on the frame found from the cents, counted from the lowest class found. No key, no anchor note.
               The frame is taken from the whole tune before listening (as formulas' is): not one-way, said here.
  STATE        (rounding declared in STATE's docstring) after the lines given: the open groups (each with its opening figure: steps and lengths of its first
               three notes), the end-sign counts learned so far (online_signs: on ends, on other notes, for long,
               silence, reset), sigma (attention's aim), the kinds of length and the frame.
  P2           V does NOT claim a tune part plus a time part. (ONE_PAGE claims the ear's cost separable from every
               rhythmic quantity; V is H, which pitch reaches through the return and the reset, so it is not a sum.)
  CLOSE        the chance that TOLD line t ends a stanza (P3 tells lines), from told lines 0..t-1 alone: the beat is
               found from their seconds only, and the stanza lengths heard give a hazard with half counts. The end-signs
               fall on line t, which is not yet heard, so only the lengths can speak. (Amended 25 Dec 11:45 at test
               songs' reading: it had read the found lines of the whole song, so it could rest on notes after t-1.)
  MEMORY_LINES 4: four slots, given in lines (the four things held).
  P6           V CLAIMS ONE WAY: the same notes reversed (lines last to first, each line's notes last to first) hold
               more, so V is larger backwards (ONE_PAGE line 10; on the made-up songs 1.43 to 1.88 times).
  ROUTES       R1 the mean open load (Omega); R4 the rule count; R5 the rest, as a pitch class 0..11 (the pitch that
               sounds when least is open, taught before the last note); R6 the found line ends, as the index of the
               last note of each found line.
  SHARED       20 cents and the four slots, shared with test songs as the interface says (and nothing else).
"""
import os, sys, json, io, re, math, contextlib, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
try:
    import adapters as AD
except ImportError:
    sys.path.insert(0, os.path.join(HERE, "..", "studies", "judging_research", "framework", "P_join_interface"))
    import adapters as AD
with contextlib.redirect_stdout(io.StringIO()):
    from the_beat_check import find_beat
    from the_frame_check import to_steps
    from the_return import cut_with_return
    from one_page_check import check
    from open_load import load, reverse
    import online_signs as OS

NAME = "research_vectors"
V_NAME = "H, slot-seconds held open (ONE_PAGE line 6)"
V_SIGN = "lower is easier to hold (not claimed better)"
LINE_ENDS = "found"
CLAIMS_SUM = False
CLAIMS_ONE_WAY = True     # P6: reversed copies hold more (V larger backwards)
MEMORY_LINES = 4
CONSTANTS = json.load(open(os.path.join(HERE, "CONSTANTS_research_vectors.json")))

def _hear(song):
    """the one door: onsets, lengths and cents, no line ends. Returns (lines found in steps and beats, tempo, the
    cents of every note in order, the frame)."""
    S = AD.stream(song)
    secs = []
    for i, (on, d, c) in enumerate(S):
        gap = (S[i + 1][0] - (on + d)) if i + 1 < len(S) else 0.0
        secs.append(([(d, c)], max(0.0, round(gap, 6))))
    (sc, P, k, fit), tat = find_beat(secs)
    beats = [([(round(d / P, 6), c) for d, c in ln], round(r / P, 6)) for ln, r in secs]
    steps, cl = to_steps(beats)
    stream = [(ln[0][0], ln[0][1], r) for ln, r in steps]
    lines, why = cut_with_return(stream)
    return lines, 60.0 / P, [c for _, _, c in S], cl

_memo = {}
def _read(song):
    lines, tempo, cents, cl = _hear(song); key = repr(lines) + repr(round(tempo, 6)) + repr(cents)
    if key in _memo: return _memo[key]
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf): check(lines, "wrapper", tempo)
    txt = buf.getvalue()
    o, stz, H, omega, peak, lag, Ts = load(lines, tempo)
    rules = float(re.search(r"total ([0-9.]+) \(literal", txt).group(1))
    # the rest, taught before the last note, from the open load (as the_ear_check), then as a pitch class from cents
    groups = [(s, c) for s, e, c, cue, cl_ in o] + stz
    notes = []
    t = 0.0
    for ln, r in lines:
        for d, p in ln: notes.append((t, d, p)); t += d
        t += r
    rb, wb = {}, {}
    for on, d, p in notes[:-1]:
        op = sum(1 for s, c in groups if s <= on + d - 1e-9 < c); rb[p] = rb.get(p, 0) + op * d; wb[p] = wb.get(p, 0) + d
    if rb:
        rest = min(rb, key=lambda p: (rb[p] / wb[p], p))
        rc = st.mean(c for (on, d, p), c in zip(notes, cents) if p == rest)
    else: rc = cents[-1]
    ends, n = [], 0
    for ln, r in lines: n += len(ln); ends.append(n - 1)
    out = {"H": float(H), "omega": float(omega), "rules": rules, "rest_pc": int(round(rc / 100.0)) % 12, "ends": ends, "lines": lines, "tempo": tempo}
    if len(_memo) > 2000: _memo.clear()
    _memo[key] = out
    return out

def V(song): return float(_read(song)["H"])

ROUTES = {
    "R1": lambda song: float(_read(song)["omega"]),
    "R4": lambda song: float(_read(song)["rules"]),
    "R5": lambda song: _read(song)["rest_pc"],
    "R6": lambda song: list(_read(song)["ends"]),
}

def _stanza_lengths(lines):
    o, stz, *_ = load(lines)
    lens, start = [], 0
    for i, x in enumerate(o):
        if x[4]: lens.append(i + 1 - start); start = i + 1
    return lens, start

def CLOSE(song, t):
    """the chance that TOLD line t (0-based; P3 tells lines, INTERFACE §1) ends a stanza, having heard told lines
    0..t-1 and nothing after: the beat is found from those lines' seconds alone, pitch is taken as the semitone of the
    cents (no frame is needed: a stanza closes by a silence or a reset), and the listener's commits on those lines give
    the stanza lengths heard. Of the stanzas heard, the share that ended at the length the current stanza reaches with
    line t, among those that reached it (half counts). Nothing is heard of line t itself."""
    S = AD.sound(song)
    if t <= 0 or t > len(S): return 0.5
    heard = S[:t]
    (sc, P, k, fit), tat = find_beat([(list(ln), r) for ln, r in heard])
    lines = [([(round(d / P, 6), int(round(c / 100.0))) for d, c in ln], round(r / P, 6)) for ln, r in heard]
    lens, start = _stanza_lengths(lines)
    m = t - start + 1
    eq = sum(1 for L in lens if L == m); ge = sum(1 for L in lens if L >= m)
    return (eq + 0.5) / (ge + 1.0)

def STATE(lines):
    """lines: [[beats, midi or None], ...] a line, as read_instruments.py hands them. Nothing in it is chance. ROUNDING,
    declared (INTERFACE §2): opening-figure lengths to 3 places (beats), sigma to 6 places (cycles), the kinds of length to
    3 places (beats), the frame's classes to 0.1 cent; the steps and the sign counts are exact integers."""
    song = []
    for ln in lines:
        notes = [(float(d), int(m)) for d, m in ln if m is not None]; rest = sum(float(d) for d, m in ln if m is None)
        if notes: song.append((notes, rest))
    flat = [(d, 100 * m) for ln, r in song for d, m in ln]
    steps, cl = to_steps([([(d, c) for d, c in [(d, 100 * m) for d, m in ln]], r) for ln, r in song])
    o, stz, H, omega, peak, lag, Ts = load(steps)
    open_groups = tuple((i, tuple(b[1] - a[1] for a, b in zip(ln[:3], ln[1:3])), tuple(round(x[0], 3) for x in ln[:3]))
                        for i, ((ln, r), x) in enumerate(zip(steps, o)) if x[2] > Ts - 1e-9)
    rows = OS.signs_of(steps); cnt = {k: [0, 0] for k in ("long", "silence", "reset", "return")}
    for row in rows:
        for sg, last in row:
            for k, v in sg.items():
                if v and k in cnt: cnt[k][0 if last else 1] += 1
    iois = [b - a for a, b in zip([0] + [sum(d for d, _ in flat[:i + 1]) for i in range(len(flat) - 1)], [sum(d for d, _ in flat[:i + 1]) for i in range(len(flat))])]
    e = [x - round(x * 4) / 4 for x in iois]
    sigma = max(CONSTANTS["sigma0_cycle"][0], math.sqrt(sum(x * x for x in e) / len(e))) if e else CONSTANTS["sigma0_cycle"][0]
    with contextlib.redirect_stdout(io.StringIO()):
        from one_page_check import kinds
    kl = tuple(round(k, 3) for k in kinds([d for d, _ in flat]))
    return (("open groups", open_groups), ("sign counts", tuple(sorted((k, tuple(v)) for k, v in cnt.items()))),
            ("sigma", round(sigma, 6)), ("kinds of length", kl), ("frame", tuple(round(c, 1) for c in cl)))

if __name__ == "__main__":
    made_up = {"tempo_bpm": 120, "sections": [{"lines": [
        [[1, 64], [1, 65], [2, 62]], [[1, 62], [1, 64], [2, 60]], [[1, 60], [1, 62], [2, 59]], [[1, 60], [3, 59], [2, None]],
        [[1, 65], [1, 67], [2, 64]], [[1, 62], [1, 64], [2, 60]], [[1, 60], [1, 62], [2, 59]], [[1, 59], [3, 57], [2, None]]]}]}
    print("V (%s; %s): %.4f" % (V_NAME, V_SIGN, V(made_up)))
    print("routes:", {k: f(made_up) for k, f in sorted(ROUTES.items())})
    print("CLOSE for lines 0 to 7:", [round(CLOSE(made_up, t), 3) for t in range(8)], "| MEMORY_LINES", MEMORY_LINES)
    for part in STATE(made_up["sections"][0]["lines"][:4]): print("STATE", part[0], "::", repr(part[1:])[:200])
    print("constants:", len(CONSTANTS), "entries, read from CONSTANTS_research_vectors.json")
