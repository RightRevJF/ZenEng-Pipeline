# I4 on P1: runs (judging research, 15 Dec 2026, 02:17 pass)

## Run 1, of record (rule 253c37ab; `result_run1.json`, `count_run1.txt`)
- The count: 2 pairs counted (8 right, 2 wrong), **no reading**, for all pairs and for the writer's six.
- **The code did not do what the rule says.** The rule reads the approach as "from the line before the title's line up to the title".
  - P1's records number their lines within each section (0, 1, 2, 3, 0, 1, ...).
  - i4_lead finds "the line before" by its number, and takes that number's first note in the whole song. So each approach ran back to the song's first section.
  - The approaches came out 100 to 650 notes long (approach_notes 303 for song 29; leads up to 65 beats).
  - Run 1's leads are not the rule's quantity, and its counted and apart pairs are artefacts of that.
- Found after the run, on reading its approach_notes print. No rule was changed.

## Run 2 (the code mended to the rule; rule unchanged)
`measure.py` gives each (section, line) its own running line index before calling i4_lead, which is unchanged. Selftest on the made-up record still 2 of 2 (its lines were already numbered through). Run 2 is reported beside run 1. Run 1 stays of record as the first run; run 2 is the reading the rule describes.

## Run 2's own fault, found at the same pass (`result_run2.json`, `count_run2.txt`)
- Run 2: 4 counted (pairs 1 and 2 right, 20 and 21 wrong), **no reading**. The writer's six: 2 counted, both right, no reading. Apart: 16 (set aside longer), 18 and 18b (kept longer). Unreadable: 3, 8, 17, 19.
- **Run 2 still did not do the rule's "line".** It keyed a new line on (section, line). A line whose pickup sits in the previous section's last bar was split in two, and the pickup became "the line before".
  - Song 29: 40 line runs against the records' 32.
  - Song 25: 42 against 37.
  - The kept sides of 16, 17, 18 and 18b: 43, 66, 49 and 49 against 40, 64, 46 and 46.
- Found by counting line runs after run 2. No rule was changed.

## Run 3 (the code mended to the rule again; rule unchanged)
A new line starts where the record's own line number changes; sections are still the form's (for arrivals). Selftest 2 of 2. All three runs are reported; run 1 stays of record as the first run, and run 3 is the reading the rule describes.
