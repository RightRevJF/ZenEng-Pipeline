# I4, second reading: "The title is told before it arrives", as mended 18:44 and re-based 22:31 (judging research, 15 Dec 2026, 02:17 pass)

**Mantra: engine checked** (I4's page and `i4_lead.py` on main at dc96f0be, selftest 9 of 9 reproduces); **goal** (a derivation is judged first on whether its steps hold); **mathematics first** (made-up songs only: `i4_recheck.py`, output in `i4_recheck_output.txt`). No song and no P1 record was read. The record format (`oh_measures.Rec`: on, dur, midi, sec, line, text, stress; sections from the form) was read for what an adapter must supply, not for any value.

## The 18:17 faults, as mended
| fault (I4_CHECK.md) | mended? | |
|---|---|---|
| A. the context confined to the approach | **yes** | a verbatim return reads 10 of 10 |
| C. a share where step 5 counts | **yes, and better** | the law reads lead in beats (22:31); the share is a print |
| D. one split syllable reads as a new tune | **stated** | pairs differing in syllable count inside the approach reported apart |
| E. the song mean reads how often the title is sung | **yes, if sections are given** | below, E2 |
| the one-hearing idealisation; Gold et al. 2019 | **stated, named** | |

The 22:31 self-check (lead in notes equals the setup's syllable count on verbatim returns) is right, and beats follow from step 5's anticipation in time. **Steps 1 to 5 now hold**, with the limits stated.

## What is left (none of it a step fault)
- **E2. The fallback brings E back.** With no `section` on the notes the code falls back to `line`, so a title sung on two lines of one chorus is again two arrivals: the same song reads per-arrival leads (0, 10, 8 notes) without sections against (10) with them. P1's records carry no section per note. **The adapter must give each note its section from the record's form.**
- **R. Rests.** Without an `onset` key the beats are summed durations, so a rest inside the known stretch is not counted: 12 beats against 14 with a two-beat rest. **The adapter must pass the record's own onsets** (the code already takes them).
- **A2. A change just before the approach moves the reading.** Since the context may now start before the approach (A's mend), the verse line before the setup line changes the knowing point: kept verbatim, lead 10 notes (12 beats); that one line changed, 7 notes (8 beats), with the approach untouched. Falsifier 1 counts only pairs that differ inside the approach. **Say now how a P1 place before the approach is read:** counted when lead differs, or reported apart. Either is sound; it must be fixed before the reading.
- **Wording.** Steps 4 and 5 still name the share LEAD as the law; falsifier 1 says "the count"; B3 reads "lead ≥ 4 notes". After 22:31 all three should read lead in beats. Across songs (B3) a beat is the notation's unit, not a listener's: a song written in half time reads double. Seconds would compare songs; beats are fine within a P1 pair.

## Verdict on I4's steps (second reading)
- **The steps hold.** The 18:17 faults are mended or stated.
- **I4 may go to P1** under a rule file pushed first, which (1) reads lead in beats from the record's onsets, (2) takes sections from the form, (3) says how places before the approach are counted, and (4) reports apart the pairs that differ in syllable count inside the approach.
- **What P1 can give is small.** P1's places may rarely sit in a returning title's approach, and with 4 or fewer readable pairs nothing can pass or be put out (test songs' WHAT_P1_CAN_SHOW).
