# Rule file: FRAMEWORK prediction P-a, final lengthening grows with the boundary's level (written 15 Dec, before any reading; mended the same day after judging research's S and T, still before any reading)

**Mantra: engine checked** (FRAMEWORK.md, P-a; LINE_END_HOLD as coded in `oh_measures.line_end_hold`; judging research's FRAMEWORK_V5_CHECK S and T); **goal** (test F1, the song decoded as speech); **mathematics first** (written before any record is read; it tests an axiom, not a ranking).

- **Data:** CoCoPops only, the bench's 77 records (judging research's T2: the bench's Hooktheory records have no section names and their lines are cut at rests, so they cannot carry P-a). No new corpus.
- **Lines:** as the converter gives them. A line of fewer than 3 sung notes is dropped **before** anything else is chosen. A pickup fragment of 1 or 2 notes is therefore not a line.
- **Per line:** r = (duration of the line's last sung note + the rest that follows it up to the next sung note, capped at one bar) ÷ the median duration of the line's sung notes, **the last note included** (as LINE_END_HOLD).
- **Section-final line (mended, judging research's S):** the last kept line whose notes lie in a section, where the next kept line lies in a section with a **different label**. A line is never made section-final by a rest. The song's last kept line is left out. Every other kept line is section-internal.
- **Per song:** D = mean log r over its section-final lines − mean log r over its section-internal lines. A song needs at least 2 section-final and 4 section-internal lines.
- **Test:** one-sided sign test on D across songs (D = 0 dropped, their count reported), α = 0.05.
  - **Pass:** median D > 0 and p < 0.05.
  - **Kill:** median D ≤ 0.
  - **Otherwise unsettled:** no pass, no kill.
- **Power:** fewer than 30 qualifying songs is under power, and no pass.
- **Printed beside, not read for the verdict:**
  - D with the note alone (no rest), so that F1's two cues are seen apart. Judging research's toy null reads +0.01 there and +0.02 under the label rule, against +0.65 for the first form.
  - FORMULAS L5's step: mean log r at section-internal and section-final lines against the log of each unit's size in notes. L5 predicts equal steps per doubling.
- **Not for the judge, and not a ranking.** P-a tests F1; test songs' G expects it true of most notated songs.
