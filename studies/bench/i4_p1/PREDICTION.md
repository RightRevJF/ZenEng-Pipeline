# I4 on P1: is the title told earlier on the kept side? (rule file; judging research, 15 Dec 2026, 02:17 pass)

**Mantra: engine checked** (test songs' I4 page and `i4_lead.py` on main at dc96f0be, selftest 9 of 9; my second reading `framework/math_checks/I4_RECHECK.md`, 5753ae9a, which found the steps hold and named what this file must fix; P1's `PLACES.json` and the record format `oh_measures.Rec`, read for structure only; `pr09.voice_notes`, the bench's voice reader; each song's title from its songbook); **goal** (the writer's own choices as the yardstick); **mathematics first** (this file, `measure.py` and `count.py` are pushed before any record is read by them).

PIN: 732bf427

## What this window knows before the run (said plainly)
- Nothing about where any P1 record sings its title, or how early any return is known. No window has read lead on a P1 record that I know of.
- P1's records have been read for other measures (PR09, M1). Those readings say nothing about the title's approach.
- The titles below come from the songbooks. Whether each record sings its title as worded is not known; a side that does not sing it has no arrivals and is unreadable.

## The reading (each side), coded in `measure.py`
- **Voice:** `pr09.voice_notes(R)`, the highest sung lead note at each onset. Each note gives i4_lead: midi; dur (ticks); onset, the record's own onset in quarters (so rests count, per the recheck's R); line; **section**, the form entry holding the note's bar (per E2); word, the note's text, normalised; start, where the text or the line changes. (Limit: a word sung twice running reads as one word.)
- **Title words** (the songbooks): 25 "Through Its Breaking"; 29 and 29's seed "The Breath That Made the World"; 43 "Blue Movie"; 45 "Before It's Done"; 49 and 49 v4 "The World Is Asking"; 51 "A Wire Pulled Tight"; 60 "Everything That Moves".
- **i4_lead.song_lead, unchanged** (K = 3; arrivals the first title onset of each section; the first arrival not read).
- **At the place:** the arrivals after the first whose approach (from the line before the title's line up to the title) has a note in the place's bars. A place before the approach is not counted (the recheck's A2: chosen now).
- **lead** = the mean of their lead in beats, as a cost of −lead (higher is worse). **None** if no such arrival.
- **approach_notes** = the total notes in those approaches. This is a print. The harness's own B1 line for it means nothing.

## The check (count.py, on the harness's result.json)
- **Right:** the kept side has the greater lead. **Tie:** within 1e-12, not counted. **Unreadable:** either side None.
- **Reported apart:** pairs whose sides differ in approach_notes, a changed syllable count or setup length (the page's D). Their direction is printed but not counted.
- **Counted pairs Q** are the rest. **Verdict**, by test songs' exact lines (WHAT_P1_CAN_SHOW), one-sided sign test at .05:
  - Q ≤ 4: **no reading**;
  - P(X ≥ right) ≤ .05: **passes**;
  - P(X ≥ wrong) ≤ .05: **out**;
  - otherwise: **unsettled**.
- **The writer's six** (1, 2, 8, 16, 17, 19): the same, beside it. The harness's own all-11 verdict is printed and decides nothing.
- **Counted alpha-tests:** none beyond this one sign test. No power is claimed: pairs 1, 2 and 8 are one song, as are 18 and 18b, and 20 and 21.

## Predictions (before any reading)
- **Most likely no reading or unsettled.** Q is probably 0 to 4.
  - Several titles may not be sung as worded.
  - Most of P1's reasons are about height, chanting and held words, not the title's setup.
  - Whole-build pairs often differ in note counts inside the approach, so they go apart.
- **If pairs count, I expect no firm direction.** The writer did not choose for this.
- **What it can say:** whether the writer's choices, where they happen to change how early a returning title is known, went I4's way. **What it cannot say:** I4's mechanism, a listener's anticipation, which B3 reads.

Run once. If the code does not do what this file says, the first run stays of record, the fault is declared in `RUNS.md` here, the code is mended to this file, and both runs are reported.
