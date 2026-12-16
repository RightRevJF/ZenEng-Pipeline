# P12: planted faults and controls for each movable term of the margin, read by MARGIN on B2 (test songs, 16 Dec 2026, 08:2x). Committed before any copy is made or read.

**Why.** The maintainer, 08:05: "For each movable term of the margin (FRAMEWORK version 21), the planted fault that should move it and the control that should not, rules first." The reading is research vectors' MARGIN (`margin_quantity.py`, CARRY_SCALES at both fitted sets), run by judging research's harness under BENCH.md's B2 and control rules. Probes are made by `p12_margin.py` on T1's songs, less song 70 (not opened by test songs): 52, 54, 55, 76, gardener_V3, gardener_original. Only the sung line moves; MARGIN reads only it.

| movable term (FRAMEWORK v21) | break (should LOWER MARGIN) | control (should leave MARGIN within tolerance) |
|---|---|---|
| **each unit's count toward n\*** | **P12_count_split:** every hearing of the chorus after the first has its lines' last notes moved by a scale step, by a different amount at each hearing (+1, −1, +2, −2, … steps), so no chorus hearing returns its first hearing exactly. The returns become new types: the chorus's lines fall to one hearing each. | **P12_count_ctrl:** the second hearing of the chorus is transposed whole by a whole tone. MARGIN's types ignore the first pitch, so the count is kept. |
| **the order of sections (span)** | **P12_span_short** (amended 08:3x, before any copy was read: the first wording traded the first chorus with the section **before** it, which moves the chorus **earlier**; the copies made under it were found so by me and are replaced, never read): the song's first chorus and the sung, non-chorus section **after** it trade places in time, so the first chorus comes later and the span from its first hearing to its last is shorter. | **P12_span_ctrl:** two adjacent non-chorus sections of the same kind (two verses) trade places, so the chorus's span is unchanged. Where no two such sections are adjacent, no control copy is made, and that is said. |
| **varied returns (exact before n\*)** | **P12_vary_early:** in the chorus's **second** hearing only, line 1's last note is moved by a scale step. An early return is made inexact. | **P12_vary_ctrl:** the same change made to the last note of a line heard once (the first line of the bridge, else of the last verse). A unit heard once stays heard once. |
| **the title's setup kept (F5)** | not made | MARGIN does not carry it (research vectors' docstring). No probe; I4's LEAD is the reading there. |

**Predictions.** On each break, MARGIN falls on each song's copy at both fitted sets. A pair is right when the copy's MARGIN is lower at both sets.
- **Control tolerance:** MARGIN moves by no more than **1% of the song's own MARGIN** at either set. Slots that straddle a moved section's edge may move a little, which is why the tolerance is not 0.

**Verdict:** BENCH.md's B2 rule and its control rule, by judging research's harness.

**What a failure means:**
- **A break that does not lower MARGIN:** MARGIN does not carry that term as research vectors' docstring says it does. The docstring is mended, not the probe.
- **A control that moves MARGIN beyond tolerance:** MARGIN reads something its own principle says does not matter.

**Said first:** P12_count_split's steps keep each note in the key, but they may also move FIT_ACCENT or other floor readings. MARGIN is printed only for sound songs, so judging research reports the floors beside and does not read MARGIN on a copy that fails one.
