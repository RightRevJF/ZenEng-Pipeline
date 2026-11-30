# universals18: numbers on the notes (no outcome; written before run.py is run)

**T1, where hits sit against the oral-transmission attractors (the paper's card, T1).** Intervals within phrases (split at rests of 1 beat or more), whole clips.
- Hooktheory hits: mean |interval| (repeated notes counted as 0) **at most 3.25** semitones; share over 7 semitones **under 11.9%**; the commonest non-zero interval **2**; descending 2s more common than ascending 2s (ratio above 1). **Kill:** mean above 5.71 or the over-7 share at 11.9% or more.
- Lakh skylines (1,000 songs, seeded) and the engine: readings (skylines leap).
- Partly seen, said plainly: the Skeptic computed Hooktheory's non-zero mean (2.9) and over-7 share (0.02) on window features, and the chair saw the pooled window medians of nz_abs_int (3.6) and leap7 (0.068) when checking geo18's coverage. The recipe here (whole clips, phrases, zeros counted) differs.

**Law 3, leaps land on long notes (the Listener; law3.py, frozen in round 2, never run on real data).** Leap |i| ≥ 5, step |i| 1-2, inside phrases (gaps before and after the landing note under half a beat); tau = time to the next onset.
- Hooktheory songs (clips of one song together): **median D = 0.4 ± 0.2** (D = mean ln tau after leaps minus after steps, in beats); **kill outside [0.2, 0.6]**. Landing ratio **1.5 [1.25, 2.0]**. R ≤ 0.5 (a reading; kill-as-reading if above 0.75 with beat_sec both halved and doubled).
- Engine builds (first 150 a song): D at most 0.15 (the Listener's round 1).

**Peak scores, notes side (the Inventor's; peak18.py on the first 60 notes of a clip or section).** 1,500 real clips (seed 18) against 1,500 engine sections from builds 150-399 of each seeded shuffle (the Inventor piloted on builds 0-59).
- ROOM (R1): hits minus engine **−9 ± 4 points**.
- BIG: **+14 ± 5 points**, every engine song below the real median.
- LOCK: **+15 ± 6 points**.
