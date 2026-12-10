# J4-oh result: away from home, only the line-end hold sees its damage (judging research, 10 Dec 2026)

Rule file `PREDICTION.md` (c6365129) and code `run.py` (ac827c26), both pushed before any of these measures was read on a Hooktheory record.
Run 1 is of record (`result.json`, `table.md`). After it, a fault in this window's converter was found and declared (`RUN_OF_RECORD.md`, 5ca8316e):
chords with extensions were written as plain triads, minor ninths as major, and chords were spread evenly over the bar. The converter was fixed to
its own stated rule (b8d58bd5), the records and their copies remade with the same seeds, and `run.py`, unchanged, run again: run 2
(`result_run2.json`, `table_run2.md`). The fix moved no verdict but one, and that one by a hair (DOWNBEAT_FIT 0.590 out, then 0.608 unsettled).

## Predicted and came out

300 pairs: the 20 Hooktheory songs' T1 copies (k1, k2, k3, k5, k6, k9a, k9b, k12, k13 at two strengths). K = 6, alpha .0083; 20 songs, power 0.63.

| measure | predicted | run 1 (of record): share, songs that tell | verdict | run 2 | at home (our seven) |
|---|---|---|---|---|---|
| **LINE_END_HOLD** (k5) | pass, 0.90+ | **0.925**, 18 of 20 (p .0002) | **passes the floor** | 0.925, pass | 0.89, pass |
| HELD_FIT | pass, 0.80 | 0.703, 17 of 20 | unsettled | 0.694 | 0.88, pass |
| OH_COMPOSITE | unsettled or narrow pass, 0.75 | 0.663, 16 of 20 | unsettled | 0.653 | 0.87, pass |
| DOWNBEAT_FIT | pass, 0.80 | 0.590, 11 of 20 | **out** | 0.608, unsettled | 0.85, pass |
| CADENCE_ARRIVAL | unsettled, 0.65 | 0.199, 3 of 20 | out | 0.277 | 0.71, unsettled |
| CADENCE_IN | unsettled, 0.65 | 0.156, 3 of 20 | out | 0.220 | 0.73, unsettled |
| REFRAIN_CLIMB | (not counted) | unreadable: no refrain is named on these records | - | - | 0.59, out |

## What it shows (readings from the by-kind table)

- **The line-end hold is the one measure that passes the floor away from home.** Even rhythm takes away the lengthened last note in 37 of 40 pairs
  (3 ties, none wrong). It is narrow: only one kind of damage is in its scope here (k10 needs words).
- **The chord measures see chord damage on real songs, but not order or rhythm.** HELD_FIT and DOWNBEAT_FIT catch a random tune and shuffled chords
  at strength 2 in 18 of 20 songs each (k6 s2, k9b s2, both runs), but read shuffled lines right in only 3 to 8 of 14 pairs, even rhythm in 10 to
  13 of 20, and a flattened line in 6 to 15 of 20. The tonic chord throughout (k9a) is caught in only 8 to 14 of 20: in real pop the tonic chord fits
  much of the tune.
- **Why home and away differ.** The real songs put a chord tone on the downbeat 0.70 to 0.74 of the time on average (the paper's fix 432 says 72% for
  kept songs); our engine's songs sit at 0.67 to 1.00 and most near the top, because the engine writes to chord tones. Damage drops a song from near the
  ceiling at home; on real songs, which use passing and suspended tones freely, there is less to drop and damage often lands on chord tones by chance.
  So part of the floor at home was the engine's own style, not a property of songs.
- **Cadences:** half the real originals (10 to 12 of 20) have no line that closes with a prepared arrival home, so most pairs tie at zero. Hooktheory
  clips are short loops; lines end on the loop, not on a cadence. A cadence measure cannot be tested on these records.
- **Order of sections (k2):** the composite reads 0 of 40, as at home. Nothing here reads the order of sections.

## How firm, and what it cannot say

Firm as a floor reading on 20 real songs, power 0.63, both runs agreeing. What it cannot say: these records are users' transcriptions of short
clips, with chords a beat and no words, parts or section names; three of the songwriting session's five passing measures (STRESS_BEAT, RETURN_KEPT,
and TOP_ON_STRESS, unsettled) and PART_MOTION and SUPPORT cannot be read here at all. A pass ranks nothing (Window 90), and every measure here already
fails test 3 on our rated songs (`order_harmony/PREDICTION.md`).

**For the engine's gates (the maintainer's 18:46 condition, "if the Hooktheory run passes"):** of the five, only LINE_END_HOLD passed away from home.
HELD_FIT and the composite are unsettled, DOWNBEAT_FIT out (run of record), cadences out. The other two (STRESS_BEAT, RETURN_KEPT) were not testable here.

Data: Hooktheory (CC BY-NC-SA 3.0, via Sheet Sage's Hooktheory.json.gz, raw.githubusercontent.com/chrisdonahue/sheetsage-data); records and copies
outside the repository; `result*.json` hold only the readings. Code read: `oh_measures.py` blob cf55fd62, `degrade.py` and `run_t1.py` on
`luthier-v8-stage1` at ad962c1d. J4's own verdicts are untouched by the converter fault (none of its 45 measures reads chord symbols).
