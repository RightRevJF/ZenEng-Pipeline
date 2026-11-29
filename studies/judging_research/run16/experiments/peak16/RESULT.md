# peak16: result (P1 and P2 pass by a hair, P3 killed; notes only, no outcome read)

**The question.** Is a real melody a "peak" of its own self-consistency? A peak means that almost any small edit makes the song fit itself worse. No other artists are used. The song is scored only against itself.

**How a song is scored (I1).** Take the first 60 notes and write down each step's interval. For every note, ask how much better its two neighbours, counted from the rest of the same song, predict it than its plain frequency in the song does. Average over the notes.
- A melody of one repeated note scores about 0, because there is nothing to predict.
- A random melody also scores about 0, because the neighbours tell you nothing.
- Then move each note up or down by 1 or 2 semitones, one at a time. The song's **percentile** is the share of those edits that score worse than the song itself. 0.80 means it beats 80% of its edits.

**Data.**
- 8,944 Hooktheory songs (whole songs with at least 24 notes).
- 1,200 fresh engine builds: 8 songs, 150 builds each.
- Lakh as a replication: a seeded random 3,000 of the 5,888, used for time; 2,997 were usable.
- One run, 16 minutes on one core.

## Predicted / came out / verdict

| | Predicted (written first) | Came out | Verdict |
|---|---|---|---|
| **P1** I1, real median minus engine median | 8 ± 3 points (killed outside 5 to 11) | **6.0** (real 0.827, engine 0.767) | **pass** (near the low edge) |
| **P2** I1 after removing plain repetition, real minus engine | at least +3 points | **+3.2** | **pass** (by 0.2) |
| **P3** form peak (8-note blocks swapped), real minus engine | at least 8 points | **+2.2** (real 0.467, engine 0.444) | **killed** |

**P2's recipe.**
- joint_rep4 is the share of the joint (interval, rhythm-symbol) 4-grams among the same 60 notes whose exact 4-gram already began at an earlier position (overlaps allowed).
- Rhythm symbol: round(2·log2(gap to the next onset ÷ the song's median gap)), clipped to ±6. Note 1's interval is written as 0.
- The I1 percentile was regressed (ordinary least squares) on joint_rep4 and note count, pooled over Hooktheory and engine songs. Then the median residuals were compared.
- I1 and joint_rep4 correlate ρ = +0.68 (rank).
- Fitted slope: +0.43 percentile per unit of joint_rep4. Read plainly: about half of I1's gap is plain repetition, and about 3 points is left over.

**Readings (not counted).**
- **I2, the rhythm peak.** Same score on the joint symbol, with the edits swapping two adjacent note lengths. Predicted 4 ± 2 points; came out **0.0** (both medians 0.800; means 0.779 real against 0.784 engine). The engine's rhythms sit as well as a hit's.
- **Shuffled-pitch control (I1).**
  - Shuffling a song's own pitches drops Hooktheory from 0.827 to 0.544 (−28 points), and Lakh from 0.785 to 0.524 (−26).
  - The engine drops only from 0.767 to 0.633 (−13).
  - So a real song's pitch order matters about twice as much as an engine build's.
- **Lakh beside** (Lakh minus engine): I1 +1.9, I2 −10.4, I3 −2.2. Lakh does not replicate the Hooktheory gaps.
- **Means** (real minus engine): I1 +5.4, residual +2.9 (that is, below 3), I3 +4.2, I2 −0.5.
- **The engine's eight songs differ more than real and engine do.** Their I1 medians run from 0.675 to 0.873; song 50 sits above the real median.
  - Resampling the 8 engine songs (and the real songs), 400 times, gives these 95% ranges for the median gaps: I1 +1.8 to +10.2, residual +1.1 to +5.6, I3 −3.3 to +7.7, I2 −3.9 to +4.1.
  - These are in result.json under readings_after_run, from readings.py, run after the single main run.

## What it means, plainly

Real melodies are self-consistent peaks: they beat about 83% of their one-note edits on a score built only from the song itself, against 54% once their pitches are shuffled. The engine's builds are peaks too, a little lower (77%).

About half of that gap is plain repetition of 4-note figures. What is left over, every note placed where the rest of the song implies, is about 3 points. That is just at the predicted floor, and the bootstrap range keeps it above zero.

There is no rhythm peak gap: the engine's rhythms are as self-consistent as a hit's. The form peak died once phrases were cut every 8 notes instead of at rests. The prototype's large gap (rest-cut phrases) came from where the engine breathes, not from how a song orders its material. Real songs are not peaks of block order at all (0.467 is below the 0.5 of a coin flip).

## What it cannot say

- **No covers were read.** This says nothing about which songs others take up.
- **The pass/fail medians are coarse.** Percentiles over about 240 edits come in steps of a few tenths of a point, so P1 (6.0 against a floor of 5) and P2 (3.2 against 3) pass by margins about the size of one step.
- **The engine is 8 songs.** The between-song spread is wider than the gap.
- **Two choices the frozen text left open, made in the code and stated here:**
  - Each 8-note block was given a start marker and its 7 inner intervals, so a swap moves content without inventing junction intervals (the round 1 recipe).
  - A last partial block was dropped.
- **The code checked against the rule:** no departure found, so no fix was made.
- **Melody limits:** first 60 notes (first 80 for I3); a two-note neighbourhood; intervals only for I1.

Files:
- peak.py and readings.py, next to this file
- result.json, next to this file
- per-song values: /home/claude/dl/run16/peak16_songs.json
- the run log: /home/claude/dl/run16/peak16.log
