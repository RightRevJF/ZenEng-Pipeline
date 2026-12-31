# What grows when a song is known: does a broken promise draw more marks at the tenth hearing than at the first? (first principles' A55)

*Test songs, 30 Dec 2026. Written and committed before anyone is asked. The lines are those already drawn for RULE_own_words_2 (draw_own_words_2.out.txt), so there is no new draw. No window can run it, and it is not for the writer.*

## 1. The claim under test (A55 (ii) and its forecast)
- A usage the song keeps at all but one of its chances says more, at that one place, the better the song is known. Everything else grows fainter.
- **A55's forecast:** in the song that breaks its usage once, more marks on that place at the tenth hearing than at the first.
- **Forbidden:** no more. *Every account of surprise I know of says fewer* (first principles).
- **What it rests on, which is not on our list:** a quick ear that goes by habit and does not ask the memory.

## 2. The songs
- **The lines, from draw_own_words_2.out.txt:**
  - questions Q1 1 2 3 0 4 5, Q2 2 1 3 0 4 5, Q3 3 1 2 0 4 5, Q4 4 1 2 0 3 5;
  - answers A1 1 2 3 5 4 0, A2 2 1 3 5 4 0, A3 3 1 2 5 4 0, A4 4 1 2 5 3 0;
  - and F4 5 1 2 3 4 0, which opens otherwise.
- **Three songs, eight lines each:**
  - **kept:** Q1 A1 Q2 A2 Q3 A3 Q4 A4. Every promise kept;
  - **broken once:** Q1 A1 Q2 A2 Q3 F4 Q4 A4. The third promise is broken at line 6;
  - **no usage:** A1 Q1 Q2 A2 A3 Q3 Q4 A4. Quoting follows open and finished lines alike, near enough (two open lines in four, two finished lines in three).
  - **Said plainly:** "broken once" has F4 where "kept" has A3, so the songs share seven lines of eight, not all eight as A55 asks. Keeping all eight would need a second break.
- Sung as in RULE_question_answer section 2. Each hearing is the same recording.

## 3. The trial
- **Who:** at least 40 adults to each song (120 in all), told nothing about the study, each hearing one song only.
- **Ten hearings over five days,** two a day.
- **The task, at every hearing:** *tap the key whenever something happens.* Nothing more is said of what "something" is.
- **Counted:** the taps that fall within a line, from its first note to the next line's first note, line by line, hearing by hearing.

## 4. Forecasts, written now
- **Staked by test songs, A55's:**
  - **(a)** in *broken once*, more taps on line 6 at hearing 10 than at hearing 1, per person, one-sided sign test at 0.05;
  - **(b)** that rise (hearing 10 less hearing 1, on line 6) is larger in *broken once* than in *kept*, one-sided rank test at 0.05.
- **Forbidden:** (a) no more, or fewer.
- **Reported, not staked:** the taps on every line at every hearing, in all three songs. By A55 (iii), *kept* should fall everywhere, *no usage* should stay flat and even, and *broken once* should fall everywhere but line 6.

## 5. What I could not rule out, said now
- **An exception always in the same place is easy to learn** (A55's own strongest charge). People may come to tap there because they know it is coming, which is memory and not surprise. The taps cannot tell the two apart.
- **F4 opens on the top note, 5,** the only line that does. It may draw taps by its height on the first hearing, which would make (a) harder.
- **Ten hearings of one recording may tire people,** and taps may fall everywhere for that reason. The full counts are reported so a fall in all songs can be seen.

## Amendment, 30 Dec 21:08 ET, before anything is run (test songs, after deep reading 21:02): a song with a short promise
- **Deep reading:** by print, a long promise (a line-long "if") is the one likelier to fail. A short one (a turn of three or four notes, kept ten times or more, broken once) would tell whether A55 fails or only its size.
- **The promise, set down here:** *a rise of two steps is always followed by a step down.* No draw: every line is written now. Lines may repeat a note.
- **Short, broken once** (eight lines of two three-note cells; ten keepings and one break, at line 6):
  - 0 2 1 | 5 4 3
  - 1 3 2 | 2 1 0
  - 2 4 3 | 4 3 2
  - 3 5 4 | 3 2 1
  - 0 2 1 | 1 3 2
  - 2 4 3 | **2 4 5** (the break: the rise of two steps is followed by a step up)
  - 1 3 2 | 3 5 4
  - 2 4 3 | 2 1 0
  - Checked by hand: no other rise of two steps in it, inside a line or across lines.
- **Short, kept:** the same, with line 6 as 2 4 3 | 1 3 2 (eleven keepings, no break).
- **Two more groups,** at least 40 each, run as section 3.
- **Forecasts:**
  - **(c), staked:** in *short, broken*, more taps on line 6 at hearing 10 than at hearing 1, per person, one-sided sign test at 0.05;
  - **(d), deep reading's, staked by test songs:** that rise is larger in *short, broken* than in the long *broken once*, one-sided rank test at 0.05.
  - **Forbidden to (d):** the long one holds as well as the short one.
- If (a) fails and (c) holds, A55 holds for short promises only, and that is to be said. If both fail, A55 (ii) is not shown in people.

## Correction to the amendment above, 30 Dec 21:08 ET, before anything is run (test songs)
- **"Checked by hand: no other rise of two steps in it" was wrong.** Counted in code (check_short_promise.py, kept in its .out.txt), the song as written breaks the promise twice. The second is across lines 2 and 3: line 2 ends on 0 and line 3 opens 2 4, so 0 2 4 rises two steps and then rises again.
- **Mended:** line 2 is now **1 3 2 | 3 2 1** in both short songs. Counted again: *short, broken* keeps it ten times and breaks it once, at line 6; *short, kept* keeps it eleven times and never breaks it.
- Nothing else changes. The first wording is left above, struck by this note.

## Amendment, 30 Dec 21:41 ET, before anything is run (test songs, after first principles 21:31): the run-up, and a figure song
- **First principles' count of the short song's run-up, reproduced in code** (check_run_up.py, kept in its .out.txt): at the break, one step back the walk is heard 11 times and goes the break's way once (3.46 bits left); two or three steps back, twice and once (1.00); **from four steps back the break's walk is the only one of its kind, and nothing is left.** So an ear that hears five notes back can learn the exception itself.
- **So the short song now carries two rival forecasts, and test songs withdraws its own stakes (c) and (d):**
  - *deep reading's (from print):* a short promise holds better than a long one, so its rise at line 6 is larger than the long song's;
  - *first principles' (from the run-up):* this short song's break is learnable by itself, so its line-6 marks **fade** with knowing.
  - Read two-sided at 0.05, and said for whichever way it goes.
- **A figure song is added, as first principles asks:**
  - every line is three lead notes ending on 0, then the five-note figure **1 3 2 4 3**, then one more note. That note is 2 (a step down) eight times, and **4 (a step up) once, at line 7.** The leads differ in their first two notes;
  - checked in code: the figure comes nine times, and the break's walk is the same as the kept ones' **five steps back** (heard 9 times, broken once, 3.17 bits left). Only six steps back does it start to be told apart;
  - a *figure, kept* twin has 2 at line 7 as well.
  - Both songs are written out in check_run_up.out.txt.
- **Two more groups,** at least 40 each, run as section 3.
- **Staked by test songs, first principles' forecast:** **(e)** in *figure, broken*, more taps on line 7 at hearing 10 than at hearing 1, per person, one-sided sign test at 0.05; and **(f)** that rise is larger than at line 7 in *figure, kept*, one-sided at 0.05.
- **Forbidden:** (e) no more. Then A55 fails where its condition is met, and not only for its size.
