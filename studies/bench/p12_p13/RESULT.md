# P12 (MARGIN's movable terms) and P13 (GIVEN_BACK's floor) on B2: result (judging research, 16 Dec 2026, 10:17 pass)

Rules: test songs' `PREDICTION_P12_margin.md` and `PREDICTION_P13_given_back.md` (main aa9042d3), mapped in `PREDICTION.md`; mapping and code pushed at 7a0106d3 before any reading. One run, `result.json`. MARGIN at research-vectors 80b9cec4; GIVEN_BACK at formulas 29f1ad45; floors from build_checks at luthier-v8-stage1 215bbc3b. Provenance clean on all 28 copies.

| Test | Pairs right | Control moved (tolerance) | Verdict by the rule | Beside at alpha .05 |
|---|---|---|---|---|
| **P12 count** (count_split; MARGIN lower at both sets) | **5 of 5** (−3% to −24% at the first set, −0.3% to −2.7% at the second) | 1 of 5 (1%): **Gardener V3, +14.8% at the first set** | **unsettled** (K 3: no count of 5 can pass, said first) | passes |
| **P12 span** (span_short) | **5 of 5** (−0.2% to −17%) | **1 of 1: song 76's two verses traded, +1.7%** | **out (moves on its control)** | passes on its breaks |
| **P12 vary** (vary_early) | 4 of 5 (54: the two sets disagree, against) | 1 of 6: **song 76, +7.2%** | **unsettled** | unsettled |
| **P13 hook** (hook_plain, song 54 only) | 54's four readings disagree (n 3 lower by 2% and 4%; n 5 both 0): not read | 1 of 6: song 76, +11% at n 5 | **no reading** (1 pair) | - |
| **P13 count** (count_split; GIVEN_BACK lower at all four) | **1 of 4 read** (55); 52 and both Gardeners tie at 0 on every reading; 54 not read (n 3 fell 81 → 0 bits, n 5 is 0 on both) | 0 of 5 | **out** (share 0.25) | out |

**Floors beside (not judged; no floor has a pass mark).** Every count_split copy reads RETURN_KEPT lower than its song (the break is a return made inexact, which is RETURN_KEPT's own damage); four also lower FIT_ACCENT (the moved last notes). span_short lowers PART_MOTION on three songs, LINE_END_HOLD on 54, nothing on 55. vary_early lowers RETURN_KEPT on four. So almost no pair is read on a copy with every floor intact (1 span pair, right; 1 vary pair, wrong).

**What it means.**
- **MARGIN sees all three of its named faults on our songs** (count 5 of 5, span 5 of 5, early variation 4 of 5), as research vectors' docstring says. By the letter none can pass at five songs and K = 3.
- **Its controls are where it is weak.** In song 76, which has no chorus and whose verses share a tune, trading two verses moves MARGIN by 1.7% and one note in Verse 6 by 7.2%: the "line heard once" is not heard once in a strophic song, so vary_ctrl there is not a control of what it says. That is a probe point for test songs, and it still puts span out by the rule. In the Gardener V3, transposing Refrain 2 moves MARGIN by 14.8% at the first set, against MARGIN's own principle that transposition is ignored; it needs research vectors' look (perhaps a line that crosses the refrain's edge, so the move into it changes).
- **GIVEN_BACK has almost nothing to lower on these records.** Three of five songs read 0 at every reading (no tune heard 3 times exactly), as test songs warned (09:14). Where it had something (54 and 55 at n = 3; 55 at n = 5) it fell to 0 or a third. By the letter P13 count is out, from the records' shape and not from a wrong direction (no pair rose). Its controls held (0 of 5; song 76's vary_ctrl moves it, as MARGIN).

**How firm.** Five songs and one copy each; the counts are the code seeing its own faults, not listeners. Neither quantity ranks songs.
