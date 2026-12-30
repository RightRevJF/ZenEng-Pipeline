# Does custom's surprise wear off when a tune is known by heart? (deep reading, READING_what_makes_him_come_back, sections 3 and 7)

*Test songs, 30 Dec 2026. Written and committed before any line is drawn. No window can run it, and it is not for the writer.*

## 1. The question
- Deep reading: a hearer foretells from two books. One is this song, learnt by heart. The other is custom, all the music he has heard.
- **The claim under test:** custom's surprise does not wear off. Printed with chords, in a laboratory, over twelve hearings (Guo and Koelsch 2016; Justus and Bharucha 2001; Tillmann and Bigand 2010).
- **The trial asks no one's taste.** Only how quickly a plain question about the last note is answered.

## 2. The lines
- **Four lines:** the first four of A40's B lines (dear 7) that end on home (0). Drawn by draw_custom_surprise.py. Its output is kept in draw_custom_surprise.out.txt.
- **Each has two endings:**
  - *home:* as drawn;
  - *odd:* the last note raised a semitone, to the flat second, a note outside the key. It is still the lowest note of the line, so the line keeps dear 7.
- **Sung as in RULE_told_first section 2,** with one change: the last note is sung on *la* or on *lu*, at random.

## 3. Who, and in what order
- **Who:** at least 40 adults, told nothing about the study.
- **Each person learns all four lines:** two with the home ending and two with the odd ending.
  - Which two get which ending is set at random, so every line is learnt both ways across the people.
- **Before learning,** a first set of trials: each line heard with each ending, eight times in all, in a changed order.
- **Learning:**
  - each line is heard and sung back until two sing-backs in a row are right, judged as in RULE_told_first section 4;
  - then it is heard again until the person has heard it twelve times in all.
  - It is learnt only with its own ending.
- **After learning,** a second set of trials: each line heard only with **its learnt ending**, ten times each, in a changed order.

## 4. The quick question
- On every trial: *was the last note sung on "la" or "lu"?* One key for each.
- Half the people, chosen at random, have the keys the other way round (as in the 00:09 amendment to the other rules).
- **Measured:** the time from the start of the last note to the key. Only right answers count. Trials slower than 2 seconds, or faster than 0.15, are dropped, and their number is reported.

## 5. Forecast (deep reading's section 3), written now
- **Per person, after learning:** g = (median time on lines learnt with the odd ending) − (median time on lines learnt with the home ending).
- **Forecast:** g > 0, read by a one-sided signed-rank test at 0.05. Even when the odd ending is known by heart, custom still finds it odd.
- **Forbidden to the claim:** g ≤ 0, or no difference. Then custom's surprise wore off with learning, and deep reading's section 3 is wrong for tunes, as its section 7 says.
- **Also reported, not staked:**
  - the gap before learning, g₀ (odd minus home, on the same lines);
  - the ratio g / g₀.
  - If g > 0 but g / g₀ < ½, the result is to be said as "worn off in part", and not as "does not wear off".

## 6. What I could not rule out, said now
- **Twelve hearings is not three hundred.** A song played most is heard over 300 times (deep reading section 2). This trial reaches only what print reached.
- **The odd note is out of the key, which is a strong break of custom.** A milder one, such as a note of the key that is seldom the last, may wear off where this does not. A second rule would need its own forecast first.
- **The odd line also ends a semitone higher.** By A43 (vii) a higher end may be heard as gladder. That does not touch the speed of a la-or-lu answer, as far as I know, but it is said.
