# Song 79, "The Island Church", build 1: predicted before the build (15 Dec 2026, 14:35 ET; stage1 fae179e05)

**Mantra.**
- **Engine checked:** design_spec.py at fae179e05 (summit pin, aimed pins with hold_, `fresh` 749.316, `line_ends` 749.319); parts.py's figure, chord_on_beats, root_held and answer jobs; build_checks.py's floors with FIT_NO_PITCH, FIT_ACCENT and LIFT_SAME printed beside them; test songs' NINES_PARTS_no_chorus.md.
- **Goal:** the writer's six design answers (all A), met by the engine's own route.
- **Mathematics first:** every row below is written before the 1,000 run is read. A 40-build smoke was run only to see that the route lives (39 living, 1 death at the summit gate). Its one reading that bears on the musts is stated as a risk below, not hidden.

**The run:** `DESIGN_PAPER=1 DESIGN_DIRECTED=0 DESIGN_TURNS=0 PYTHONHASHSEED=0 python3 run79.py <stage1 lib/luthier> lyric79.design1.song.json 1000`.

## The design's musts

| must | predicted |
|---|---|
| summit "bell" on D5 (74), alone above every other note, Verse 5 line 8 | yes |
| **"bell" held** (design 1: "high and held") | **at risk.** No design field holds a mid-line word; only `line_ends` holds a line's last note. The smoke's pick gave "bell" an eighth. Predicted: missed, unless the judge's pick happens to lengthen it. If missed, it is a design-route gap, asked of the maintainer, not mended by hand. |
| "toll", the song's last word, on G4 (67) over G, held at least a quarter | yes |
| each verse's line 8 ends at rest on B3 (59) over G (my design file's choice: the full home note is kept for the last word) | yes, Verses 1 to 4 (copies of Verse 1's tune) |
| verse range A3 (57) to A4 (69); the only note above is "bell" | yes, every verse; Verse 5's line 8 alone reaches 74 |
| line ends held (`line_ends` "hold") | LINE_END_HOLD 0.80 or higher |
| verses 2 to 4 copy Verse 1's tune; Verse 5 copies it but for line 8 | yes (RETURN_KEPT is 1.0 or near it) |

## The band (design 6) and the nines, read by NINES_PARTS_no_chorus.md

| rule | applicable? | predicted |
|---|---|---|
| 1 bed and colours | yes | met through Verse 4 (the rolling guitar, about 5.5 attacks a bar). In Verse 5 the guitar strikes one chord a bar **by the writer's design**: the bed there is below 4 attacks, and is read as the design's turn, not a fault |
| 2 entry ladder | yes | met: guitar bar 1, cello Verse 2, fiddle Verse 3 (the last entry about 40% through) |
| 3 every boundary marked, either direction | yes | 4 of 4: cello in (V2), fiddle in (V3), fiddle out (V4), the guitar's figure changes (V5) |
| 4 a colour in and out | no (no chorus, no refrain line declared) | not applicable |
| 5 one new kind of change at the turn | yes (design 4 names Verse 5) | met: struck ringing chords, a kind not heard at any earlier boundary |
| 6 the end thins | yes | met: the guitar's last chord alone |

So **5 of 5 applicable**. `nines_parts_check.py` reads a chorus song's form and will print rules 3 to 5 as fails on a song with no chorus. That print is not the reading here; the page's reading is.

## The checks (floors and prints)

| check | predicted |
|---|---|
| LINE_END_HOLD | 0.80 or higher |
| RETURN_KEPT | 0.95 or higher (verses copy Verse 1) |
| STRESS_BEAT | 0.70 or higher |
| PART_MOTION | 0.40 to 0.60 |
| SUPPORT | 0.75 or higher |
| PROSODY_FIT | 0.50 to 0.65 |
| FIT_NO_PITCH, FIT_ACCENT | printed beside it; no choice between two settings is put to the writer in this build, so they are recorded, not used |
| LIFT_SAME | prints nothing (no chorus) |

## What would send build 1 back
Any must above missed by the engine's route or by my design file. "Bell" held is the one I expect to miss. A miss of my own making is mended in the design file and rebuilt. A miss the route cannot express is asked of the maintainer.
