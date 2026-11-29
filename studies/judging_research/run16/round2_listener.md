# Round 2, the Listener: reply to the Skeptic

**Merge.** Law 1 and the Geometer's rp_ioi_same become one chant score. Let U be the IOIs of the same-pitch steps and V the IOIs of the other steps, each in order. Count su (adjacent U pairs that are equal, rtol 1e-5) and sv (the same for V).

chant = (su+1)/(max(len U−1,0)+2) − (sv+1)/(max(len V−1,0)+2), on the first 60 notes.

The first term is rp_ioi_same. Subtracting the second takes out general evenness (patter). Songs with few repeats score near 0.5 minus the second term, so every song has a value.

rp_ioi_same was seen on hits (0.50 against the engine's 0.33). The second term was not.

- Hits: **+0.12 ± 0.08**. Kill: below +0.04.
- Engine reading: +0.02.
- Within artist, on all songs, controlling for unison_share, notes per beat and beat_sec: **+0.02 log-odds per SD**. Kill: β ≤ 0.

**Law 2:** I keep it. The 2.4 s was fitted to the 2.3 s already seen, so only the slope is a prediction. Kill unless the slope's confidence interval excludes 1 in both tempo halves.

**Law 3:** I keep it as a reading of the notes only, with the word-setting caveat (pickup words favour phrase starts, rhymed line ends favour phrase ends).
