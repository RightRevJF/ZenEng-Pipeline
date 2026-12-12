# Song 65, build 3: read against PREDICTION_build3.md (stage1 acbed0fc)

**Mantra.**
- **Engine checked:** 749.310 and 749.309a.
- **Goal:** the design met, the answers included.
- **Mathematics first:** each row is read against the prediction.

| | predicted | read | |
|---|---|---|---|
| answers | 17 of 17, a must | **17 of 17** (34 notes: 4 lines in each chorus and the bridge; the tag's 1) | **met** |
| summit "hand" 71, alone | must | 71, alone; the bridge climbs line by line (tops 64, 66, 66, 71) | met |
| "hold" 69, alone in each chorus | must | 69 in all six; every other chorus note at 67 or below | met |
| tag "-geth-" 62 | must | 62 | met |
| ranges | must | verses 55–62, pre-choruses 57–66, choruses 59–69 | met |
| bridge drums kick alone | (design 6) | 30 kicks; the fill before Chorus 3 (hat, snare, toms) | met |
| LINE_END_HOLD | 0.20 to 0.30 | 0.242 | met |
| PROSODY_FIT | 0.20 to 0.30 | 0.247 | met; **under 0.30, so the writer is told** |
| FELT_LIFT | each +2 or more | +3.9, +3.2, **+1.3** | Chorus 3 missed: it follows the bridge's climb to 71 |
| STRESS_BEAT | ≥ 0.58 | 0.577 | missed by 0.003 |
| SUPPORT | ≥ 0.90 | 0.970 | met |
| survivors | 850 to 950 | 903 | met |

**Build 3 meets the design.**
- It goes to the writer, with the cost said plainly: the answered lines end on short notes so the backing singers can come in. That shows in the lower line-end and speech-fit prints.
- The other way is the lead holding under the answers (an option the maintainer offered, rule first). That is the writer's choice, asked after he has the song.

## Addendum, at the printing step: build 3 is sent back after all

**The printing chain read back SAME for every part.** nines_parts_check was 5 of 6. Rule 4 fails by its own form: it looks only at verse→chorus pairs, and every chorus here follows a pre-chorus. The singers and strings are in the choruses and out of the verses and pre-choruses, as designed.

**But 7 of the 34 answer notes are not the lead's notes. They were moved down by an octave or more, out of a backing group's voices:**
- Choruses 1 and 2, line 2: E3 (52) for E4.
- Bridge, line 1: B2 and C#3 (47, 49).
- Bridge, line 4: A3 (57) for A4.
- The tag: D3 twice (50) for D4.

**Cause (parts.py, the keep-out-of-the-voice step, 749.291 V1).**
- An answer begins an eighth after the line's last syllable *begins*. Where that syllable is still held, or where the next line's pickup has started, the lead is sounding.
- V1 then moves the answer below the voice. Its own comment says answers in a gap keep their place, but these are not in a gap.
- The design says the answer sings back the lead's last two notes. Seven notes an octave or more down, some at B2, are below the design. A backing group could not sing them as written.

**Asked of the maintainer, blocking, rule first.** Either:
- (a) the answer job is exempt from V1, since backing voices over a held lead note is ordinary call and response; or
- (b) the answered line's last note ends where its answer begins, which is the 749.310 room carried to the note's length.

The choice of rule is the maintainer's. If it changes the sound, the writer is told.
