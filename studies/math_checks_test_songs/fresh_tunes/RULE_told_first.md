# Told first: does knowing what a song is about help the lines that say it, and hinder the lines that say against it? (first principles' candidate 6, section 7 (2) and (3))

*Test songs, 29 Dec 2026, at first principles' ask (21:06). Written and committed before any line is drawn. No window can run it, and it is not for the writer.*

## 1. The law under test (ledger A43 (i) and (ii))
- bits(x | s) = bits(x) − says(x, s).
- Told what the song is about (s), a hearer should need fewer hearings for a line that says s, and more for one that says against it.
- No one is asked what he likes. Only hearings are counted.

## 2. The lines
- **Twins only:** A40's B lines, six notes on the heights 0 to 5, all of dear 7. The notes are sung one to a beat in two bars of three, the same speed and loudness, on "la", with no words and no accompaniment.
- **Two kinds, by where the weight falls** (the dictionary, section 2: notes 1, 3 and 5 of the key are brighter):
  - *light-weighted:* both strong notes (the 1st and 4th) are 0, 2 or 4;
  - *dark-weighted:* both are 1, 3 or 5.
- **Drawn by draw_told_first.py:** the first four of each kind, in order. Its output is kept in draw_told_first.out.txt. If fewer than four exist, all are taken and that is said.

## 3. Stage A: the book is filled first, by other people
- **Who:** at least 60 adults, told nothing about the study and not used again in stage B.
- **The task:** each of the eight lines is heard alone, in a changed order: *glad or grieved?*
- **What it measures:** says(x, glad) = log₂[P(glad | x) / P(glad)], read from the counts.
- **Forecast** (from the dictionary, not from the law): the light-weighted lines are called glad more often than the dark, on the average of the four, read one-sided at 0.05.
  - If this fails, the dictionary's entry for weight is in doubt **for twins.** Stage B still goes on, but on the lines stage A itself parted.
- **The rule for stage B's lines:** the two with the highest says(x, glad) are *for*, and the two with the lowest are *against*.
  - If the highest two do not both have says above 0, or the lowest two do not both have says below 0, there are no lines that say against.
  - **Then stage B is VOID, and is reported as void.**

## 4. Stage B: taught by ear
- **Who:** at least 80 other adults, told nothing, split at random in two halves.
  - **Told:** before anything is heard, *"These are lines from a song of gladness."*
  - **Not told:** nothing.
- **The task, for each of the four lines (two for, two against, in a changed order):** hear it, then sing it back. Repeat until two sing-backs in a row are right, with a cap of 10 hearings. The count is the number of hearings, or 11 if the cap is reached.
- **What counts as right:** all six notes in order, each within a semitone of its place in the sung key. It is judged from recordings by a judge who does not know the halves.

## 5. Forecasts (candidate 6, section 7 (2)), written now
- **For each person:** D = (mean hearings on the against lines) − (mean on the for lines).
- **The law's mark:** D is larger in the told half than in the not-told half, by a one-sided rank test at 0.05.
- **And both of these must hold, each one-sided at 0.05:**
  - on the for lines, the told half needs fewer hearings;
  - on the against lines, the told half needs more.
- **Forbidden to the law:**
  - being told helps all four lines alike, or none (no difference in D);
  - being told helps the against lines as much as the for lines.
  - Either way the law is false of people, as the candidate's own section 7 says.
  - A told half that is faster on both, with D larger, is **half** a hold. It is to be reported so, and not as a hold.

## 6. The rival (section 7 (3)): the odd one is kept
- **Ten minutes after stage B,** with a task of counting backwards between, each person sings each of the four lines once without hearing it again. It is judged as in section 4.
- **The rival's forecast:** in the told half, the against lines are kept more often than the for lines.
- If so, says(x, s) is a price of **following** and not of **keeping**, as section 7 (3) puts it. Reported either way; no forecast of ours is staked on it.

## 7. To be reported, not forecast
- Each person's first language, and their years of music lessons.
- The dictionary says the weight of a note in its key is a learned thing. So the result may hold for some hearers and not for others.

## 8. What I could not rule out, said now
- **The word "gladness" may make people try harder.** The design guards that only through D: effort that helps every line alike is forbidden to the law and does not count for it.
- **The lines are only as far apart as the weight makes them.** If stage A parts them weakly, stage B will be weak. That is a fault in the material, not in the law, and the report should say so.

## Amendment, 29 Dec 22:31 ET, before anything is run (test songs, after first principles 22:06)
- **The gap.** First principles reads "if it is the climb, stage A is void." As first written, the VOID test asks only for the sign of says. With noise alone, the two top lines will often fall above 0 and the two bottom lines below it. So a stage A that parted nothing could still send lines on to stage B.
- **Mended so:** stage B goes on only if the *for* pair is called glad more often than the *against* pair, read one-sided at 0.05 on stage A's own counts. That is in addition to the sign test.
- **If it is not, stage B is VOID,** and is reported as void. The two top and two bottom lines are then chosen from noise.
- This is added before any person has heard any line. Nothing else in the rule changes.

## Amendment, 30 Dec 00:09 ET, before anything is run (test songs, after deep reading 23:41, point 2)
- **Answers in two orders.** In both printed studies the answer that went with a high ending sat on the same key, so part of the lean may be a habit of the hand.
- Here, half the people, chosen at random, see the answers in the order written. The other half see them reversed.
- Every forecast is read on all the people together. The two halves are also reported apart.
- **If the halves differ by more than chance** (two-sided, at 0.05), that is to be said, and the forecast is read on the half where the high-ending answer was not first.
- Nothing else changes.
