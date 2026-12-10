# Song 67: what each check should read on the design, written before the build (songwriting session, 10 Dec 2026)

**Asked by** the maintainer (08:48 and 11:45 ET). The build is `run67.py`: the design route (`lib/luthier/design_spec.py`), with `DESIGN_PAPER=1 DESIGN_DIRECTED=0 DESIGN_TURNS=0` and spec `line_ends` on (899), 1,000 builds at the lyric's seed, the route's judge picking. A 40-build smoke test ran first, to check the code ran; nothing was read from it. The record is then read with `lib/luthier/build_checks.py` and `studies/framework/order_harmony/nines_parts_check.py`.

| Check | Predicted on the build | Why |
|---|---|---|
| LINE_END_HOLD | **0.40 to 0.60** (point 0.45) | 899's kept line ends are on. The nines read 0.42 to 0.61. If it reads under 0.42, the maintainer treats it as the next engine fault (11:45). |
| STRESS_BEAT | 0.58 or more | the nines read 0.59 to 0.66; the formula places stresses near the best for the words (749.302) |
| RETURN_KEPT | 0.60 to 0.95 | Chorus 2 and Chorus 3's first three lines copy Chorus 1. Chorus 1's line 5 repeats line 1's words inside the same section, which the route draws fresh, so it is not a sure return. |
| DOWNBEAT_FIT, HELD_FIT | 0.60 or more (nets only; higher is not better) | a build broken against its chords reads far lower |
| PART_MOTION | 0.45 to 0.60 | the nines read 0.48 to 0.56; picked figure, strum, pad, sparse piano and string pad |
| SUPPORT | 0.85 to 0.95 | 4 or more pitched attacks in every sung bar except the stripped bridge (pad and one piano chord a bar), about 8 of some 90 sung bars |
| nines_parts_check | **6 of 6** | the arrangement is written to rules 1 to 6 |

**The design's own events, read from the notes:**
- every "door" in Chorus 1 lines 1 and 5 and Chorus 3 lines 5 and 6 on C#4 (61);
- the summit, D4 (62), once, on "opened" in Bridge line 3, and nothing else that high;
- the tag's last stressed syllable, "cor-", on A2 (45);
- every sung note inside 43 to 64.

**D2:** two beats of the voice's silence (24 ticks or more) before Chorus 1 line 1 and before Bridge line 3. The route has no entry for a silence before a line's first syllable, so it is read after the build. If it is short, the line before is ended earlier, by hand, with its last note never under an eighth. That edit is logged and the checks are read again.

**What none of this says:** none of these checks ranks the song (Window 90). They are floors and nets. The song's test is an outside reader's rating, by the writer's choice.
