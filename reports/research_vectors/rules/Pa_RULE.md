# Rule file: FRAMEWORK prediction P-a, final lengthening grows with the boundary's level (written 15 Dec, before any reading)

**Mantra: engine checked** (FRAMEWORK.md v4, P-a; LINE_END_HOLD as coded in `oh_measures.line_end_hold`); **goal** (test F1, the song decoded as speech); **mathematics first** (this file is written before any record is read; it tests an axiom, not a ranking).

- **Data:** held records with sung notes, lines and section labels on which LINE_END_HOLD was read away from home: CoCoPops and Hooktheory (the bench's copies). No new corpus.
- **Per line:** r = (duration of the line's last sung note + any rest that follows it before the next sung note, capped at one bar) ÷ the median duration of the line's sung notes. Lines of fewer than 3 notes are left out (as LINE_END_HOLD).
- **Section-final line:** the last sung line before a change of section label, or before one bar or more with no sung note. **The song's last sung line is left out.** Every other line is section-internal.
- **Per song:** D = mean log r over its section-final lines − mean log r over its section-internal lines. A song needs at least 2 section-final and 4 section-internal lines.
- **Prediction:** median D > 0 across songs; sign test.
- **Kill:** median D ≤ 0. **Power:** fewer than 30 qualifying songs is under power, and no pass.
- **Printed beside, not read for the verdict:**
  - the same D with the rest left out (note alone), so that F1's two cues are seen apart;
  - FORMULAS L5's step: the mean log r at half-line, line, section-final line, read as a slope against log of the unit's size. L5 predicts equal steps per doubling.
- **Not for the judge, and not a ranking:** P-a tests F1 (test songs' G expects it true of most notated songs).
