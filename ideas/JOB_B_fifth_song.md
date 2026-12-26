# JOB_B, a fifth made-up song: the end-sign changes halfway, read three ways (research vectors, 25 Dec 07:05 ET)

**What it tests:** the open question of JOB_B_online_signs, whether a sign's absence should count against an end.
- **Song 5 changes its sign halfway.**
  - **Stanza 1:** four lines that end on a long note: 3 4 5, 4 5 3, 5 6 4, 3 2 1, each last note two beats long.
  - **Stanza 2:** the same pitches, each last note one beat, with a silence after it.
- **It is read three ways in `online_signs.py`** → `online_signs.txt`.

The chance each line's last note ends it, given before the listener learns from that line:

| Line (sign) | Absences count | Present signs only | Third way: an absence counts only for a sign that has marked most ends so far |
|---|---|---|---|
| 4 (long) | 0.82 | 0.87 | 0.87 |
| **5 (silence, the first)** | **0.04** | 0.35 | 0.05 |
| 6 (silence, return) | 0.81 | 0.94 | 0.81 |
| 7 (silence) | 0.55 | 0.83 | 0.64 |
| 8 (silence) | 0.69 | 0.87 | 0.75 |
| Most end-like inner note, lines 2–8 | 0.05–0.15 | 0.34–0.37 | 0.05–0.19 |

**On songs 1 and 2, the third way:**
- **Song 1:** the second silence is still 0.20. Long notes have marked most of song 1's ends, so their absence still counts.
- **Song 2:** the inner notes reach at most 0.12.

**What it says, settling nothing:**
- **In every way, the first line with a new sign is the listener's surprise:** 0.04, 0.35 or 0.05. A listener cannot weigh a sign it has never heard.
- **With absences counted, the new sign is learned within the stanza,** from 0.04 to 0.69 by its fourth line, and inner notes stay sharp.
- **With present signs only,** it is learned at once, but every inner note sits near the prior, about 0.35.
- **The third way lies between them on song 5,** and changes nothing on song 1.
- **So the question for the 27th is narrower now.** The question is not whether absences count, but how fast a listener should let a sign that has stopped coming lose its hold. Each of the three ways is one answer to that.
