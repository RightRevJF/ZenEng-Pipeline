"""ADOPTED 18 Dec 2026, 12:45 ET, AS THE JOINED MODULE OF RECORD. Read first by research vectors (cells, 10:55) and
test songs (11:25): false by none of its lines (damage 0.87; 6/8 plain 24 to 9 of 24 higher backwards; held 3/4 18
to 3; the nursery above its reverse; the metre pair 10 points apart). Of my expectations below: damage by lengths did
NOT fall (0.83); the metre pair closed in percentile only (the Q ratio 0.897 to 0.910), so the bar stream was not
what set the bar of three under the bar of four; A1 fell to 0.60, the join's own line. The maintainer: the engine's
thirteen higher backwards on 7 (in six) and 8 (in two). The code is unchanged from what was read.
What follows is as written before any reading.

A CANDIDATE change to the OBJECT (EQUATIONS part 1), not the joined module (formulas window, 18 Dec 2026).
The joined module of record (equations_join_head.py: the join with research vectors' head-read listener) with ONE
change: the bar stream is left out of the path. Three streams remain: harmony, between, tune. The bar stays what it
already was besides, a UNIT: the bar scale, at which the other streams make and pay their journeys.

WHY, from what today's readings showed:
  1. Q's store is DWELL: distance from home summed over the time it is held. Harmony and the tune's note are places
     a song dwells in. A note's place in the bar is not: it is an event at the onset (research vectors, 07:18: while
     a note is held the pulse goes on and the listener's sense of the bar is not moved further).
  2. Every way of giving that event a dwell has failed its check. As now (the note's whole length): short-long reads
     1.55 times long-short and 6/8 reads higher backwards on 24 of 24 (research vectors' cells). On the beat grid
     (research vectors, 07:49): the asymmetry grows. One pulse of its own grid (mine, BAR_EVENTS, this morning):
     false at my own bare check, 1.10 and 1.24 where I derived under 0.95, because what counts is time above the
     bar's mean and I had counted time above zero.
  3. The bar stream is also where the bar of three reads 0.85 of the bar of four on the same notes (5.5), and its
     rungs 0, 1, 2 are an assumption no one derived.
 So the candidate is a removal, with nothing put in its place: one assumed stream fewer.

NOT READ BY ME on any song, cell, yardstick or probe. There is no bare path that tests a removal; this can only be
read on songs, and that is research vectors' (cells, rule first) and test songs' (first reading) to do.
MY EXPECTATIONS, written before any reading:
  1. Research vectors' cells, "higher backwards": 6/8 in two, plain, falls from 24 of 24 to between 8 and 16 (a coin:
     nothing left in the object takes a side between long-short and short-long). Held 3/4 and held 6/8 are not made
     worse than the join's 18 and 7 by more than 3.
  2. Test songs' metre pair (the same notes in a bar of three and of four: 61st against 85.5th) closes to within 10
     percentile points.
  3. Damage by lengths FALLS from the join's 0.83 (rhythm is now seen only through how long the other streams dwell);
     damage overall stays at 0.85 or more. T1 to T9 keep. The clone test keeps four marks of five.
  4. The nursery stays above its own reverse.
  5. For the maintainer, if he chooses to read it: the engine's thirteen songs read higher backwards on fewer than 9.
FALSE IF damage overall falls under 0.85; or 6/8 plain stays above 20 of 24; or the metre pair stays more than 15
points apart; or the nursery's reverse reads above it.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "join_rv", "join"))
import equations as E
import held_head as _head

E.CLOCK = 1
E.KNOWN = 1
E.NO_BAR = 1
E.LISTENER = _head.phi
Q = E.Q
P = E.Q
