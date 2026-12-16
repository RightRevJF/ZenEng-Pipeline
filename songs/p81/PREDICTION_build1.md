# Song 71, "Never Keep Perfect Time", build 1: predicted before the build (15 Dec 2026, 19:26 ET; stage1 ae8a49f59)

**Mantra.**
- **Engine checked:** design_spec.py (summit pin with 749.320's hold; aimed pins; 749.318's notes on copied lines; line_ends 749.319); parts.py (figure, drums kick_on, answer after_lead, root_held; jobs narrowed by lines; 749.291 V1, which moves a part that sounds above the voice down under it); build_checks.py with FIT_NO_PITCH, FIT_ACCENT and LIFT_SAME; nines_parts_check.py's six rules as coded.
- **Goal:** the writer's six design answers (all A), met by the engine's own route.
- **Mathematics first:** written before the 1,000 run. Two 40-build smokes were run to see that the route lives (36 living each). What they showed is stated here as design-file choices and risks, not hidden:
  - The first smoke gave the peak "far-" a sixteenth. The summit now carries `hold: {hold_eighths: 2}` (749.320). That is my design file's choice: design 4 asked for the one peak, not for its length.
  - The first smoke's held whistle and fiddle notes over the voice were moved under it by 749.291 V1 (the whistle sounded at 47 to 55). The whistle now answers in the choruses an octave above the fiddle, after his note ends. The fiddle sits out the bridge and returns for the last chorus. Design 6 placed both parts and did not say how they play.

**The run:** `DESIGN_PAPER=1 DESIGN_DIRECTED=0 DESIGN_TURNS=0 PYTHONHASHSEED=0 python3 run71.py <stage1 lib/luthier> lyric71.design1.song.json 1000`.

## The design's musts

| must | predicted |
|---|---|
| "time" on E4 (64) in lines 1 and 5 of every chorus, held, the chorus's top | yes, in all six; the chorus otherwise under 64 |
| the one peak "far-" (farthest) on F#4 (66), alone, Bridge line 7, held at least a quarter | yes |
| verses D3 to A3 (50 to 57) | yes |
| the last line "never keep perfect" breaks off on "perfect", D4 (62) over D | yes |
| the band stops on "perfect"; the frame drum beats twice alone (Outro, beats 1 and 4), then silence | yes |
| the bridge's first four lines: drum and voice only | yes (guitar and bass narrowed to lines 5 to 8) |
| line ends held | LINE_END_HOLD 0.85 or higher |
| design notes for the pins on copied chorus lines | four (Chorus 2 and 3, lines 1 and 5): harmless, the pins apply only if a copy is drawn fresh |

## The checks

| check | predicted |
|---|---|
| LINE_END_HOLD | 0.85 or higher |
| RETURN_KEPT | 0.65 to 0.95 (chorus lines 1 and 5 share words, so line 5 may be sung again with its own tune) |
| STRESS_BEAT | 0.70 or higher |
| PART_MOTION | 0.45 to 0.65 |
| SUPPORT | 0.80 or higher |
| PROSODY_FIT | 0.50 to 0.65 |
| FIT_NO_PITCH, FIT_ACCENT | recorded; no choice between two settings is put to the writer |
| LIFT_SAME | positive for all three choruses; Chorus 3 the lowest of the three (it follows the bridge, whose range sits higher than a verse's) |

## The nines

| rule | the check as coded | by the rule's principle |
|---|---|---|
| 1 bed and colours | pass | met |
| 2 entry ladder | pass (fiddle C1, bass V2, whistle C2) | met |
| 3 every chorus lifts | pass | met |
| 4 a colour in and out | **fail**: the whistle enters at Chorus 2, which leaves one verse-to-chorus pair after its entry, and the rule as coded needs two | met in the only pair there is; the writer placed its entry |
| 5 a new kind of change at the turn | **fail**: the check averages over the whole bridge, so the strip to drum and voice in its first half reads as the guitar at half its level, not a fifth | met: for four lines, nothing but the drum and the voice, a kind of change at no other boundary |
| 6 the end thins | **fail**: the check reads the last chorus (the fullest, by design) and does not count the Outro | met: the drum alone, twice, at the end |

So the check prints **3 of 6**, and by principle all **6 of 6** are met. The gaps are in the check's form, not the song. They go to test songs as a note, not as a mend of mine.

## What would send build 1 back
Any must above missed by the route or by my design file. Nothing is mended by hand.
