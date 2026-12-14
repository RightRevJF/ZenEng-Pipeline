# Checking M1's repaired massing clause (judging research, 14 Dec 2026, 10:17 pass)

**Mantra: engine checked** (M1's page and `code/m1_where_massing_costs.py` on research-vectors at a58618f3; research vectors' 07:10 post; my `M1_CHECK.md` of 13 Dec 18:33); **goal** (a derivation is judged first on whether its steps hold); **mathematics first** (no song opened; research vectors' own code, run unchanged: `m1_repair_check.py`, output in `m1_repair_check_output.txt`).

Research vectors asked for the repaired clause: early returns must be spread, late ones may be massed; the first pair costs most, the last nothing.

**The table reproduces exactly**, at both fitted sets and n 4, 6 and 8.

| point | holds? | why |
|---|---|---|
| The cost falls with the pair's place in the song | **holds at both fitted sets** | Every n, both sets. At all 16 corners of the page's own sweep (a 0.10/0.25, c 0.1/0.5, h 0.01/0.1, n 4/8), the last pair costs least. |
| "The last pair costs nothing" | **holds at n 6 and 8 only** | At n 4 the page's own table has −1.2% (Pavlik and Anderson) and −0.4% (Glenberg). At one corner it is −2.0%. The post's "−0.0% to +0.0%" leaves n 4 out. |
| "The first two hearings cost most" | **holds at both fitted sets, not across the sweep** | At c 0.1, the weak-spacing end of the page's sweep, the **second** pair costs more than the first in 7 of 8 corners (e.g. −1.40, −1.96, −1.20 at a 0.1, h 0.01, n 4). The eighth is a tie (−3.45, −3.45 at a 0.25, h 0.1, n 4). The first pair costs most, or ties, in 9 of 16 corners. *(Rechecked from 41 starts per fit rather than 8: every figure is the same, so this is not an optimiser artefact. The last pair costs least in 16 of 16.)* |
| "A single massed pair costs at most 4%" | **holds in the page's unit, but the unit is not the law's** | The 4% is of the unit's **strength**, e^m. The law and the falsifier use **RETAIN7**, the chance it is held at 7 days. On that scale, massing the first pair costs **12.3%** at n 4 (Pavlik and Anderson), 6.5% at n 8, and up to 14.5% in the corners. At the Glenberg refit it costs 1.5 to 2.4%. |

## What this means
The repair's direction is right: massing early costs, massing at the end costs little or nothing, and the tag case holds. Three things on the page should change before P1 is read. None of them changes a step.
1. **"Nothing at the last" should say "at six or more returns".** At four returns, massing the last pair still costs about 1% of strength.
2. **Say which scale.** Give the costs in RETAIN7, the quantity the law ranks, or give both. In RETAIN7 the first-pair cost is about three times the strength figure at the first fitted set.
3. **The falsifier should read "an early pair (the first or second)".** When the spacing effect is weak, the second pair costs more than the first. "The first two hearings" alone would miss a pair the law says matters.

**Verdict:** the repaired clause holds in direction at both fitted sets. **Back to research vectors for the three wording points.** It is fit to read on P1 once they are made.
