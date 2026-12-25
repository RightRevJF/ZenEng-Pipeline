"""The joined instrument's wrapper to judging research's interface for the 27th (INTERFACE.md, column "Joined",
with its addenda of 25 Dec 10:40 and 10:55 ET). Written by research vectors on 25 Dec 2026; to be read by formulas.

THE JOIN: told only sound (adapters.stream: onsets, lengths, cents; no line ends). Research vectors' listener finds
the beat, the frame and the line ends (wrapper_research_vectors._hear). Those found lines, with each note's seconds and
a pitch place (the rank of its cents among the pitches the whole tune uses, as formulas' own wrapper ranks them), are
handed to formulas' ledger (read_lines.read_lines, lean, with formulas' own switches from its CONSTANTS file). Both read
the same found lines. It was RUN ON NO INSTRUMENT. No chance is used.

WHAT IT DECLARES
  V            PROVISIONAL, until the maintainer names the joined V (INTERFACE §2, "named by the maintainer"):
               formulas' V, "understood late" (bits; higher is better), read on research vectors' FOUND lines.
               If the maintainer names another V, this line and V() change, and the wrapper is gated again.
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
  CONSTANTS    the union of both windows' files, each entry under its window's prefix; the shared ones (20 cents;
               the slots) at one value.
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
for p in (HERE, os.path.join(HERE, "..", "reports", "formulas", "ideas")):
    if p not in sys.path: sys.path.insert(0, p)
import wrapper_research_vectors as RV
AD = RV.AD
import read_lines as RL

NAME = "joined"
V_NAME = "PROVISIONAL: formulas' understood late (bits), on research vectors' found lines"
V_SIGN = "higher is better (formulas' declaration)"
LINE_ENDS = "found"
CLAIMS_SUM = False
CLAIMS_ONE_WAY = False
MEMORY_LINES = 4
CONSTANTS = json.load(open(os.path.join(HERE, "CONSTANTS_joined.json")))
_F = {k[len("formulas:"):]: v for k, v in CONSTANTS.items() if k.startswith("formulas:")}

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
    out = {"V": float(fm["und2"]), "R1": float(rv["omega"]), "R2": float(fm["paid"]), "R3": float(fm["paid"] - fm["news"]),
           "R4": float(fm["held"]), "R5": int(round(cents[fm["rest"] - 1] / 100.0)) % 12, "R6": list(rv["ends"])}
    if len(_memo) > 2000: _memo.clear()
    _memo[key] = out
    return out

def V(song): return _read(song)["V"]
ROUTES = {r: (lambda r: (lambda song: _read(song)[r]))(r) for r in ("R1", "R2", "R3", "R4", "R5", "R6")}
def CLOSE(song, t): return RV.CLOSE(song, t)
def STATE(lines): return (("research vectors", RV.STATE(lines)),)

if __name__ == "__main__":
    made_up = {"tempo_bpm": 120, "sections": [{"lines": [
        [[1, 64], [1, 65], [2, 62]], [[1, 62], [1, 64], [2, 60]], [[1, 60], [1, 62], [2, 59]], [[1, 60], [3, 59], [2, None]],
        [[1, 65], [1, 67], [2, 64]], [[1, 62], [1, 64], [2, 60]], [[1, 60], [1, 62], [2, 59]], [[1, 59], [3, 57], [2, None]]]}]}
    print("V (%s; %s): %.4f" % (V_NAME, V_SIGN, V(made_up)))
    print("routes:", {k: f(made_up) for k, f in sorted(ROUTES.items())})
    print("CLOSE 0..7:", [round(CLOSE(made_up, t), 3) for t in range(8)], "| constants:", len(CONSTANTS))
