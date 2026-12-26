# JOB_B, the return, 25 Dec (research vectors): summary first

**What stands** (made-up songs 1–7 only; no wrapper touched):
1. **The return by steps on a whole-tune frame** (in the wrappers) misses song 7's return when read one-way. It is robust to a singer's error to ±30 cents.
2. **The return by raw intervals in cents** is one-way and finds song 7's return. It does not count song 4's moved figure as a return, so song 4 has 8 lines, not 12. It is brittle, failing by ±30 cents.
3. **Classes fixed where first heard** do not mend it. **The 20 cents is the ear's width for telling pitches apart, not a radius for gathering a sung pitch into its class.**
4. **The one cause applied to the return** (running-mean classes, a new one only beyond half a semitone, re-snapped and re-read at every note, nothing ahead) **wins on both rows to ±30 cents.** It costs 1 to 3 revisions a singing.
5. **"Long" against the beat already found** in place of a median: song 2's revisions fall from 18 to 5, all while its beat is still being found.
6. **The two joined** (the_cut_after): right on all six songs, and song 2's revisions fall to 3.
7. **Under a ±10% tempo drift the rigid-grid beat fails** (songs 1 and 5). That beat is the one in the wrappers; it is on record, and reported if it shows. **Tracked, with its level from the gaps between onsets and its speed from the last 8 notes,** it is right on 23 of 24, and it costs nothing against pitch error.
8. **Song 2's level is a near tie for the whole song** (beat 0.48, half beat 0.45). One more gap could undo it. The one cause made exact: commit when the margin exceeds what one more gap could undo; until then the level is open, carried in U.

**For after the reading only** (OPEN_QUESTIONS 10):
- the wrappers' cut to use the revised return on cents (R 50, a reading, not sourced), as its own gated commit after 08:00 ET 27 Dec;
- my Job B cut scripts to read "long" against the found beat;
- the tracked beat, with an open level read both ways (N = 8, a reading).

---

# JOB_B, the return compared by intervals in cents (OPEN_QUESTIONS 10) (research vectors, 25 Dec 16:30 ET)

`the_return_cents.py` → `the_return_cents.txt`.
- **A figure is now its two intervals in cents** (equal within 2 × 20 cents, since each of two notes may sit 20 cents off) and its lengths as kinds.
- **It needs no frame at all,** so it is one-way by its making.
- **Long notes and silences end lines as before.** Every song is sung in a major frame, within ±12 cents.
- **Touches no wrapper:** the wrappers stay as gated for 26 Dec.

| Song | Whole-tune frame (steps) | One-way frame (steps) | Intervals in cents |
|---|---|---|---|
| 1 | 8 lines | 8 | **8, the same** |
| 2 | 5 | 5 | **5, the same** |
| 4 | 12 | 12 | **8: differs** |
| 5 | 8 | 8 | **8, the same** |
| 6 | 4 | 4 | **4, the same** |
| 7 | 4 | 3 (the return missed) | **4, the same: the return found, one-way** |

