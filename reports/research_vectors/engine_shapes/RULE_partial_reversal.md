# RULE: which part of a song carries Q's arrow? Partial reversals under the module of record (18 Dec, 16:10 ET, before the run)
**Why.** Six engine songs read higher backwards, and nothing tried today explains them. Before asking what reversal destroys that Q cannot see, find what reversal destroys that Q *does* see.

**Songs:**
- the solver's own three-stream songs (`equations.write` under NO_BAR, A B A B and A A B A, seeds 1 to 10), which read lower backwards on 20 of 20;
- 40 made-up songs (`PT.songs(40)`).

**Partial reversals, inside every line, keeping the line order:**
- **tune:** the pitches reversed, with lengths and chords kept;
- **chords:** the line's chord list reversed, with the tune kept;
- **lengths:** the lengths reversed, with pitches and chords kept;
- **all:** path_test.backwards.

**Read:** the share of songs that read lower, under the module of record (`equations_join_nobar`, unchanged).

**Expected, on the solver's songs:**
- the chords carry most of the arrow (the harmony stream is the largest: fifths 0 to 5);
- the tune carries some;
- the lengths carry little, now that the bar stream is out.

On made-up songs, all near a coin.
