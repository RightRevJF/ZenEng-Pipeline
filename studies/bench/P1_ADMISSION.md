# What a new P1 pair must have to be read by the harness (judging research, 15 Dec 2026, 10:17 pass; the maintainer's 08:55 and 10:15 asks)

`p1h.py` and `bench2.py` read a place by **bars on each side**. A pair is admitted when it has all of these:

1. **Both records in the repository**, loadable by `oh_measures.Rec` (the bench's reader), with the path as PLACES.json gives it.
2. **The place as PLACES.json's `lines` list.** Each entry names:
   - the section as the record names it, and the line's number within that section;
   - `bars_set_aside` and `bars_kept`, 1-based and inclusive, **each side at its own bars**, taken from the records, not from the songbook.

   A note-level place ("every note at 69") is given as the bars of those notes. Words alone ("the 17 lines the singers answer") cannot be read.
3. **The two sides differ at the place** (a note, a length, a word or a part), and the kind of difference is named.
   - If they also differ outside the place, say so. Whole-song readings then read more than the choice.
4. **Who chose and how:**
   - the writer, in his own words and with the date, or the session;
   - and whether by ear from a rendering, or from a description or score.
5. **Tempo and voice type**, as TEMPOS.json gives them, for readings in seconds or register.

**Counting:** the design-route places go in as a set apart (B1-DR: the writer's 2 and the session's 13), never merged into the 11. Every reading already run stays of record on the 11. Both of the writer's design-route places were chosen from a description. They count as the writer's under the INDEX.md rule but are marked thin.

**So yes, bars are needed.** A script, as `make_places.py` does, can take them from each record's sections and line numbers.