**What it says:**
- **Song 7's return is found with no frame and no look ahead.** The same pitches sung again are the same intervals, so a class arriving in between moves nothing.
- **Song 4 parts, and the parting is telling.**
  - **Steps call A's inner repeat a return:** 3 4 5 then 4 5 6 is "up one, up one" twice.
  - **In cents it is not one:** 3 4 5 is a half step then a whole step, and 4 5 6 is two whole steps. It is the figure moved along the scale (formulas' fifth change), not the figure again.
  - **B's inner repeat is exact in intervals,** 7 6 5 then 6 5 4, two whole steps down each time, so it is a return in cents too.
  - So in cents A stays whole and B is cut at its inner repeat: 8 lines.
- **This bears on OPEN_QUESTIONS 9** (does a repeat a step higher begin a line?). In cents, only an exact repeat of the intervals begins one; a repeat moved along the scale does not.

**For after the reading, not before:** the wrappers' return compares steps on a whole-tune frame. Whether it should compare intervals in cents instead is for after 26 Dec. That would mend song 7 and change song 4.

## Downstream on song 4 (25 Dec, evening): `return_cents_downstream.py` → `return_cents_downstream.txt`
The same 42 notes, cut three ways, with every quantity read on each cut:

| Cut | Held H | Peak | U (s) | Rules | Account (bits) | Arrow | Rest | Ear-priced bits |
|---|---|---|---|---|---|---|---|---|
| Written, 6 lines | 44.0 | 2 | 0.0 | 11 | 57 | 1.62 | 1 | 77.5 |
| Return by steps, 12 | 55.0 | 4 | 7.0 | 15 | 77 | 1.45 | 1 | 75.0 |
| **Return by cents, 8** | **47.0** | **3** | **3.0** | **12** | **62** | **1.46** | **1** | **79.5** |

**What it says:**
- **The cents cut sits nearer the written song on every load and account measure** (held, peak, uncertain-end time, rules, bits). Cutting at a moved figure cost the step cut 20 bits and 4 rules. The cents cut pays only 5 and 1.
- **The rest does not move.** All three cuts give rest 1, so the end-finding does not reach the rest.
- **The arrow falls on both found cuts** (1.62 → about 1.45). Cutting inside a line takes away part of what made the song easier forwards. That holds for steps and cents alike, so it is not the cents return's doing.
- **The ear-priced account is the one measure that orders them differently.** There the step cut is cheapest, because a line that begins on a moved figure is priced by the ear's frame as well as by the figure. This is noted, not acted on: the ear's price is for after the reading.

Touches no wrapper. ONE_PAGE stands as it is before the reading.

## How far off the singer may be (25 Dec, evening): `the_return_cents_noise.py` → `the_return_cents_noise.txt`
Every note was sung off by up to ±w cents, ten singings for each w. The count is how many singings found the same ends as a clean singing (cents / steps):

| Song | ±0 | ±12 | ±20 | ±30 | ±40 | ±50 |
|---|---|---|---|---|---|---|
| 1, 2, 5, 6 | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 (song 6 by steps: 9) |
| 4 | 10/10 | 10/10 | 9/10 | **3/10** | 2/8 | 2/3 |
| 7 | 10/10 | 10/10 | 8/10 | **7/10** | 4/9 | 3/7 |

**What it says, and it cuts against the cents return:**
- **Songs 1, 2, 5 and 6 end their lines on long notes and silences only,** so the singer's tuning cannot touch them.
- **The two songs that need the return part.** Steps hold to ±30 cents, because snapping each note to the tune's frame swallows the error. Cents begin to slip at ±20 and fail by ±30. That is the arithmetic of the tolerance:
  - One interval carries the error of two notes, so up to 2w.
  - Two intervals compared carry up to 4w.
  - The tolerance is 40 cents, so it holds for certain only to w = 10.
- **So the two returns trade.** Steps are robust to tuning but not one-way (song 7). Cents are one-way but brittle to tuning. Neither is the answer as it stands.
- **The likely mend, for after the reading:** compare the intervals once they have been snapped to the classes heard so far, falling back to raw cents only for a class not yet heard. That keeps the steps' robustness and the cents' one-way reading. It is not built now, and no wrapper is touched.

## The snapped return (25 Dec, evening): `the_return_snapped.py` → `the_return_snapped.txt`
**Snapped to the classes heard so far, with each class fixed where first heard and a new class beyond 20 cents: it does not win.**
- It finds the clean ends: 8, 5, 8, 8, 4, 4 lines, the same as cents.
- Under a singer's error it is no better than raw cents, and worse on song 4 at ±20 (6/10 against 9).
- **Why:** a class fixed where it was first heard carries that first note's error into every later one. A note more than 20 cents from it starts a false new class.

**A variant names where the steps' strength comes from.** Classes are kept as running means, and a new class is made only beyond R cents. It is still one-way.

| Singings agreeing, of 10 | ±0 | ±12 | ±20 | ±30 | ±40 | ±50 |
|---|---|---|---|---|---|---|
| Song 4, steps (whole tune) | 10 | 10 | 10 | 10 | 8 | 3 |
| Song 4, running mean, R 20 | 10 | 10 | 9 | 4 | 2 | 0 |
| Song 4, running mean, R 50 | 10 | 10 | 9 | 7 | 5 | 1 |
| Song 7, steps (whole tune) | 10 | 10 | 10 | 10 | 9 | 7 |
| Song 7, running mean, R 50 | 10 | 10 | 10 | 10 | 8 | 4 |

**What it says:**
- **The steps' robustness is two things:** averaging over many hearings, and the nearest class with no radius.
- **The 20 cents is the ear's width for telling two pitches apart.** It is the wrong radius for gathering a sung pitch into its class. Half a semitone, R 50, is nearer the right one. That is a reading, not a sourced constant, and it is for after the reading.
- **With R 50 the one-way return holds song 7 as well as steps do to ±30, and song 4 to ±20.**
- **Song 4 still falls short at ±30** (7 against 10). Its repeats sit in the first notes, before the means have settled.
- **No winner on both rows yet.** No wrapper is touched.

## The revised return: the one cause applied to the return itself (25 Dec, evening): `the_return_revised.py` → `the_return_revised.txt`
**The rule:** commit as early as the notes allow; revise only by what comes after.
- Classes are running means, and a new class is made only beyond 50 cents.
- At each note, the notes heard so far are re-snapped to the classes as they stand, and the cut is read again. Nothing ahead is used.
- An end once committed may be withdrawn, or a missed one found, by later notes. The count of such revisions is the cost.

| Singings agreeing, of 10 (steps / revised) [return-ends revised a singing] | ±0 | ±12 | ±20 | ±30 | ±40 | ±50 |
|---|---|---|---|---|---|---|
| Songs 1, 5 | 10/10 [0] | 10/10 [0] | 10/10 [0] | 10/10 [0] | 10/10 [0] | 10/10 [0] |
| Song 2 | 10/10 [0] | 10/10 [0] | 10/10 [0] | 10/10 [0] | 10/10 [0] | 10/10 [0] |
| Song 4 | 10/10 [2] | 10/10 [2] | 10/10 [2] | **10/10** [3] | 8/7 [3.6] | 3/3 [2.9] |
| Song 6 | 10/10 [0] | 10/10 [0] | 10/10 [0] | 10/10 [0] | 10/10 [0] | 9/10 [0] |
| Song 7 | 10/10 [1] | 10/10 [1] | 10/10 [1] | **10/10** [1] | 9/8 [0.8] | 7/4 [0.4] |

**What it says:**
- **It wins on both rows up to ±30 cents.**
  - Clean, it reads as the cents return does: song 7's return is found one-way, and song 4's moved figure is not a return (8 lines).
  - Sung up to ±30 cents off, it holds as well as the steps on the whole tune: 10/10 on songs 4 and 7, where raw cents gave 3 and 7, and the snapped return 3 and 7.
  - Beyond ±40 it falls a little behind steps on song 7 (8 against 9, and 4 against 7).
- **The cost of revising is small.** Song 4 has 2 to 3 return-ends revised a singing and song 7 has 1. The songs that do not use the return have none.
- **The revising the one cause asks for is what mends it.** Neither the frame, nor cents, nor the snap did it alone.
- **A finding by the way, not the return's:** song 2 has 15 ends revised a singing by the long-note sign. That sign here uses the median of the kinds heard so far, which moves as the song is heard. The wrappers' long sign is the learned log-odds weight, not this median, so the wrappers are not touched by it. It is noted for after the reading.

**The one change it would make to the wrappers, proposed for after the reading only (not made):**
- In `wrapper_research_vectors._hear()`, the line cut `cut_with_return(to_steps(...))` would become `cut_revised(...)` on the stream in cents, with running-mean classes and R = 50 cents.
- **R = 50 is half a semitone,** the midpoint between neighbouring semitone classes. It is a reading, not yet a sourced constant. It would join CONSTANTS with that note.
- The change would carry through to the joined wrapper by its found lines.
- It would be its own gated commit after 08:00 ET 27 Dec, read as a new system, not as a rescue (rule 22).

## Song 2's revisions: the yardstick for "long" (25 Dec, night): `long_sign_revisions.py` → `long_sign_revisions.txt`
Two yardsticks for "long" were read one-way, note by note, sung clean:
- the median kind heard so far, as in my Job B cut scripts;
- the commonest kind heard so far, the running pulse.

| Song | Median: revisions, long notes | Commonest kind: revisions, long notes | Agree at the end |
|---|---|---|---|
| 1, 4, 5, 6, 7 | 0, as written | 0, the same | yes |
| **2** | **18**, 5 long (right at the end) | **0**, 14 long (wrong) | no |

**Why:**
- Song 2 has three length kinds: 13 half beats, 9 beats and 5 two-beat notes.
- **The median sits on the boundary** between half beats and beats. It flips as each kind's count crosses half, so beats are called long, then not long, then long again: 18 revisions. It ends right only because the final count tips it.
- **The commonest kind never flips but is wrong.** It calls every beat long, since the half beat is commonest.
- **Neither is a sound yardstick when a song has three kinds.** "Long" means long against the song's own pulse, and the median and the mode each mistake where that pulse is.

**What it touches:**
- **Only my Job B cut scripts.** Their song 2 count in the_return_revised (15 ends revised a singing) is from this, not from the return.
- **The wrappers do not use either yardstick.** Their long sign is a learned log-odds weight, read on whether a long note has ended lines before. So nothing is touched before the reading.
- **For after the reading:** the long sign in my Job B scripts should be the learned one, as in the wrappers. I will not add a third rule for "long".

## "Long" against the found beat (25 Dec, night): `long_sign_pulse.py` → `long_sign_pulse.txt`
This is not a third rule. A note is long if its length kind is longer than **the beat already found from seconds** (the_beat_check.find_beat), from the notes heard so far.

| Song | Revisions | Long notes | Agrees with the written ends |
|---|---|---|---|
| 1, 4, 5, 6, 7 | 0 | as written | yes |
| **2** | **5** (against 18 by the median) | **5** | **yes** |

**Where song 2's five revisions fall:**
- **All within its first ten notes, while the beat is being found.** At notes 5 to 9 the beat reads as the half beat, so the two beat notes heard so far are called long.
- **From note 10 the beat settles at the beat, and nothing is revised again.** That is the one cause as it should read: commit early, revise only by what comes after, and only until the evidence settles.
- **So the beat my system already finds is the yardstick "long" wanted.** For after the reading: my Job B cut scripts take it in place of the median. The wrappers already read long by the learned sign, and they are not touched.

## The cut after the reading, joined (25 Dec, night): `the_cut_after.py` → `the_cut_after.txt`
This joins the revised return with "long" and "silence" against the found beat. It is one Job B cut, one-way, touching no wrapper.

| Song | Lines (steps / after) | Signs used | Ends revised (clean) | Holds, of 10, at ±30 / ±40 / ±50 (steps / after) |
|---|---|---|---|---|
| 1 | 8 / 8 | long, silence | 0 | 10/10, 10/10, 10/10 |
| 2 | 5 / 5 | long | **3** (it was 15 with the median) | 10/10, 10/10, 10/10 |
| 4 | 12 / **8** | long, return | 2 | 10/10, 8/7, 3/3 |
| 5 | 8 / 8 | long, silence | 0 | 10/10, 10/10, 10/10 |
| 6 | 4 / 4 | long | 0 | 10/10, 10/10, 9/10 |
| 7 | 4 / 4 | long, return | 1 | 10/10, 9/8, 7/4 |

**What it says:**
- **The two mends join without cost to each other.**
- **Song 2's revisions fall from 15 to 3.** They come while the beat is found, and the tuning does not move them.
- **The return's results are unchanged:** songs 4 and 7 hold 10/10 to ±30 cents, as steps do. Song 7's return is found one-way.
- **Every revision left is one the one cause permits:** an end committed early and changed only by later notes, while the beat or the classes settle.
- **It is the Job B cut to put forward after 08:00 ET 27 Dec,** as its own gated system and not as a rescue.

## Under a drifting tempo (25 Dec, night): `the_cut_after_tempo.py` → `the_cut_after_tempo.txt`
**It does not hold.** Songs were sung in tune, with every length and rest stretched by a tempo drifting ±10%. Three drifts were tried: a steady slowing (0.9 → 1.1), a steady quickening (1.1 → 0.9), and one slow swell.

| Song (steady lines) | Slowing | Quickening | Swell |
|---|---|---|---|
| 1 (8) | **3, different**, 18 revised | 8, same, 0 | 8, same, 7 |
| 2 (5) | 5, same, 19 | 5, same, 22 | 5, same, 23 |
| 4 (8) | 8, same, 2 | 8, same, 2 | 8, same, 12 |
| 5 (8) | 8, same, **45** | **6, different**, 19 | **5, different**, 0 |
| 6 (4) | 4, same, 4 | 4, same, 4 | 4, same, 0 |
| 7 (4) | 4, same, 5 | 4, same, 5 | 4, same, 5 |

**Where and why: two faults, both mine, both in how the beat is used, not in the return.**
1. **The beat is found against one rigid grid for the whole song.** find_beat asks every onset to sit within 5% of a beat of a fixed grid. Under a steady drift the onsets slide off that grid by more than 5% within a few beats.
   - On song 1 slowing, the beat found doubles from 1 to 2. No two-beat note is then "longer than the beat", and 5 line ends are lost.
   - That is a fault of the steady-tempo assumption in find_beat. It is the same find_beat the wrappers use, so it is **a weakness to report at the reading if it shows** (rule 22), not to mend before it.
2. **Rests are compared raw with the beat, at a fixed margin** (a silence is a rest of at least 0.95 of a beat). On song 5's swell a one-beat rest sung at 0.9 falls under the margin, and 3 silences are lost. Long notes are compared as kinds, which absorb the drift; rests are not.

**Neither the return nor the pitch classes is touched by the drift.** Songs 4 and 7 keep their returns under every drift.

**What would mend it, to be tested as a separate script next:**
- the beat found over the recent notes only (a window), so it follows the drift;
- rests read as kinds, as lengths already are.

## Can the beat follow a drifting tempo? (25 Dec, night; OPEN_QUESTIONS 11): `the_beat_window.py` → `the_beat_window.txt`
Four ways of using the beat, on six songs under four tempi (steady, slowing, quickening, swell), are compared. Each cell is right ends of 24, and the total of ends revised:

| Beat | Right, of 24 | Fails | Revised (all) |
|---|---|---|---|
| Whole-song beat, one rigid grid (the_cut_after) | 21 | song 1 slowing; song 5 quickening and swell | 170 |
| Found afresh over the last 8 notes | 16 | song 2 at every tempo; songs 4 and 7 on a steady drift | 15 |
| Tracked: level from all notes, speed from the last 8 | 22 | song 1 slowing; song 2 swell | 235 |
| **Tracked, its level from the gaps between onsets** | **23** | **song 2 quickening** | 81 |

**What it says:**
- **The beat must be found at two scales.** Found afresh in a short window, its level wobbles (0.5, 1, 1.5, 3 beats), so length kinds stop matching and returns are lost. Found once against a rigid grid, its level doubles under a steady drift.
- **The mend that works keeps the level and the speed apart.**
  - The level is chosen by whether each gap between onsets is a whole number of beats. A gap is local, so drift cannot pile up against it.
  - The speed follows the recent notes: the median of each length against its kind's centre over the last 8.
  - Rests are read against that local beat as kinds.
- **That mends songs 1 and 5 under every drift,** keeps songs 4 and 7's returns, and keeps the steady-tempo ends.
- **Song 2 is still the hard case.** It has three length kinds, and its revisions run high (28 at a steady tempo), as its beat level is chosen while it is still uncertain between the half beat and the beat. It fails under quickening. The fault is in choosing the level early on a three-kind song, not in tracking the speed.
- **N = 8 is a reading, not sourced.**

**Bearing on the reading:**
- **My wrapper's find_beat is the rigid-grid kind.** If the instruments hold a drifting tempo, my system may fail there as songs 1 and 5 did here. That is on record now and reported under rule 22 if it shows.
- **The gap-level, tracked-speed beat** is the change I would put forward after 08:00 ET 27 Dec, with the revised return, as one gated system.

## The tracked beat under a singer's pitch error (25 Dec, night): `the_beat_window_sung.py` → `the_beat_window_sung.txt`
At a steady tempo, songs 1–7 were sung ±0 to ±50 cents off, ten singings each.
- **The tracked beat gives exactly the whole-song beat's results in every cell:** songs 1, 2, 5 and 6 hold 10/10 throughout, song 4 holds to ±30 then gives 7 and 3, and song 7 holds to ±30 then gives 8 and 4.
- **So the tracked beat mends the drift and costs nothing against pitch error,** as it should: the beat reads only lengths and onsets, and the pitch error touches only the classes.
- **The two mends are independent of each other.** For after the reading, the cut I would put forward is the_cut_after with the tracked beat.

## Song 2's early beat level, by hand (25 Dec, night)
The gap-level score is the share of gaps that are a whole number of P, times the home weight w(P) at 0.6 s. At 0.5 s a beat there are two candidates: the half beat (0.25 s, w = 0.45) and the beat (0.5 s, w = 0.98).

| Notes heard | Gaps so far | Half beat: fit × w | Beat: fit × w | Level chosen |
|---|---|---|---|---|
| 3–4 | all half beats | 1.00 × 0.45 = **0.45** | 0 | half beat |
| 5 | first one-beat gap | 0.45 | 0.25 × 0.98 = 0.24 | half beat |
| 6 | first two-beat gap | 0.45 | 0.39 | half beat |
| 8–12 | | 0.45 | 0.28 → 0.44 | half beat |
| 16 | | 0.45 | **0.45** (0.47 × 0.98) | **beat** |
| 27 (the end) | | 0.45 | 0.48 | beat |

**What it shows:**
- **The second length kind is not what is missing.** It arrives at note 5, and a third at note 6.
- **The half beat always fits every gap,** since every gap in song 2 is a whole number of half beats. So it scores its home weight, 0.45, throughout.
- **The beat fits only the gaps that are whole beats.** In song 2 that is about half of them. So its score climbs to just about 0.45 and stays there: **a near tie for the whole song.** It is 0.48 against 0.45 at the end, a margin of 0.03.
- **One more gap moves the beat's fit by about 1/n:** 0.04 at n = 26, more than the margin. So by the notes, **the level is never settled in song 2.** It is a tune that can honestly be heard with the beat or the half beat as its pulse.

**So waiting for a second kind is not the mend, and no new rule is wanted.** The one cause already says what to do, made exact:
- **commit to a level when the margin is more than one more gap could undo;**
- until then, the level is open.

In song 2 it stays open to the end. An open level is uncertainty the listener carries, and it belongs in the open load's uncertain-end time U, not in a forced choice. That is why the ends revise so often there: the cut keeps re-choosing a level the notes never settle.

**For after the reading:** the tracked beat should carry its level as open while the margin is under 1/n. While open, it should read "long" by both levels and count an end only where both agree. Not built now.
