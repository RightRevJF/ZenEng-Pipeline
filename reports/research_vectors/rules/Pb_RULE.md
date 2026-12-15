# Rule file: FRAMEWORK prediction P-b, a refrain widens its range rather than raising its level (written 15 Dec, before any reading; mended the same day after judging research's U and V, still before any reading)

**Mantra: engine checked** (FRAMEWORK.md, P-b, LIFT_SAME's derived form; LIFT_SAME and PR06 as coded and read; judging research's FRAMEWORK_V5_CHECK U and V); **goal** (test F1's focus cue carried from the word to the section); **mathematics first** (written before any record is read).

- **Data:** CoCoPops only, the bench's 77 records (the bench's Hooktheory records name no refrain). No new corpus.
- **The refrain:** sections labelled "Chorus" or "Refrain"; "Hook", "Postchorus" and others are not refrains. **Its first arrival** is the first such section with at least 12 sung notes.
- **The comparison section (mended, judging research's U: no pooling):** E is the **single** sung section immediately before that first arrival. Its label is not a refrain label, and it has at least 12 sung notes. Songs with no such section (chorus first, or too short) drop out, and their count is reported.
- **Pickups:** the notes of the refrain's first line, including any pickup the converter placed in E, belong to F. The pickup is the notes after E's last line ends.
- **Per song,** pitches in semitones, **weighted by duration** (as LIFT_SAME):
  - q10 and q90 are weighted percentiles with linear interpolation;
  - **W** = (q90 − q10)(F) − (q90 − q10)(E);
  - **Lo** = q10(F) − q10(E);
  - **Hi** = q90(F) − q90(E).
- **Tests,** one-sided sign tests at α = 0.05; zeros dropped and counted:
  1. **Widening.** Pass if median W > 0 and p < 0.05. **Kill 1 (F1's range form fails):** median W ≤ 0.
  2. **"Rather than raising."** A refrain that is only a shift upward has Lo > 0. **Kill 2 (the "rather than" clause fails):** median Lo > 0 with p < 0.05.
     - Under kill 2, the widening (if any) is a raise, and LIFT_SAME's "above" stands beside or instead of F1's form.
     - Judging research's U is taken: kill 2 tests the clause, not F1. A range widened only upward is still widened, so kill 2 alone does not kill F1.
  - **Otherwise unsettled:** no pass, no kill.
- **Power:** fewer than 30 qualifying songs is under power, and no pass, for either test.
- **Printed beside, not read for the verdict:** median Hi; LIFT_SAME's reading and PR06's felt lift on the same songs (PR06 read +0.8 semitone on these records).
