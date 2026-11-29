# 749.291 result: parts that keep out of the voice's way, behind `parts_mode`

Rule file: `PREDICTION_291_parts_voice.md` (before code). Code: `lib/luthier/parts.py`, a step `_keep_out_of_the_voice` called only under `"parts_mode": "song"`. Test: `studies/production/test_291_parts_voice.py`; results in `test_291_parts_voice.json`.

| Mark | Result |
|---|---|
| 1. Unchanged where not asked | **met**: song 32's test still note for note (piano 478, cello 78, strings 46); `hymn_lead` gives the same parts as no `parts_mode` on both drafts |
| 2. Song mode: no V1, no V2 left | **missed on lyric 76** (3 V2 left); met on lyric 70 |
| 3. Every bar keeps a note | **met** |
| 4. No other file | **met** |

**Mark 2 in detail** (counts before and after the step):

| Lyric | V1 before | V1 after | V2 before | V2 after | Moved | Dropped |
|---|---|---|---|---|---|---|
| 76 | 166 | **0** | 101 | **3** | 196 | 66 |
| 70 | 343 | **0** | 144 | **0** | 436 | 47 |

**The three left on lyric 76** are the guitar figure's bass note (E2 or F2) starting with the voice on E4 or F4, two octaves below. The step looked for the next chord tone below it, found none above the guitar's floor (E2), dropped the note, and then the step's own "keep a note in the bar" fallback put back the lowest chord tone: the same note. Recorded as a miss.

**Proposed for 749.291b, rule file first:** a bass-register note two octaves or more below the voice is not a doubling in the sense D5's V2 means (fusion at the unison or octave), so leave it be. Failing that, the fallback takes the next chord tone *above*, still under the voice minus 2. Either reading should be the maintainer's call.
