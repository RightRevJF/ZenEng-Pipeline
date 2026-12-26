"""Formulas' wrapper to judging research's interface for the 27th.
(studies/judging_research/framework/P_join_interface/INTERFACE.md on branch judging-research, with its addenda of
25 Dec 10:40 and 10:55 ET.) Written by the formulas window on 25 Dec 2026; read by research vectors.

It is a thin wrapper over read_lines.py and plain_listener_check.py in this folder. It was RUN ON NO INSTRUMENT.
It sees a song only through adapters.sound, and uses nothing but the seconds and the cents handed over.
No chance is used anywhere in it, so two runs are the same to the last bit.

WHAT IT DECLARES (the interface's table, column "Formulas")
  V            "understood late": the bits of Paid, in the second half of the song's lines, that a second hearing
               spares using only what foretold rightly in the first (ONE_PAGE lines 2 and 9; read_lines' und2).
               SIGN: higher is better. The budget is NOT used in V, because I have not sized it (ONE_PAGE, "the one
               thing it most lacks"). So V alone does not keep disorder out; ONE_PAGE says a budget must.
  LINE ENDS    told (adapters.sound gives the lines). Alone, my listener does not find them.
  SILENCES     not in my ledger. The silence after a line is not heard by this wrapper.
  PITCH        a place in the tune's own frame: the rank of the pitch among the pitches the whole tune uses, cents
               rounded to the cent. No key, no scale and no anchor note is used. The frame is taken from the whole
               tune before listening, as --range was in read_lines.py.
  LENGTH       seconds, rounded to the thousandth. A note is its place and its length together.
  STATE        after the lines given: the figures; the room (at each size, each kind by its own name, with the forms
               heard); the open nest; the frame; the rest; the readiness counts. Pitches inside it are semitones
               above MIDI 54, lengths are beats rounded to the thousandth. After four lines nothing has yet been put
               down, so the state holds the four lines whole: two beginnings are metamers to this listener only if
               they are the same notes.
  P2           V does NOT claim a tune part plus a time part: a figure is pitch and length together.
  CLOSE        my listener is told that units go in doublings, so its expectation that a line closes is by the count
               alone: of the sizes open before line t, the share that line t closes. It does not look at the notes.
  MEMORY_LINES 16: the largest unit it holds.
  P6           V does NOT claim one way. The arrow is not a law (ONE_PAGE line 10).
  ROUTES       R2 Paid; R3 Learned (Paid less News); R4 Held at the end; R5 the rest, as a pitch class.
               R1 (open load) and R6 (line ends) are not mine: no sameness is claimed for them.
  BESIDE       "understood": the same sum as V over every line of the song, not the second half alone (read_lines' und).
               Reported beside V with no verdict, at judging research's invitation of 25 Dec 18:27 and in keeping with
               the maintainer's ruling of 15:06. It claims nothing.
  THE ROOM     my "room of four" is NOT declared the same four as the other windows' slot count. Mine is four kinds
               at each of four sizes, and four forms of a kind, and I took it; I did not derive it (OPEN_QUESTIONS 11).
"""
import os, sys, json
from math import log2
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
try:
    import adapters as AD
except ImportError:
    sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "studies", "judging_research", "framework", "P_join_interface"))
    import adapters as AD
import read_lines as RL
P = RL.P

NAME = "formulas"
V_NAME = "understood late (bits)"
V_SIGN = "higher is better"
LINE_ENDS = "told"
CLAIMS_SUM = False        # P2: no claim that V is a tune part plus a time part
CLAIMS_ONE_WAY = False    # P6: nothing claimed
MEMORY_LINES = 16

CONSTANTS = json.load(open(os.path.join(HERE, "CONSTANTS_formulas.json")))
_c = lambda k: CONSTANTS[k][0]
assert _c("sizes_in_lines") == list(P.SIZES) and _c("room_kinds_at_each_size") == P.CAP and _c("price_of_a_known_place_bits") is None

def _lines(song):
    """the one door: seconds and cents in; (place, seconds) out"""
    S = AD.sound(song)
    cents = sorted({int(round(c)) for notes, _ in S for _, c in notes})
    place = {c: i + 1 for i, c in enumerate(cents)}
    lines = [([(round(d, _c("length_rounding_decimals")), place[int(round(c))]) for d, c in notes], round(r, _c("length_rounding_decimals"))) for notes, r in S]
    return lines, cents

