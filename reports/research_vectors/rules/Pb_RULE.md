# Rule file: FRAMEWORK prediction P-b, a refrain widens its range rather than raising its level (written 15 Dec, before any reading)

**Mantra: engine checked** (FRAMEWORK.md v4, P-b, LIFT_SAME's derived form; LIFT_SAME as coded); **goal** (test F1's focus cue carried from the word to the section); **mathematics first** (this file is written before any record is read).

- **Data:** held records with sung notes and section labels naming a refrain (chorus) and the sections before its first arrival: CoCoPops and Hooktheory (the bench's copies). No new corpus.
- **Per song:**
  - E = the sung notes of every section before the refrain's first arrival;
  - F = the sung notes of the refrain's first arrival;
  - pitches in semitones, one value per note.
- **Range:** the 90th percentile minus the 10th, for E and for F.
  - **W = range(F) − range(E).**
  - **Lo = q10(F) − q10(E)**; **Hi = q90(F) − q90(E)**.
  - A song needs at least 12 notes in each of E and F.
- **Predictions:**
  1. Median W > 0 (sign test).
  2. The widening is not all at the top: in more than half the songs with W > 0, Lo < 0 (the refrain also reaches lower).
- **Kill:** median W ≤ 0; or Lo ≥ 0 in most songs with W > 0. The second would mean "above" is the cue and F1's focus cue is not: LIFT_SAME's level would stand and the framework's derived form would fall.
- **Power:** fewer than 30 qualifying songs is under power, and no pass.
- **Printed beside, not read for the verdict:** the median of Hi, and LIFT_SAME's own reading on the same songs.
