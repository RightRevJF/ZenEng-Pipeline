"""Test songs' wrapper to judging research's interface (P_join_interface/INTERFACE.md). Written 25 Dec 2026.
WRITTEN, NOT READ ON ANY INSTRUMENT. It is a thin wrapper over the learner in ../ideas (exact log2 code, JOB_B §6, with the
likeness rule of §13). Under ORDER_the_reading nothing is read before 08:00 ET on 27 Dec, and then only under a committed
EXPECTATIONS_test_songs.md. Read by formulas (the maintainer's ring of 25 Dec 10:26).

What it hears: only adapters.sound(song) (told lines; notes as (seconds, cents); the silence after a line is not used).
Events: the first note of the song is the reference pitch. A line's first note is (its pitch from the reference, its length
class); every later note is (its interval from the note before, its length class). Pitch is in semitones when within 20 cents
of one, else in whole cents. A length class is the note's length over the song's first note's length, taken to the nearest of
LENGTHS on a log scale. Events are named by order of first hearing, so the learner sees only which events are alike.

    V(song)       taught S1 = paid L - what the same lines cost once all is known (bits; higher = teaches more)
    ROUTES        R1 open load Omega (mean raw events held per line, at most 4); R2 paid L (bits); R3 taught S1 (bits);
                  R6 the dip cuts (note indices after which the online transition chance is a strict local minimum),
                  found on adapters.stream, with no line ends, so the told ends are not in what R6 reads
                  R4 (held H) and R5 (the rest) are not given: H is worked by hand only (READY_FOR_THE_27TH), and a grammar
                  for it written inside a wrapper would be a new quantity made for the test; the rest is not a quantity of
                  this listener. So test songs stands outside route R4 unless judging research rules otherwise.
    STATE(lines)  (events known, chunks known, open load of the last line, what the slots hold, the place chain's last
                  token, the lines held in the order heard), as event tuples. The last entry is there because this learner
                  forgets nothing it has held: the likeness rule prices against every stored line, and learn() reads the
                  lines in order, so without them the state would not be the whole state (added 25 Dec 12:4x, before any
                  reading). What the slots hold is the last line's events not yet taken in as a chunk, at
                  most four. The clock's phase is NOT in it: STATE is handed beats, not seconds, and the clock's constants
                  (eta, alpha, kappa0) have no source yet (RULES_listener_constants_DRAFT), so a phase would rest on placeholders.
    CLOSE(song,t) min(1, k/4), k = lines heard since the last line paid whole as a stored line (chunk or likeness)
    MEMORY_LINES  4
The moved figure (JOB_B §14) is OFF here: in an interval code a figure moved along the scale is already the same figure
apart from its first note, so a sixth price would pay twice for one likeness.
"""
import io, os, sys, math, json, contextlib
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "studies", "judging_research", "framework", "P_join_interface"))
sys.path.insert(0, os.path.join(HERE, "..", "ideas"))
import adapters as AD
with contextlib.redirect_stdout(io.StringIO()):
    import unit_learner_check as U
    import likeness_check as LK

CONSTANTS = json.load(open(os.path.join(HERE, "CONSTANTS_test_songs.json")))
LENGTHS = CONSTANTS["length classes (ratio to the first note)"][0]
TOL = CONSTANTS["ear's tolerance for a ratio (cents)"][0]
SLOTS = CONSTANTS["slots held at once"][0]
U.RANGE = CONSTANTS["event range for the code (RANGE)"][0]
MEMORY_LINES = SLOTS

def _pitch(c):
    s = round(c / 100.0)
    return int(s) if abs(c - 100 * s) <= TOL else int(round(c))
def _lclass(d, d0):
    r = d / d0
    return min(LENGTHS, key=lambda x: (abs(math.log2(r / x)), x))

def events_of(lines):
    """lines: [[(seconds, cents), ...], ...] -> lines of event tuples"""
    notes = [n for ln in lines for n in ln]
    if not notes: return []
    d0, c0 = notes[0]; out = []
    for ln in lines:
        ev = []; prev = None
        for d, c in ln:
            ev.append(("from ref", _pitch(c - c0), _lclass(d, d0)) if prev is None else ("step", _pitch(c - prev), _lclass(d, d0)))
            prev = c
        out.append(tuple(ev))
    return out

