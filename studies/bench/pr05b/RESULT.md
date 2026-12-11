# PR05b through the bench: killed by its own repeat probe (result; judging research, 11 Dec 2026)

**Mantra: engine checked** (Part IV-B; Window 99; 11.23's repeat discount; PR05 and the maintainer's forward form; PR05b's page and code at research-vectors 3e64ee1c; CONSTANTS.md at dd607e55); **goal** (know from the notes alone that the music works: does the proper form of learning progress see repetition and noise for what they are?); **mathematics first** (rule `PREDICTION.md` at 5e916d28; code `pr05b.py`, `pr05b_w01.py` at 7f3c6314, with research vectors' `pr05b_pir.py` read unchanged, blob 2e2c60ca; `bench2.py` unchanged; worktree at the pin b89fa0af; one run each: `result.json` here at w_inf 0.3, of record, and `../pr05b_w01/result.json` at 0.1, reported).

## Predicted and came out

| check | predicted | w_inf 0.3 (of record) | w_inf 0.1 (reported) | verdict by the rule |
|---|---|---|---|---|
| **B2 LATE, P05_repeat s1, s2** | passes, about 0.85 | **0.50** (7 of 14); **3 of 7 songs tell** (54, 55, 70) | 0.43; 3 of 7 | **out** |
| **B2 LP, P05_shuffle s1, s2** | passes, about 0.75 | **0.43** (6 of 14); **3 of 7 tell** (52, 54, 55) | 0.43; 3 of 7 | **out** |
| control, P05_tempo_ctrl (tol 0.01 bit) | moves on none | 0 of 7 (largest 0.0024) | 0 of 7 (largest 0.0041) | met |
| **the page's kill rule** (repeat telling on fewer than 6 of 7 at both w_inf, or the control moving) | not killed | repeat 3 of 7 | repeat 3 of 7 | **killed** |
| B1, LP at P1's places | 5 to 7 of 11 | **2 of 11** (right on 3 and 18); the writer's 6: **0**; the session's 3: 2 | 2 of 11; 0 | **out** |
| B4, the rated seven (LP) | fails (a guess) | fails: song 52 costs more than 76; **10 of 12 relations hold** | fails; 9 of 12 | **fails** |

## In plain words

**PR05b is killed by the test its own page set.** Repeat a song's first sixteen bars to its end and, on four of seven songs, the information each note gives about the next goes **up** in the last third, not down; shuffle the pitches inside bars and on four songs it goes up again. Changing the tempo by 10% does not move it (the control holds). On P1's places it is wrong 9 times in 11, including every one of the writer's own six.

The page's property checks on made-up sequences were right (zero for noise, falling for a cell repeated). On songs, something else decides. **Seen after the run, and so a description, not a test:** the order weights in the averaging do not stay mixed. Each order's evidence is summed over hundreds of notes, so within a quarter of a song one order holds the whole weight (V3 at w_inf 0.3: order 0 holds 1.00 of the weight from the middle on; song 54: order 1 holds 1.00; song 76: orders 2 and 3). When order 0 wins, the prediction cannot depend on the note just heard, and IPI is zero by construction: V3's last third reads exactly 0. So the reading on a song is mostly **which order won the evidence race**, and a probe moves it by tipping that race, not by changing what there is to learn. The two production songs in 4/4 (54, 55) read the highest progress and tell on both probes; the 6/8 and 3/4 songs and both Gardeners do not.

B4's 10 of 12 relations is the most any reading has held, but by the bench's rule it fails (song 52 reads below song 76), and the ordering follows the order-race split above (54 and 55 high, V3 at zero), which is confounded with metre and with how the songs were made. It is not evidence for the form.

## How firm, and what it cannot say

B2 is seven songs at two strengths of two probes, run at both memory floors with the same outcome: as firm as the bench's seven songs allow, and the page's own kill line was written before the run. What is killed is this form with these settings (orders 0 to 3, 125 symbols, the Dirichlet prior of one pseudo-event a row, evidence summed under the memory weights), not the idea that the pleasure of a song follows what it teaches. The order-race description above was read from three songs after the outcome; it is offered to research vectors as a place to look, not as a finding. P1's records carry no tempo except song 60's and read at the rule's 120 a minute, both sides alike.
