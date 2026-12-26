"""The joined instrument's wrapper to judging research's interface for the 27th (INTERFACE.md, column "Joined",
with its addenda of 25 Dec 10:40 and 10:55 ET). Written by research vectors on 25 Dec 2026; to be read by formulas.
It leans on files not on branch research-vectors: formulas' read_lines.py, plain_listener_check.py, wrapper_formulas.py
(branch formulas at 65efd6c7 or later) and test songs' wrapper/test_songs.py (main); read with those trees in place.

THE JOIN: told only sound (adapters.stream: onsets, lengths, cents; no line ends). Research vectors' listener finds
the beat, the frame and the line ends (wrapper_research_vectors._hear). Those found lines, with each note's seconds and
a pitch place (the rank of its cents among the pitches the whole tune uses, as formulas' own wrapper ranks them), are
handed to formulas' ledger (read_lines.read_lines, lean, with formulas' own switches from its CONSTANTS file). Both read
the same found lines. It was RUN ON NO INSTRUMENT. No chance is used.

WHAT IT DECLARES
  V            V_joined, FIXED by the maintainer's ruling of 25 Dec 15:06 ET: what is understood in the second half of the
               song, in bits, higher better, computed on research vectors' found line ends, with pitches as places in the
               tune's own frame. (The clause "with pitches priced by the ear both windows now share" is STRUCK: no ear's
               price and no budget enter the verdict.) Its exact definition, formulas' seven lines of 14:25:
                 1. The notes are taken as adapters.stream gives them: seconds and cents, no line ends.
                 2. Research vectors' finder cuts them into lines.
                 3. Each note becomes a place and a length. The place is the rank of its pitch (cents rounded to the cent)
                    among the pitches the whole tune uses. The length is its seconds, rounded to the thousandth.
                 4. Formulas' plain listener (read_lines.read_lines(found lines, lean=True), with the switches of
                    CONSTANTS_formulas.json) hears the found lines once, from nothing. Line i costs Paid(i) bits.
                 5. It hears them again, starting from only what foretold rightly at least once in the first hearing
                    (used_only). Line i then costs N(i) bits.
                 6. V_joined = the sum of Paid(i) - N(i) over the lines from index floor(n/2) on, n being the number of
                    found lines. In bits; higher is better.
                 7. No pitch is priced by an ear and no budget is used. The beat enters only through where the finder cuts.
               ITS LIMIT, on record before the reading (formulas, 14:31; the maintainer, 15:06): it is near nothing for a
               loop, for a song with no returns, and for any song whose second half only returns to its first.
  CONDITIONS   reported beside V and not folded into it (the maintainer's word): Paid per second against a budget of
               ten bits a second (test songs' sourced figure, with its factor of two said); the count of crossings;
               whether the song stops on the rest it taught. CONDITIONS(song) returns them.
  LINE ENDS    found (research vectors' finder), as INTERFACE §1 requires of the joined instrument.
  SILENCES     heard by research vectors' finder (the gap to the next onset ends a line); handed to formulas' ledger
               as the silence after a line, which formulas' ledger does not yet price (its own declaration).
  PITCH        for the finder: steps on the frame found at 20 cents; for formulas' ledger: the rank of the cents
               among the whole tune's pitches. Both frames are taken from the whole tune before listening.
  P2           V does NOT claim a tune part plus a time part (formulas' declaration, which this V is).
  CLOSE        research vectors' CLOSE (told lines 0..t-1 only; stanza-length hazard); P3 tells lines.
  MEMORY_LINES 4 (the slots), the one value shared with test songs. Formulas' room of four is NOT the same four.
  P6           V does NOT claim one way (formulas' V). Research vectors' H, which does, is route R1's source, not V.
  ROUTES       all six of INTERFACE §3, each from the system that claims it, on the same found lines:
               R1 research vectors' Omega; R2 formulas' Paid; R3 formulas' Learned (Paid less News);
               R4 formulas' Held at the end; R5 formulas' rest, as a pitch class; R6 research vectors' found ends.
  STATE        the union of the three windows' STATE (research vectors', formulas' and test songs' own wrappers).
               (Amended 25 Dec 12:50 at formulas' reading: it had handed research vectors' state alone.)
  CONSTANTS    the union of both windows' files, each entry under its window's prefix; the shared ones (20 cents;
               the slots) at one value.
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
for p in (HERE, os.path.join(HERE, "..", "reports", "formulas", "ideas")):
    if p not in sys.path: sys.path.insert(0, p)
import importlib.util
import wrapper_research_vectors as RV
AD = RV.AD
import read_lines as RL
def _load(name, *rel):
    p = os.path.join(HERE, "..", *rel)
    spec = importlib.util.spec_from_file_location(name, p); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
FW = _load("wrapper_formulas", "reports", "formulas", "ideas", "wrapper_formulas.py")              # formulas' own wrapper
TS = _load("test_songs_wrapper", "studies", "math_checks_test_songs", "wrapper", "test_songs.py")    # test songs' own wrapper

NAME = "joined"
V_NAME = "V_joined (fixed 25 Dec 15:06): understood in the second half (bits), on research vectors' found line ends, pitches as places in the tune's own frame"
V_SIGN = "higher is better (formulas' declaration)"
LINE_ENDS = "found"
CLAIMS_SUM = False
CLAIMS_ONE_WAY = False
MEMORY_LINES = 4
CONSTANTS = json.load(open(os.path.join(HERE, "CONSTANTS_joined.json")))
_F = FW.CONSTANTS                     # formulas' switches read from formulas' own file (formulas' reading, 12:33)
assert {k[len("formulas:"):]: v for k, v in CONSTANTS.items() if k.startswith("formulas:")} == json.loads(json.dumps(_F)), \
    "CONSTANTS_joined.json's formulas entries no longer match formulas' file: copy them again and re-gate"

_memo = {}
def _read(song):
    S = AD.stream(song)
    key = repr(S)
    if key in _memo: return _memo[key]
    rv = RV._read(song)
    counts = [len(ln) for ln, r in rv["lines"]]
    cents = sorted({int(round(c)) for _, _, c in S}); place = {c: i + 1 for i, c in enumerate(cents)}
    nd = _F["length_rounding_decimals"][0]
    lines, i = [], 0
    for n in counts:
        notes = S[i:i + n]; i += n
        last_on, last_d, _ = notes[-1]
        gap = (S[i][0] - (last_on + last_d)) if i < len(S) else 0.0
        lines.append(([(round(d, nd), place[int(round(c))]) for _, d, c in notes], round(max(0.0, gap), nd)))
    fm = RL.read_lines(lines, None, moves=_F["moved_figure_on"][0], part=_F["likeness_in_part_on"][0], family=_F["families_on"][0],
                       bpm=60.0, show=False, lean=True)
    secs = sum(d for ln, r in lines for d, _ in ln) + sum(r for ln, r in lines)
    out = {"COND": {"paid_bits_a_second": float(fm["paid"]) / secs if secs else 0.0, "budget_bits_a_second": 10.0,
                    "crossings": int(fm["X"]), "stops_on_its_rest": bool(fm["on"])},
           "V": float(fm["und2"]), "R1": float(rv["omega"]), "R2": float(fm["paid"]), "R3": float(fm["paid"] - fm["news"]),
           "R4": float(fm["held"]), "R5": int(round(cents[fm["rest"] - 1] / 100.0)) % 12, "R6": list(rv["ends"])}
    if len(_memo) > 2000: _memo.clear()
    _memo[key] = out
    return out

def V(song): return _read(song)["V"]
def CONDITIONS(song): return dict(_read(song)["COND"])
ROUTES = {r: (lambda r: (lambda song: _read(song)[r]))(r) for r in ("R1", "R2", "R3", "R4", "R5", "R6")}
def CLOSE(song, t): return RV.CLOSE(song, t)
def STATE(lines):
    """the union of the three (INTERFACE §2, column Joined; formulas' reading of 12:33): each window's own STATE, from its
    own wrapper, on the same lines. Each part keeps its window's declared rounding."""
    return (("research vectors", RV.STATE(lines)), ("formulas", FW.STATE(lines)), ("test songs", TS.STATE(lines)))

if __name__ == "__main__":
    made_up = {"tempo_bpm": 120, "sections": [{"lines": [
        [[1, 64], [1, 65], [2, 62]], [[1, 62], [1, 64], [2, 60]], [[1, 60], [1, 62], [2, 59]], [[1, 60], [3, 59], [2, None]],
        [[1, 65], [1, 67], [2, 64]], [[1, 62], [1, 64], [2, 60]], [[1, 60], [1, 62], [2, 59]], [[1, 59], [3, 57], [2, None]]]}]}
    print("V (%s; %s): %.4f" % (V_NAME, V_SIGN, V(made_up)))
    print("routes:", {k: f(made_up) for k, f in sorted(ROUTES.items())})
    print("CLOSE 0..7:", [round(CLOSE(made_up, t), 3) for t in range(8)], "| constants:", len(CONSTANTS))