def _letters(evlines):
    name = {}; out = []
    for ln in evlines:
        s = ""
        for e in ln:
            if e not in name: name[e] = chr(0x4E00 + len(name))
            s += name[e]
        out.append(s)
    return out, {v: k for k, v in name.items()}

def _read(evlines):
    lines, back = _letters(evlines)
    E, C, prev = set(), set(), []
    paid, whole, s = [], [], []
    for x in lines:
        a = U.cost_log(x, E, C); b = LK.like_cost(x, E, prev)
        toks = U.parse_log(x, E, C)
        s.append(min(SLOTS, sum(1 for _, _, raw in toks if raw)))
        whole.append((len(toks) == 1 and not toks[0][2] and len(toks[0][0]) == len(x)) or (b is not None and b < a))
        paid.append(min(a, b) if b is not None else a)
        U.learn(x, prev, E, C); prev.append(x)
    again = []
    for x in lines:
        a = U.cost_log(x, E, C); b = LK.like_cost(x, E, prev)
        again.append(min(a, b) if b is not None else a)
    return dict(lines=lines, back=back, E=E, C=C, paid=paid, again=again, s=s, whole=whole)

def _sound_lines(song): return [n for n, _ in AD.sound(song)]

def L(song): return float(sum(_read(events_of(_sound_lines(song)))["paid"]))
def S1(song):
    r = _read(events_of(_sound_lines(song))); return float(sum(r["paid"]) - sum(r["again"]))
def OMEGA(song):
    r = _read(events_of(_sound_lines(song))); return float(sum(r["s"]) / len(r["s"])) if r["s"] else 0.0

def CUTS(song):
    # read from adapters.stream, which has no line ends (formulas' reading, 25 Dec 11:01): every note after the first is a step
    st = AD.stream(song)
    ev = events_of([[(d, c) for _, d, c in st]])[0] if st else ()
    pair, out_of, tp = {}, {}, []
    for i in range(len(ev) - 1):
        a, b = ev[i], ev[i + 1]
        tp.append(pair.get((a, b), 0) / out_of[a] if out_of.get(a) else 0.0)     # chance heard so far, before this pair
        pair[(a, b)] = pair.get((a, b), 0) + 1; out_of[a] = out_of.get(a, 0) + 1
    return [i for i in range(1, len(tp) - 1) if tp[i] < tp[i - 1] and tp[i] < tp[i + 1]]

def V(song): return S1(song)
ROUTES = {"R1": OMEGA, "R2": L, "R3": S1, "R6": CUTS}

def STATE(lines):
    """lines as read_instruments hands them: [[[beats, midi or None], ...], ...]; silences are dropped."""
    sl = [[(float(d), 100.0 * p) for d, p in ln if p is not None] for ln in lines]
    r = _read(events_of(sl))
    dec = lambda s: tuple(r["back"][ch] for ch in s)
    E = tuple(sorted(r["back"][e] for e in r["E"]))
    C = tuple(sorted(dec(c) for c in r["C"]))
    succ, p = {}, None
    E2, C2, prev2 = set(), set(), []
    for x in r["lines"]:
        _, toks = U.cost_place(x, E2, C2, succ, p); p = toks[-1] if toks else p
        U.learn(x, prev2, E2, C2); prev2.append(x)
    last = dec(p) if p else ()
    held = ()
    if r["lines"]:
        E3, C3, prev3 = set(), set(), []
        for x in r["lines"][:-1]: U.learn(x, prev3, E3, C3); prev3.append(x)
        raw = [t for t, _, israw in U.parse_log(r["lines"][-1], E3, C3) if israw]
        held = tuple(r["back"][t] for t in raw[-SLOTS:])
    return (E, C, r["s"][-1] if r["s"] else 0, held, last, tuple(dec(x) for x in r["lines"]))

def CLOSE(song, t):
    sl = _sound_lines(song)[:t]
    if not sl: return 0.0
    w = _read(events_of(sl))["whole"]; k = 0
    for x in reversed(w):
        if x: break
        k += 1
    return min(1.0, k / SLOTS)
