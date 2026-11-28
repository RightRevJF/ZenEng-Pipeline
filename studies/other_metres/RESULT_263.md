# 749.263, looping chords outside 4/4: counts (a) and (b), the result

28 November 2026, 15:47 ET. Rule: PREDICTION_263.md (34dfd9d), before the code. Figures from `RESULT_263.json`, by `count_263.py`.

**Real songs (Hooktheory clips, by song):**

| Metre | Songs | Chord changes a bar: 25th, median, 75th | Changes a second (median) | Chord repetition, first 8 bars: 25th, median, 75th (90th) |
|---|---|---|---|---|
| 4/4 | 11,955 | 0.763, 1.0, 1.5 | 0.516 | 0.0, 0.25, 0.375 (0.571) |
| 3/4 | 362 | 0.576, 0.861, 0.976 | 0.55 | 0.0, 0.0, 0.202 (0.333) |
| 6/8 | 15 | 0.544, 0.833, 1.303 | 0.614 | 0.0, 0.028, 0.183 (0.333) |

**Mark a: the factor is 0.861, inside 0.8 to 1.25, and sound** (both medians over 0.5; 362 songs in 3/4). A 3/4 bar carries about a 4/4 bar's share of chord changes; per second the two are level (factor 1.066). **Nothing leaks from 4/4 in the writer's rate per bar.** 6/8 (15 songs) decides nothing.

**The engine's seen pop 3/4 picks (twelve records, loop setting off):**

| | Sections | Changes a bar: 25th, median, 75th | Repetition, first 8 bars | Whole section |
|---|---|---|---|---|
| Verses | 30 | 0.315, 0.542, 0.75 | 0.0, 0.0, 0.25 (16 of 30 have too few chords in 8 bars to read) | 0.213, 0.429, 0.55 |
| Choruses | 30 | 0.87, 1.227, 1.404 | 0.0, 0.143, 0.287 | 0.355, 0.5, 0.626 |

**Mark b: not met as "loops more".** The engine's verses' median at 8 bars is 0.0 against the 3/4 clips' 75th of 0.202. By the rule, song 68's loop was one draw and (c) is not proposed.

**What I must say about my own mark:** the 8-bar reading is blunt on the engine's verses. Sixteen of thirty hold fewer than four different-neighbour chords in 8 bars and cannot be read, and a plain two-chord swing (C, F, C, F) reads 0.0. It does not show the engine free of loops; it shows this measure cannot see them at 8 bars.

**Seen beside the marks, and it may be the real finding:**
- **The engine's 3/4 verses change chord 0.542 times a bar; real 3/4 songs 0.861, with a 25th of 0.576.** So the engine's verses move their chords more slowly than three real 3/4 songs in four.
- **Its choruses change 1.227 times a bar, over the clips' 75th (0.976).** Verse and chorus sit on opposite sides of real 3/4 songs.
- 3/4 clips repeat their chords less than 4/4 clips at 8 bars (median 0.0 against 0.25).
These are descriptions on two seen lyrics; a count by section kind in the clips (Hooktheory tags sections) would say whether real verses are also slower than choruses.

**Expectation:** (a) "about 0.8, near the edge": 0.861, inside. Right in kind. (b) "the engine's verses loop more than the clips' 75th": wrong as marked.
