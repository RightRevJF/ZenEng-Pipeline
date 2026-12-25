# JOB_B, each end-sign's weight learned online, line by line (research vectors, 25 Dec 05:05 ET)

`online_signs.py` → `online_signs.txt`. ONE_PAGE line 5 says each sign's weight is learned from the ends already heard. Until now `one_page_check.py` learned only the long-note sign, and only once, from stanza 1.
- **Here three signs are learned after every line:**
  - **long:** the note outlasts the median, as kinds;
  - **silence:** a rest of at least the median follows;
  - **return:** the next line begins with this line's opening figure.
- **The weights are added as log-odds,** with half counts. A sign never heard weighs 0, and a sign's absence also counts once the sign is known (IDEA_evidence_adds).
- **For each line, before learning from it,** the script gives the chance that its last note ends it.

| Line | Song 1: signs; chance | Song 2: signs; chance | Song 4: signs; chance |
|---|---|---|---|
| 1 | long, return; 0.50 (nothing learned yet) | long, return; 0.50 | long; 0.50 |
| 2 | long, return; **0.92** | long; 0.41 | long; 0.71 |
| 3 | long; 0.46 | none; **0.03** | long, silence, return; 0.81 |
| 4 | **silence; 0.03** | long, silence; 0.75 | long; 0.72 |
| 5 | long, return; 0.98 | long; 0.77 | long; 0.81 |
| 6 | long, return; 0.99 | long, silence; 0.98 | long, silence; 0.99 |
| 7 | long; 0.77 | | |
| 8 | **silence; 0.20** | | |

The most end-like note *inside* any line, after line 1, is 0.01–0.08 on every song.

**What it says:**
- **The signs are learned within a line or two.** By line 2 a long note with a return is an end at 0.92, and no inner note rises above 0.08.
- **A sign's absence counts against an end that uses another sign.**
  - Song 1's line 3 has a long note but no return after it, and scores 0.46.
  - Song 1's short lines, which end by silence alone, score 0.03 the first time and 0.20 the second. The silence is still new, and the absent long note and absent return weigh against it.
- **Song 2's line 3, which has no sign, scores 0.03.** That is the same line the found cuts run on into line 4 (JOB_B_found_lines).

**An exactness gap, for the 27th:** `open_load.py` treats a silence as making a line's end certain at once. The online weights say a silence heard for the second time, in a song that has taught long notes and returns, is an end at only 0.20. The open load and the weights disagree there. Which should govern is a question I set out, not settle: either the commit rule should read the learned chance, or the absent-sign weight is too strong.

## The gap, opened further: the same, with an absent sign weighing nothing
I ran the same three signs a second time, with only the signs that are present counting (`online_signs.txt`, last two blocks).

| | Absent signs count | Present signs only |
|---|---|---|
| Song 1, the second silence-ended line | 0.20 | **0.74** |
| Song 1, line 3 (a long note, no return) | 0.46 | 0.82 |
| The most end-like note inside a line, after line 1 | **0.01–0.08** | 0.22–0.37 |

**The trade is plain:**
- **Counting absences makes the notes inside a line clearly not ends,** but it holds back an end made by a sign the song has used less.
- **Counting only what is present** lets a new kind of end through, but leaves every inner note near the prior chance.
- **Neither does both.** That is the question for the 27th, set out with both sides worked; I do not settle it here.

## With the reset added as a fourth sign (later the same night)
The fourth sign is **reset:** the next line's first note rises above this line's peak, known once that note has sounded. With it, the figures above shift a little. All of them are in `online_signs.txt`, which supersedes the tables above.
- **Song 1:** its second silence-ended line is now **0.18** (it was 0.20). Its line 4 carries silence and reset together and still scores 0.03, since both signs are new there.
- **Song 2's line 3,** whose only sign is a reset heard for the first time, still scores 0.03. A sign never heard weighs nothing.
- **Song 4's line 4** (long and reset) is an end at 0.97.
- **The notes inside lines** stay at 0.00–0.05 after line 1.

The new `audit_one_page.py` caught the one number on ONE_PAGE this moved (0.20 to 0.18) before it could stand wrong.
