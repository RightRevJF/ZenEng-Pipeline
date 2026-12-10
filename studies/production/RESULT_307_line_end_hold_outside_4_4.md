# 307: a held line end outside 4/4 (maintainer, 10 Dec 2026, 13:37 ET). A TRIAL FORM, OFF.

**The fault.** Fix 899's kept line ends are read in 4/4 only (`song_from_lyric.py`: "no kept table of them outside 4/4"). In 3/4 and 6/8 only 844 governs: a last note an eighth at least, then a quarter's rest. Song 76 (6/8) met it in every line and held none: 35 line ends an eighth long, 12 cut to a sixteenth, every next line at the least gap allowed. LINE_END_HOLD 0.021 (the nines 0.42 to 0.61; the check passed away from home on Hooktheory 0.93 and CoCoPops 0.89).

**The switch.** `LUTHIER_END_HOLD=<twelfths of a quarter>` sets 844's least last note where the kept line ends are not in use (`metre_engine.py`, one line). Unset: 6, as before; song 76 unset is byte for byte the run of record (checked).

**Honesty about order:** I ran the trial before writing this file; no prediction was written first. Treat the readings as a first look.

| song 76, run76_package.env | LINE_END_HOLD | STRESS_BEAT | PART_MOTION | line ends (last note in twelfths: count) |
|---|---|---|---|---|
| unset (the run of record) | 0.021 | 0.771 | 0.378 | 6: 35, 3: 12, 24: 1 |
| LUTHIER_END_HOLD=12 | 0.854 | 0.638 | 0.392 | 12: 15, 18: 15, 24: 12, 6: 5 |
| LUTHIER_END_HOLD=18 | 0.979 | 0.569 | 0.423 | 24: 34, 12: 7, 9: 5, 18: 1 |

**What it shows.** The hold is mended and the line ends come out varied at 12 (a quarter, a dotted quarter and a half in near equal shares), the song the same length. **Two cautions.** (1) 0.854 is above the nines' range: higher is not better, and a hold on nearly every line is its own sameness. (2) STRESS_BEAT falls from 0.771 to 0.638: the longer gap pushes stressed syllables off the beat. Neither is settled.

**Next, rule first:** (a) a kept table of line ends for 6/8 and 3/4, so the hold is drawn as 899 draws it and not set to one floor; the corpus to read is the songwriting session's and test songs' to name. (b) Until then, the songwriting session may try `LUTHIER_END_HOLD=12` on a spent 6/8 or 3/4 lyric and read all five checks; it is not a default.
