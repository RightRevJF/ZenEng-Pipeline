# Why song 71's builds sit far from the kept 6/8 songs on the joint gate: the result

28 November 2026, 16:17 ET. Rule: PREDICTION_count_71_gate.md (1f325d2), with its fault of order said there (part 1 seen while testing the reader). Figures from `RESULT_count_71_gate.json`, by `count_71_gate.py`. No song was run; the reader reproduces the recorded pick distances of songs 71 and 69 exactly (3.716, 3.563).

**1. The split: two readings carry it.**

| Pick | Distance (gate 3.574) | "Bars on a figure already sung": song, kept mean, share of the squared distance | With "bars on a rhythm already sung" |
|---|---|---|---|
| Song 71 | 3.716 | 0.642, 0.145, 0.76 | 0.863 |
| Song 69 | 3.563 | 0.604, 0.145, 0.673 | 0.793 |

Every other reading sits within one standard deviation of the kept songs (onsets on the beat 0.44 against 0.428; first beat 0.252 against 0.235; steps, leaps, repeated notes, turns all near).

**2. It is the whole song read against single tunes.**
- The kept table is 907 Essen tunes holding 11,140 bars: **about 12 bars a tune.** Song 71 has 95 sung bars and song 69 has 96: three verses, choruses and a bridge.
- A kept tune's "figure already sung" has quartiles 0.0, 0.111, 0.235 (90th 0.333). In a song, every bar of verse 2 and verse 3 is already sung, so the whole song reads 0.6.
- **Read one section at a time, the same picks are inside the gate:**

| Pick | Whole song | Verse 1 | Chorus 1 | By section, median | Sections inside the gate | Verse 1 with chorus 1 |
|---|---|---|---|---|---|---|
| Song 71 | 3.716 | 1.731 | 3.434 | 2.817 | 7 of 7 | 1.595 |
| Song 69 | 3.563 | 2.141 | 3.567 | 2.751 | 5 of 7 | 2.097 |

A kept song's usual distance is 2.538 (middle half 2.118 to 3.021): song 71's verses, read alone, are nearer the kept tunes than a usual kept tune is.

**3. The seen 6/8 lyrics under the same package show the same thing, less sharply.** The figure reading carries 0.507 to 0.783 of each pick's squared distance (songs 52, 61, 50, 49, 58), and by section their medians are 2.021 to 2.912. They passed whole because their verses differ more from each other; song 71's verses are common metre sung again line for line, and its chorus is the same lines each time, so the whole-song repeat is highest (the builds' quartiles 4.488 to 4.99 against song 69's 4.092 to 4.626 and the seen lyrics' 2.6 to 4.1). (For those five the whole-song figure here differs a little from the record's, 0.0 to 0.17, since their records carry second notes I take off; for songs 71 and 69 it is exact.)

**The marks: both met.** Two readings carry 0.863 of song 71's pick's squared distance (0.70 or more), and by section its median is 2.817, inside the gate. **The cause is the measure: the 6/8 folk judge reads a strophic song whole against tunes of one stanza.** The more faithfully a lyric's verses repeat, as folk songs do, the further the gate puts it. It is not the notes.

**Proposed, for the songwriting session to rule (a form with its own rule file and fresh lyrics):** the joint gate outside 4/4, where the kept table is single tunes, reads a build one section at a time (the median of its sections' distances, sections of 8 sung bars or more), as the pop 3/4 marks already read K6 within sections. Seen lyrics first (the pools must stay healthy and the picks not get worse on the other marks), then fresh unseen 6/8 folk lyrics.

**Expectation:** by section inside the gate for both: right (medians 2.817, 2.751). Kept tunes much shorter: right (12 bars against 95).
