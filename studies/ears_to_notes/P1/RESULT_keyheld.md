# P1: KEY_HELD at the named places. Result (songwriting session, 10 Dec 2026). Rule: `PREDICTION_keyheld.md`, committed first (a0f3af95)

| pair | song | set aside | kept | |
|---|---|---|---|---|
| 1 | 29 (verse 4 against the refrains) | 0.94 | 0.88 | kept below |
| 2 | 29 | 0.88 | 0.88 | tie |
| 3 | 25 (the nine off-beat lines) | 0.78 | **0.44** | kept below |
| 8 | 29's seed (hand edit) | 1.00 | 1.00 | tie |
| 16 | 60 (verses and choruses) | 0.53 | **0.72** | kept above |
| 17 | 51 (chorus lines 1 and 2) | 0.88 | 0.88 | tie |
| 18 | 49 (the verses) | 0.44 | 0.38 | kept below |
| 18b | 49 v4 against v6 (the chorus) | 0.71 | 0.50 | kept below |
| 19 | 45 (hand edits) | 0.75 | 0.75 | tie |
| 20 | 43 (the chorus) | 0.58 | 0.58 | tie |
| 21 | 43 | 0.67 | 0.58 | kept below |
| 15, whole song, apart | 32: original against V3 | 0.36 | 0.36 | tie |

**By the rule: not passed.** Kept was above in 3.5 of 11 (one-sided p 0.89). Without the two hand-edit pairs, 2.5 of 9. **Prediction 1 was wrong:** song 25's kept side holds fewer of the nine lines (4 against 7), not more. Predictions 2 and 4 were wrong too.

**What it says.**
1. **At the places the writer named, P2's hold does not tell his sides apart. Where it leans, it leans the other way** (kept below in 5, above in 1, tied in 5).
2. **The hand edits that suggested the reading tie under P2's form.** Their key syllables did get longer: "room" from 6 to 24 ticks, "light", "bread" and "mount" from 12 to 18. But they were already at 1.5 times the line's median before the edit. So a share of held lines cannot see what the writer did. **What he did was lengthen, not cross a line.** If the hold is a reading, its useful form may be continuous (the key syllable's length against the line's median, or a kept table), not a share past a threshold.
3. **Song 25 is the plain case, and it points to a trade.** The session moved nine key syllables onto the beat, and in doing so it shortened them. The ear's reason there was placement (on the beat), and the hold gave way. P2's tunes are hymns, where a stressed syllable on the downbeat is the frame (791: "each stressed syllable on a downbeat"). In a hymn, placement and hold may come together. In our 4/4 pop lines they compete for the same time.
4. Song 60's kept side holds more (0.72 against 0.53). It is the one pair where the reading leans the right way, and its choice was offered on the chorus too.

**For judging research:** the local test with KEY_HELD as a share is not supported on P1 (n = 11). If it is taken, take the continuous form beside it: the key syllable's length over the line's median, kept minus set aside at each place, sign tested. And read hold and placement together (on the beat, and how long).

# Which fixes govern the length of a line's last stressed syllable (stage1, `lib/luthier/metre_engine.py`)

**Inside a line, a note lasts until the next onset** (metre_engine.py line 901: `nx - n["on"]`). So the last stressed syllable's length is set by **where the next syllable's onset is drawn**, when that stressed syllable is not the line's last. These fixes place onsets:
- **760:** onsets drawn at the kept shares, stressed syllables toward the beats.
- **879:** each syllable's place in the bar, scored by its weight.
- **885:** the time each syllable is given before the next, scored by where kept songs give a syllable of its weight that long. **This is the nearest thing to a hold rule inside a line.** It is scored by weight, not by being the line's last stress.
- **891:** a stressed syllable left a sixteenth long is charged.
- **847:** within a word, the stressed syllable against the other.
- **749.302:** the main stress of a long word counted double, and charged off the beat.
- **871 and 890:** a line ending on a word's weak syllables gives that word's stressed syllable a quarter at least. **Retired by 901 wherever 899's line ends are on** (`if ... self.LE: return 0.0`). This is the one rule that held a last stressed syllable that was not the last syllable, and it is off on the 4/4 route that uses 899.

**When the last stressed syllable is the line's last syllable,** its length is the line-end length:
- **899:** the kept table, drawn as a pair with the gap after it, and only when the spec sets `line_ends`. The maintainer said it is 4/4 only.
- **887:** the kept length by syllable weight, when 899 is off.
- Otherwise the default: up to 24 ticks if stressed, less 844's rest. Trial 307 (`LUTHIER_END_HOLD`) changes only this last note.
- **909 and 915:** take half a beat back for breath when a phrase runs long.
- **Hymn mode (791):** stressed syllables on downbeats; the bar's last beat goes to the one unstressed syllable after a stress, and everything before it to the stressed one; a line's last stressed syllable, when last, is held to the next line. Hymn mode holds stressed syllables by construction.
- **Design route (design_spec.py):** `hold_` holds a pinned syllable's later syllables on its pitch (a pitch rule, not a length rule).

**So no fix in 4/4 sets the length of a line's last stressed syllable as such.** It falls out of onset placement (885 is closest), and the one rule that guarded it (871/890) is retired where 899 is on. Outside 4/4, hymn mode holds it by design. If the hold becomes a rule, it belongs in the onset scoring (885's table read for the line's last stress), not in the last note.
