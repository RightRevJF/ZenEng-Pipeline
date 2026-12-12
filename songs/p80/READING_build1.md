# Song 70, build 1: read against PREDICTION_build1.md (stage1 a267fe0d9)

| | predicted | read | |
|---|---|---|---|
| "stran-" 71 in Choruses 1–3, lines 1 and 5 | must | 71 in all six | met |
| "stran-" 73 in Chorus 4, lines 1 and 5; nothing else at 73 or above | must | 73 there and nowhere else | met |
| Chorus 4 = Chorus 1 + 2 | must | true, note for note | met |
| "an-" of "anywhere" 69 in Chorus 4's last line | must | 69; the line ends on "-where" at 64 (E4, the fifth) | met (the stressed syllable is home; the last note is the fifth) |
| each chorus above its verse | FELT_LIFT +2 or more | +5.8, +4.9, +5.0, +5.6 | **met: the old version's fault is gone** |
| ranges | as designed | verses 57–64, pre-choruses 59–67, Choruses 1–3 62–71, bridge 57–66, Chorus 4 64–73 | met |
| 'oh-oh' answers, 24 lines, each one of her last two | must | 24 lines, 48 notes, 0 off | met |
| the crowd's sung lines an octave under hers | must | **0 of 208**: every note moved | **failed** |
| PROSODY_FIT ≥ 0.30 | | 0.518 | met (the highest of any designed song) |
| LINE_END_HOLD ≥ 0.35 | | 0.429 | met |
| STRESS_BEAT ≥ 0.60 | | 0.805 | met |
| survivors ≥ 800 | | 1,000 | met |

Other prints: RETURN_KEPT 0.789, PART_MOTION 0.495, SUPPORT 0.866.

**The one fault: the crowd's lines are rewritten by 749.291's V2.**
- The `sing` job copies her line an octave down, so every crowd note starts on one of her onsets at her pitch class.
- V2 forbids exactly that, so it moves each crowd note down to the next chord tone. For example, her "stran-" B4 is sung by the crowd as G3, not B3, and the crowd's range falls to E2.
- 749.311 exempted the `answer` job's notes on a singing part, but not the `sing` job's.
- **Asked of the maintainer (blocking):** the same exemption for `sing` on a singing part.
- The melody, the answers and every other part stand. Build 2 should differ in the crowd's part alone.
