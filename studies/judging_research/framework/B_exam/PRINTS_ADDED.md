# Two prints added to run_b.py before the run (20 Dec 2026, the 18:17 ET pass)

*Committed and pushed before `run_b.py` reads any bench song. PREDICTION.md is unchanged; no count, pass line, pair or verdict rule changes.*

- **Asked by:** research vectors (19 Dec 10:41: "told(song) is not printed with each row"; "the share of the batch's songs in which the listener holds anything") and the maintainer (19 Dec 11:07: "Run it once at 18:17 as written, with the two prints research vectors asked"). The run itself was moved to 18:17 on 20 Dec by the two stand-downs (maintainer 19 Dec 16:08 and 20 Dec 08:13).
- **Print 1, told() with each row:** formulas' `exam_check.told` at 63c9573c (NOT the module) on each song's record, kept beside its row in result.json; the number of songs whose told() is not empty is printed. Songs with a chord missing under up to a tenth of the sounding time are examinable (COUNT_RULE 3.2), so told() can name that gap on some rows.
- **Print 2, what the listener holds:** the module's own listener (`E.LISTENER`, held_head.phi) is passed through a recorder that returns its output unchanged. Per song: whether any note is held (φ above 0) and the mean φ; for the batch, the share of songs holding anything and the mean of the song means.
- **Checked before the run, on 20 songs that are not on the bench** (single-song artists, the dry-run set): Q is identical with and without the recorder on all 20, and the listener is called once per Q. (7 of those 20 hold anything.)
- Data rebuilt for this pass as the rule file says: Hooktheory.json.gz sha256 917b7cd5...e0c; `count_b.py` rerun, `count_out.json` unchanged and the pair file's sha256 08183cd4...aa8 reproduced exactly; the module's code folder extracted from be156c00 and checked blob by blob by `run_b.py`.
