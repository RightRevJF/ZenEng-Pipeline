"""P2, research vectors' second path quantity (PATH.md section 11), for test songs' path yardstick.
Committed before any reading on the yardstick, 17 Dec 2026 ~15:0x ET. Made-up songs only.

P2(song) = ARRIVAL WORTH: the sum over the song's arrivals (the tonic chord of the song's own home on a bar's
downbeat) of d(t-) x p(t-), where d is the listener's doubt about home just before (expectation_path.state) and p the
pull back just before, as the geometric mean of the three parts' pulls (chord function, melody degree, phrase
downbeat due). `arrivals.worth(song)` in this folder; song in expectation_path.song's form (test songs' adapter for V,
rv_path_V_adapter.to_theirs, gives it). Constants as stated in directed.py and expectation_path.py; nothing fitted.

Expected BEFORE any reading on the yardstick, so it can be wrong:
  T1-T3 (order, backwards): met; on made-up songs backwards fell to a half or less.
  T4, T5 (chords re-chosen, all chords home): met. All-home chords leave doubt near nothing, so P2 falls toward 0.
  T6 (rhythm re-dealt): met, through the melody note before each arrival and the doubt's rhythm part.
  T7, T8: exact.
  T9 (not a count of returns): AT RISK. P2 is a sum over arrivals, weighted by doubt and pull; if the yardstick's
      songs vary little in doubt and pull, counts of arrivals will explain much of it. I expect it met, narrowly.
  T10 (damage lowers it): met on most songs (0.70 to 1.00 of scrambles lower on made-up songs), not on every song.
  T11 (clone test): fails on chord motion and home-chord share: pushed, it asks for a foreseen cadence (dominant,
      leading tone, phrase downbeat) at every arrival. Content apart from cadences should keep its spread."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from arrivals import worth


def P(song):
    return float(worth(song)[0])
