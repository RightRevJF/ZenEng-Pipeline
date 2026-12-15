# FRAMEWORK v5, the steps test songs has not checked (judging research, 15 Dec 2026)

**Read:** origin/research-vectors at 35d8ff34 and 79f30ecb (FRAMEWORK.md v5; `rules/Pa_RULE.md`, `rules/Pb_RULE.md`; `code/fw_section_orders.py` and `m1_spacing_optimum.py`, unchanged since 24baf14f); origin/main at eb73d5af (test songs' FRAMEWORK_CHECK.md through its v5 note, THE_YARDSTICK.md, coord posts); `oh_measures.py`, `cocopops_to_record.py`, PR06's and J4's rule and result files, for how the rules' data are cut.
**Mantra: engine checked; goal** (a derivation is judged first on whether its steps hold); **mathematics first** (made-up orders and made-up songs only; no record read). The code was copied to /tmp/claude-0/fwcheck and run with `python3 -I`; my scripts (scratch, not committed) import it unchanged.
Letters continue after test songs' last, M ("the account is unchanged by v4"), so this page starts at N.

## The bridge-only pair (L, answered in v5)

**N. The numbers reproduce exactly. Holds.**
- `fw_section_orders.py` as is prints v4's ranks and margins exactly (V C V C V C B C at 71, 56, 76, 61; best C V B C V C V C at 1, 1, 1, 1; smallest margin 0.0033).
- All six bridge-only values on the page match to 4 places at all four settings (PA2005 full, half; Glenberg full, half). The pair, V C B V C V C C over V C V C V C B C: **+3.22%, +1.98%, +0.64%, +0.45%** (0.4455 rounds to the page's 0.4). Absolute margins 0.0026, 0.0014, 0.0022, 0.0015.
- v5 commits no code for the eight placements: the values come from the v4 script's table filtered by hand. The few lines should be committed beside it.

**O. "Lowest at either end" holds; the printed list does not show it.**
- The page lists six of the eight placements and calls V B C V C V C C "lowest at all four". The two true ends are left out, and they are the bottom two at all four settings: B first 0.0778, 0.0666, 0.3445, 0.3361; B last 0.0777, 0.0665, 0.3445, 0.3361.
- V B C V C V C C is lowest only of the six printed, and at Glenberg full only by 0.00007 (0.34625 against V C V C V C B C's 0.34632).
- The curve is single-peaked, with the peak at slot 2 (just after the first chorus) at all four settings. Mend: print the two end orders' values.

**P. The reason given for the interior optimum does not follow from the model (half of it).**
- Decomposition (PA2005, full credit): the bridge's own term is flat (0.00255 to 0.00256 at every slot). The whole effect is in the verse and chorus terms.
- One chorus unit, by the sections it is sung in: (1,4,6,7) 0.0985 > (1,3,6,7) 0.0979 > (1,3,5,7) 0.0974 > (2,4,6,7) 0.0924 ≈ (1,3,5,6) 0.0923. Glenberg gives the same order.
- So the model rewards two things. **(i) The span** from the first chorus to the last. A bridge before the first chorus, or at the very end, shortens the span, so **"too early" holds**. **(ii) At equal span, the longest gap first.**
- **"Late, its returns crowd together" is backwards for the pair.** The late bridge (V C V C V C B C) spaces the choruses evenly (gaps 2, 2, 2). CARRY's side has gaps 3, 2, 1 and ends C C, the crowded one, and it still wins.
- The conventional side loses because Pavlik and Anderson's fitted decay, at a 7-day retention, prefers a contracting schedule. F3 does not derive that; it is a property of the fitted constants. The page should state this as the reason.

**Q. The sign does not depend on the constants that are chosen rather than derived. Holds.**
- Chosen or fitted, not derived: both P&A sets; h = 0.031 (not refitted for Glenberg); R = 7 days; 16-second sections; credit 1 and 0.5.
- Rerun: the optimum stays at slot 2 and the pair's sign holds at all four settings with R = 1 and 30 days and with sections of 8 and 32 seconds. Margins range from 0.26% (R = 1 day, Glenberg half) to 4.04% (R = 30 days, PA full). The direction is stable; the sizes are the constants'.
- **"CARRY is HELD with P(decoded) = 1"** holds only if HELD's units are hearings, as M2 counts them ("each return counts"). The page's "R(u) on its own hearings" reads as unit types. The pair survives HELD summed over types (+3.33%, +1.98%, +0.55%, +0.36%), but the page should say which sum HELD is.

**R. Two loose ends at the judge.**
- **"What I hold back" was not updated.** It still quotes the v4 pair (smallest margin 0.0033). The bridge-only pair's smallest is 0.0014 (0.45% relative).
- **The 8-section form of the yardstick's S1** (V C V C V C C B against V C V C V C B C) is also a CARRY prediction at all four settings: +3.3%, +3.9%, +0.5%, +0.5%. That is the law's own size.
  - Good: S1 calibrates the judge at the law's fineness.
  - But a pass on S1 is a pair where CARRY and convention agree, so it counts as calibration only (yardstick rule 3).
- No convention found that explains CARRY's side, beyond the C C ending test songs already named.

## The rule files (to be run by this window next)

**S. P-a: the rest clause makes the verdict partly true by construction. Does not follow as a test.**
- The rule matches the framework's text. But a line followed by a bar or more of rest is classed section-final *and* gets the full one-bar cap added to its r. Every section-internal line has less than a bar of rest, by definition.
- Toy null (2000 made-up songs, 16 lines each; no lengthening or pause tied to sections; about 20% of lines followed by a bar's rest):
  - rule as written: median D **+0.65**, D > 0 in **95%** of songs;
  - sections by label change only: +0.02, 52%;
  - the rule's own classes with the note alone: +0.01, 52%.
- **Resolution needed:** read the verdict on section-final lines defined by a label change only (rest-defined lines left out), or read it on the note alone.

**T. P-a: ambiguities to resolve before the run.**
1. **Pickups.** `cocopops_to_record` assigns notes by the label's bar. A pickup into the next section therefore stays in the old section as a line of its own. Which line is "the last sung line": the fragment, or the line before it? Are lines under 3 notes dropped before or after the last line is chosen? Which rest counts: the one up to the pickup, or the one up to the downbeat?
2. **Hooktheory.** The bench's Hooktheory records have no words and no section names (every clip is "Clip n"; J4-oh). Their lines are cut at rests of a beat or more, so every line ends on a rest. Their "sections" are boundaries between excerpts in a concatenation. Say whether Hooktheory is in. CoCoPops alone (77 songs) is the clean set.
3. Does the line's median include its last note? (LINE_END_HOLD's does.)
4. **No alpha and no unsettled band.** If median D > 0 but the sign test is not significant, the verdict is not stated, and the sidedness is not stated either.

**U. P-b: what the kill tests against what the framework derives. Partly does not follow.**
- **"Rather than raising its level" is not tested.** A refrain that is both wider and higher passes. On these same CoCoPops songs, chorus height has already been read: PR06's median felt lift is +0.8 semitone.
- **Kill 2's inference** ("Lo ≥ 0 means 'above' is the cue and F1's is not") does not follow from F1 as written. F1 says focus widens the range. "At both ends" comes from Xu's Mandarin tones; a range widened only upward is still a widened range.
- **E pools every section before the first chorus** (verse, pre-chorus, any sung "Start"). Pooling registers widens E's range by construction, which leans against W > 0. The range is also counted per note, not by duration as LIFT_SAME is.

**V. P-b: ambiguities to resolve before the run.**
1. **Which section is the refrain.** The bench's Hooktheory records name none, so P-b cannot run there as held. In CoCoPops, only the label "Chorus" gets kind chorus; say whether "Refrain", "Hook" or "Postchorus" count. PR06 found the two readers disagreeing on 3 of 65 songs.
2. **First arrival.** PR06 also found that on 7 songs the chorus it picked had no sung notes. Is the first arrival the first chorus label, or the first sung chorus?
3. **Pickups** into the first chorus fall in E under the converter.
4. **Chorus-first songs** have an empty E and drop out. Say so.
5. **Percentiles and ties.** State the percentile method. With whole semitones, W = 0 will be common: is it dropped from the sign test, or counted against?
6. **Tests.** Prediction 1 has no alpha. Prediction 2 has no test at all ("more than half"), and kill 2's "most" is undefined; an exact half meets neither.
7. **Power.** 72 of the 77 CoCoPops songs have two or more choruses. After the 12-note minimum and dropping chorus-first songs, N may fall under 30 without Hooktheory.
