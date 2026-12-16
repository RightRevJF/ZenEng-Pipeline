"""NAMED, held identity as a FLOOR (IDENTITY.md section 11, first way out), for test songs' floor reading.
Research vectors, 16 Dec 2026, ~18:1x ET. Written and committed BEFORE any reading; no generator song has been read with it.

Value:  NAMED(song, extra) = the chance that a listener, a week later, holds and sings back intact at least one unit
        (a whole line, or a 4-move figure, each with its rhythm, key free) that no other song in the world has.
        Held: F3 (Pavlik and Anderson's first set) from the unit's onsets in seconds, every carrier counted.
        Intact: A1, each move right with chance 1 - (0.03 + 0.02 x |semitones|).
        World: 300 generator songs at seeds 20,000,000 on (as D1), plus any songs passed in `extra` (for a near copy,
        the song it copies).
Floor:  PASS when NAMED >= 0.5 ("more likely named than not"). The 0.5 is chosen, not derived, and is not to be moved
        after a reading.
Give-back: G as in d1b (the stand-in floor and HELD at every scale at the world's median). MOVES: the test's defaults.

Expected BEFORE any reading:
  (a') near copies kept out: mostly yes; a near copy is named only by units that hold a changed note. AT RISK where a
       move lands in a much-returned line, which is then held well and unique.
  (a'') form above the floor: free. The floor reads no form; a walk above it is not pulled anywhere.
  (b) damage: FAILS by design. Pitches shuffled make many new unique units, so NAMED rises. Held identity cannot tell a
      song from noise; that is the give-back floors' work (B2), and the formulas window's join can (noise shares nothing).
  fresh generator songs' pass share: not known; not looked at."""
import os, math, importlib.util
here = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("d1b", os.path.join(here, "d1b_module.py"))
d1b = importlib.util.module_from_spec(_s); _s.loader.exec_module(d1b)
d1 = d1b.d1; ct = d1.ct; MOVES = ct.DEFAULT_MOVES; G = d1b.G
FLOOR = 0.5

def NAMED(song, extra=()):
    ty, D = d1._types(song)
    others = set()
    for e in extra: others |= set(d1._types(e)[0])
    miss = 1.0
    for k, (ts, mv) in ty.items():
        if d1.COUNT.get(k, 0) or k in others: continue
        v = 1.0
        for x in mv: v *= max(0.0, 1 - (0.03 + 0.02 * abs(x)))
        miss *= 1 - d1._held(tuple(ts), D) * v
    return 1 - miss

def I(song): return NAMED(song)          # the value, printed; a floor is not climbed
def PASS(song, extra=()): return NAMED(song, extra) >= FLOOR
