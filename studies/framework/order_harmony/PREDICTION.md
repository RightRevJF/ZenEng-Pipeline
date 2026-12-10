# Measures that read order and chords: the rule, written before any damaged copy is read (songwriting session, 9 Dec 2026, 18:39 ET)

**Why.** J4 (judging research, `0a04a57e` on `judging-research`) found that all 45 measures we hold fail the floor. Most of that failure is blindness: a song read without its order, and no measure reading the chords (108 of 108 chord-damage pairs read as identical). The writer's word tonight (18:34): "You're regressing. Figure it out." These nine measures come from rules the paper already has (fix 970: 27.23, 27.29/173, 27.38/224, 375, 431, 432, 833, 749.5 to 749.7, 110/117/133, 181, Window 108). Each one reads the notes in their order, against the chords or the words. The code is `oh_measures.py`, and each measure's docstring says why it exists.

**What has been read before this commit.** The seven originals only, to test the code (table below). No damaged copy has been opened. **What I knew:** T1's list of kinds (`degrade.py`'s docstring). The measures were chosen knowing what kinds of damage the test makes. So a pass shows only that a measure sees the damage it was aimed at. That is the floor, a necessary test and not a sufficient one. The tests made away from where the measures were found are two: judging research's run on the 20 Hooktheory songs' copies (outside the repo, and not run by this session), and test 3 on the six rated songs.

## Scope (the kinds each measure is judged on, declared now)

| Measure | Kinds |
|---|---|
| DOWNBEAT_FIT | k1, k5, k6, k9a, k9b, k10, k12, k13 |
| HELD_FIT | k1, k5, k6, k9a, k9b, k10, k12, k13 |
| CADENCE | k1, k6, k9a, k9b |
| LINE_END_HOLD | k5, k10 |
| STRESS_BEAT | k5, k10 |
| TOP_ON_STRESS | k4, k6, k12 |
| RETURN_KEPT | k6, k7, k13 |
| REFRAIN_CLIMB | k2, k3, k11 |
| PART_CELLS | k8a, k8b |
| OH_COMPOSITE | all fifteen |

## The rule (J4's, unchanged)

A pair is read right when the song scores strictly above its copy; **ties count against**. The measure is judged on every in-scope pair of our seven songs that T1 made, clean or partly. **Pass:** a share of 0.75 or more, and a one-sided binomial against 0.5 at p < 0.005 (K = 10, alpha 0.05/10). **Out:** a share below 0.60. Between those, unsettled. Each result is reported by kind too.

## Predictions

- DOWNBEAT_FIT and HELD_FIT pass. They are the strongest on k6 and k9b, and k9a is weaker where the tonic chord already holds the note.
- CADENCE passes on k9a and k9b, is weaker on k1, and passes overall.
- LINE_END_HOLD and STRESS_BEAT pass, with k5 at 0.9 or more.
- TOP_ON_STRESS is unsettled, about 0.6.
- RETURN_KEPT passes. It needs words, so it rests on our songs alone.
- REFRAIN_CLIMB fails. Most originals already read 1.0, so many copies will tie.
- PART_CELLS passes, at 0.9 or more.
- **OH_COMPOSITE passes the floor at 0.75 or more.**

## Test 3 is already failed, on the originals alone

The composite does not order the six rated songs: song 55, a nine, reads 0.70, while V3 (5.5) reads 0.66 and song 52, a nine, reads 0.60. So **no measure here is a judge of quality.** At most they are a floor that the old measures could not meet. Nothing in this file may be used to rank songs (Window 90).

## The originals (read to test the code)

| song | mark | DOWNBEAT | HELD | CADENCE | LINE_END | STRESS | TOP_STRESS | RETURN | CLIMB | PARTS | COMPOSITE |
|---|---|---|---|---|---|---|---|---|---|---|---|
| song52 | 9+ | 0.87 | 0.95 | 0.25 | 0.42 | 0.62 | 0.58 | 0.25 | 1.00 | 0.46 | 0.60 |
| song54 | 9+ | 0.84 | 0.83 | 0.33 | 0.48 | 0.59 | 0.43 | 0.88 | 1.00 | 0.43 | 0.65 |
| song55 | 9+ | 0.67 | 0.73 | 0.86 | 0.61 | 0.66 | 0.39 | 1.00 | 1.00 | 0.40 | 0.70 |
| song70 | 6.6 | 0.90 | 0.72 | 0.37 | 0.54 | 0.69 | 0.54 | 0.53 | 1.00 | 0.18 | 0.61 |
| song76 | 6.4 | 1.00 | 0.82 | 0.00 | 0.02 | 0.77 | 0.27 | – | – | 0.01 | 0.41 |
| gardener_V3 | 5.5 | 0.79 | 0.91 | 0.54 | 0.21 | 0.70 | 0.73 | 0.67 | 1.00 | 0.41 | 0.66 |
| gardener_original | by construction | 0.88 | 0.86 | 0.54 | 0.39 | 0.84 | 0.97 | 0.67 | 1.00 | 0.40 | 0.73 |
