# Song 67, build 1 on the design route: the reading against the prediction (songwriting session, 10 Dec 2026)

`run67.py` on `luthier-v8-stage1` at 9df350b6's lib (`DESIGN_PAPER=1 DESIGN_DIRECTED=0 DESIGN_TURNS=0`, spec `line_ends` on, PYTHONHASHSEED 0). 1,000 made, 1,000 living, no deaths. The judge picked fp 4ea36f001aba (0.682). The record is `lyric67.design.song.json`; the prediction, `PREDICTION_checks.md` (d5fa24ed), was pushed before the run.

| Check | Predicted | Read | |
|---|---|---|---|
| LINE_END_HOLD | 0.40 to 0.60 | **0.130** | **missed: under the nines' 0.42** |
| STRESS_BEAT | 0.58 or more | 0.700 | met |
| RETURN_KEPT | 0.60 to 0.95 | 0.583 | missed, narrowly |
| PART_MOTION | 0.45 to 0.60 | 0.413 | missed |
| SUPPORT | 0.85 to 0.95 | 0.914 | met |
| DOWNBEAT_FIT, HELD_FIT (nets) | 0.60 or more | 0.922, 0.877 | met (not broken) |
| nines_parts_check | 6 of 6 | 6 of 6 | met |
| every "door" on C#4 | yes | yes (Chorus 1 lines 1 and 5, Chorus 3 lines 5 and 6) | met |
| the summit D4, once, on "opened" | yes | **F#4 (66), once** | **missed: above the bridge's cap (62) and the baritone's top (64)** |
| the tag's last "cor-" on A2 | yes | yes (45) | met |
| every note in 43 to 64 | yes | **no: 66 once (the summit)** | missed |
| D2: 24 ticks of silence before Chorus 1 line 1 and Bridge line 3 | yes | **18 and 12** | missed |

## Faults found, with where they are

1. **The summit raised past the voice (engine, `metre_engine.py`, lines 938 to 947, with `design_spec.hold_`).** The design pins "opened" to D4. `hold_` then pins the word's second syllable to the same D4. 749.286 asks for the summit to be strictly above every other note, finds the tie with its own held syllable, and raises it to the next chord tone above (F#4, 66), with no check against the section's cap or the voice's top. **Fix proposed:** leave the summit word's own syllables out of the maximum, and never raise past the section cap or the voice's top.
2. **Line ends are still not held with 899's table on.**
   - Last syllables in ticks: 3 ×6, 6 ×20, 9 ×1, 12 ×10, 18 ×7, 24 ×1, 36 ×1. So 26 of 46 lines end on an eighth or shorter.
   - Silence after a line: 6 ticks in 20 of 45 lines.
   - LINE_END_HOLD reads 0.130, against the nines' 0.42 to 0.61. By the maintainer's 11:45, this is the engine fault to fix next.
3. **No route entry for a voice silence before a line's first syllable (D2).** `silences[]` makes silences inside a line in whole bars only (`metre_engine.py` line 168 on). The two lines got 18 and 12 ticks, not 24.
4. **A reduced syllable leaps to the top for a sixteenth.** Chorus 1 line 5: "cor-al" goes 57 to 61, with the "-al" 3 ticks long. That is the reduced vowel the mouth tests flagged, put on the line's top note and cut short.
5. **The record carries no key.** `build_checks.py` and `oh_measures` need `--key A` by hand. The route should write `rec["key"]`.

## Mine: faults in my design, mended in design 2 before any rebuild

- **The verse guitar out-plays the chorus strum.** The verse figure is 8 eighths a bar (7.6 attacks) against the chorus strum's 6 (5.5 to 5.9). Rule 3 passed only on the bass and piano entering. The verse figure goes to quarter steps (4 a bar), so the strum lifts.
- **"I-85" is sung as "I".** The lexicon dropped the number: Verse 1 line 7 has 4 notes for 7 syllables. The sung text becomes "on I eighty-five at night": the writer's words, spelled as sung.
- **The piano's answers seldom fire** (0.1 to 0.2 a bar in the verses). The answer job needs three eighths free before the next line, and the lines leave 6 ticks (fault 2). Mending the line ends mends this too.

The song is not delivered from this build. Nothing has gone to the writer but this reading.
