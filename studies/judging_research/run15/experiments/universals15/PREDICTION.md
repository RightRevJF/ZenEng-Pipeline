# universals15: numbers from many cultures, tested on hit melodies (notes only; no outcome)

Written before the values are computed. Sources: run15/card_1.md (McBride et al. 2025, folk songs of many societies), reports/world_music on origin/world-music (cross-cultural counts), the Listener's laws (round2_listener.md), the Geometer's arch claim. "On the value" = the hit median within ±10% of the universal value; "inside the band" = at least the stated share of hits inside (the Skeptic's definitions, fixed now).

Melodies. Hooktheory: each within-artist song's clips in order (notes15.json). Lakh: the first MIDI file's skyline melody (first 400 notes). Window for L2 to L6: the first 60 notes (songs with fewer than 60 notes give no value for L2 and L6; L3 to L5 use up to 60 notes, at least 24). The engine (4/4 survivors of songs 50 to 66 on main 6285b5bd, 150 each) is read beside each law: which universal numbers it misses.

| Law | Quantity | Prediction | Kill |
|---|---|---|---|
| L1 breath | a phrase = notes until a silence of 0.3 s or more, or a note at least 1.5 × the song's mean duration (that note ends the phrase); phrases of 2+ notes; seconds = end of its last note minus its first onset, beat_sec from the alignment (Hooktheory; songs with beat_sec 0.3 to 1.2 s). Song value = median phrase. | hit median 4.3 to 5.3 s; songs split at the median beat_sec differ by at most 1.0 s | outside 4.3 to 5.3 s, or the tempo halves differ by more than 1.0 s |
| L2 total information | T = H(pitch class, duration) × L_NR on the first 60 notes (L_NR: features15.strip_len on the joint token) | hit median 90 to 110 bits | outside |
| L3 few durations | 4 or fewer distinct durations (12ths of a beat) cover at least 90% of the window's notes | at least 80% of hits | under 80% |
| L4 chroma entropy | entropy of pitch classes by note count | at least 85% of hits inside 1.7 to 2.8 bits a note (card: folk 95% range) | under 85% inside |
| L5 small intervals | share of intervals of 0 to 3 semitones (unison, seconds, minor third) | hit median 0.657 to 0.803 (0.73 ± 10%) | outside |
| L6 information rate | H(pitch class, duration) × notes per second over the 60-note window (span from first onset to last offset) | hit median 5.4 to 6.6 bits a second (6 ± 10%) | outside |
| G1 arch | walk_area (geo15: signed Lévy area of note rank against z-scored pitch, first 8-bar window) | median below 0 and at least 55% of windows negative | otherwise |

Each law is judged on Hooktheory (the transcribed sung line); Lakh (skyline of the arrangement, not always the sung line) is a replication read beside it, and its verdict is given separately but does not change the Hooktheory verdict. The engine values are readings.
Not counted in K (no outcome).
