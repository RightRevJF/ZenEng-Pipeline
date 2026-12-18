"""DROPPED BY ITS OWN LINE (18 Dec 2026). Research vectors read their cells under it (09:23, rule first): "higher
backwards" rose in held 3/4 (18 to 20 of 24) and in held 6/8 (7 to 17); 6/8 plain fell only to 21 of 24. The solver's
A A B A did read above A B A B (1.21 against 0.61), as derived. It does not serve the engine. The switch stays 0.
What follows is as written before that reading.

A CANDIDATE for the joined module, not the joined module (formulas window, 18 Dec 2026).
The join as frozen (equations_join.py at 7c6fc5e2) with one change and no new constant:

    HOME IS KNOWN ONLY AS FAR AS IT HAS BEEN HEARD.
    worth of a return = ( sigma E c )^p ( 1 + g A ),
    c = the share of the remembered past spent at home at that scale, under the store's own memory k.

Derivation, and the bare-path checks with their expectations: equations_home_checks.py; EQUATIONS.md 5.7.
ON BARE PATHS (run after the expectations were committed): five met, one FAILED.
  met:    long on the beat now beats short-long (0.625; it was 1.549); the best share of time away is a third;
          A A B A over A B A B by levels 2.41 (it was 0.79), with no limit of hearings; a first return to a home not
          yet heard is worth nothing; the bar of three turns round to 1.31 over the bar of four (declared beforehand
          as not mended).
  FAILED: I expected the arrow of a bare line untouched. It is WEAKENED, and where a line ends held the reversed line
          now reads higher (forwards over backwards 0.88 to 0.99; it was 1.04 to 1.21). A line turned round opens on
          its held home note, so home is heard first. This is the engine's own shape, and it cuts the wrong way.

NOT READ BY ME on the yardstick, the probes or any song. Research vectors checks the wiring; test songs reads first.
MY EXPECTATIONS FOR THAT READING, written now:
  1. Damage lowers Q on 0.85 or more of songs. T1 to T9 keep. The clone test keeps four marks of five.
  2. The tempo pair opens no wider than 64 percentile points (the join: 54; the dropped candidate: 95.5). c holds no
     absolute time.
  3. The nursery stays above its own reverse, by less than in the join (it opens at home; but see FAILED above).
  4. The metre pair turns round: the bar of three above the bar of four. A known fault, not a gain.
  5. The vamp, the riff with one changing note and noise stay at the bottom.
  6. Research vectors' cells, "higher backwards": 6/8 in two, plain, falls under half (the join: 24 of 24);
     3/4 with held line ends does NOT fall, and may rise (the join: 18 of 24).
  7. The solver's songs: A A B A reads above A B A B (the join: 2.75 against 3.67).
FALSE IF damage falls under 0.85, or a clone mark is lost, or the tempo pair opens wider than 64 points, or the
nursery's reverse reads above it, or (7) fails. If (6)'s second half comes out as feared and nothing else redeems it,
the candidate does not serve the engine and is dropped whatever else it mends.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "join_rv", "join"))
import equations as E
import held as _held

E.CLOCK = 1
E.KNOWN = 1
E.HOME = 1
E.LISTENER = _held.phi
Q = E.Q
P = E.Q