_memo = {}
def _read(song):
    lines, cents = _lines(song); k = repr(lines) + repr(cents)
    if k not in _memo:
        if len(_memo) > 2000: _memo.clear()
        out = RL.read_lines(lines, None, moves=_c("moved_figure_on"), part=_c("likeness_in_part_on"), family=_c("families_on"),
                            bpm=60.0, show=False, lean=True)
        out["rest_pc"] = int(round(cents[out["rest"] - 1] / 100.0)) % 12
        _memo[k] = out
    return _memo[k]

def V(song): return float(_read(song)["und2"])

ROUTES = {
    "R2": lambda song: float(_read(song)["paid"]),
    "R3": lambda song: float(_read(song)["paid"] - _read(song)["news"]),
    "R4": lambda song: float(_read(song)["held"]),
    "R5": lambda song: _read(song)["rest_pc"],
}

BESIDE = {"understood": lambda song: float(_read(song)["und"])}

def CLOSE(song, t):
    """of the sizes open before line t (0-based), the share that line t closes; 0 when nothing is open"""
    opened = [z for z in P.SIZES if t % z]
    return sum(1 for z in opened if (t + 1) % z == 0) / len(opened) if opened else 0.0

def STATE(lines):
    """lines: [[beats, midi or None], ...] a line, as read_instruments.py hands them. Exact; nothing in it is chance."""
    nd = 3
    raw = [tuple((int(m) - 54, round(float(d), nd)) for d, m in ln if m is not None) for ln in lines]
    pitches = sorted({p for ln in raw for p, _ in ln}); place = {p: i + 1 for i, p in enumerate(pitches)}; back = {v: k for k, v in place.items()}
    bb = [tuple((place[p], d) for p, d in ln) for ln in raw]
    q = len(pitches); m = len({d for ln in bb for _, d in ln})
    P.CH = RL.changes(1, q, _c("moved_figure_on")); P.PER_NOTE = log2(q) + log2(m); P.PART = _c("likeness_in_part_on"); P.FAMILY = _c("families_on"); P.JUNK = RL.JUNK if _c("moved_figure_on") else None
    try:
        L1, _ = P.run(bb)
        absolute = lambda U: tuple(tuple((back[p], d) for p, d in ln) for ln in U)
        figures = tuple(sorted(L1.key((f,)) for f in L1.figs))
        room = tuple((z, tuple(sorted((k, tuple(sorted({absolute(U) for U in L1.tab[z] if L1.key(U) == k})))
                                      for k in {L1.key(U) for U in L1.tab[z]}))) for z in sorted(P.SIZES))
        n = len(bb); nest = tuple((z, n % z) for z in sorted(P.SIZES) if n % z)
        r, kappa, _last = RL.rest_of(bb)
        return (("figures", figures), ("room", room), ("open nest", nest), ("frame", tuple(pitches)),
                ("rest", back[r], round(kappa, 6)), ("readiness", L1.alt, L1.heard))
    finally:
        P.CH = (("e", P.E), ("t", P.T), ("b", P.Bk), ("tb", P.TB)); P.PER_NOTE = None; P.PART = False; P.FAMILY = False; P.JUNK = None

if __name__ == "__main__":
    # a made-up song in the record's own shape, to show what the wrapper hands back; no instrument is read
    made_up = {"tempo_bpm": 120, "sections": [{"lines": [
        [[1, 64], [1, 65], [2, 62]], [[1, 62], [1, 64], [2, 60]], [[1, 60], [1, 62], [2, 59]], [[1, 60], [3, 59], [2, None]],
        [[1, 65], [1, 67], [2, 64]], [[1, 62], [1, 64], [2, 60]], [[1, 60], [1, 62], [2, 59]], [[1, 59], [3, 57], [2, None]]]}]}
    print("V (%s; %s): %.4f" % (V_NAME, V_SIGN, V(made_up)))
    print("routes:", {k: (round(f(made_up), 4) if k != "R5" else f(made_up)) for k, f in sorted(ROUTES.items())})
    print("beside V:", {k: round(f(made_up), 4) for k, f in sorted(BESIDE.items())})
    print("CLOSE for lines 0 to 7:", [round(CLOSE(made_up, t), 2) for t in range(8)], "| MEMORY_LINES", MEMORY_LINES)
    st = STATE(made_up["sections"][0]["lines"][:4])
    for part in st: print("STATE", part[0], "::", repr(part[1:])[:230])
    print("constants:", len(CONSTANTS), "entries, read from CONSTANTS_formulas.json")
