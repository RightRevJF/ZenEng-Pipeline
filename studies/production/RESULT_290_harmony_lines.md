# 749.290 result: harmony voices as lines, any key and metre

Rule file: `PREDICTION_290_harmony_lines.md` (10ab5c58, before code). Code: `lib/luthier/harmony.py`, a new file. Tests: `songs/p62/test_290.py` (mark 1) and `studies/production/test_290_metres.py` (marks 2 and 3); results in `test_290.json` and `test_290_metres.json`.

| Mark | Result |
|---|---|
| 1. Song 52 reproduced (record rebuilt by `build_p62.py`, D major, the hook in every chorus plus the last chorus as one span) | **met**: high 70 of 70 and low 19 of 19 notes equal to harm68's (onset, length, pitch) |
| 2. Other metres and keys (test designs) | **missed on lyric 70**, met on lyric 76 |
| 3. A key turn mid-span (76's verse 6, C major to F major at line 5) | **met**: every note before the turn in C or a chord tone, every note after it in F or a chord tone |
| 4. Unset | **met**: one new file, no existing file touched |

**Mark 2 in detail:**
- **Lyric 76 (6/8, C major):** met. No parallels. Similar motion 0.14 (high) and 0.00 (low). The high part is a third to a sixth above throughout and the low part is under the lead. Everything is in the key or the chord.
- **Lyric 70 (3/4, B♭ major):** missed on one note. No parallels, similar motion 0.31 and 0.43, and the high part above and the low part under, all as for 76. But the low part has one note outside both the key and the chord: A♭3 at bar 154, beat 3, over B♭.

**The cause:** harm68's low part has a fallback for a beat where no chord tone lies in its window (a third to a ninth under the lead, inside its range). It takes the note a major third under the lead whatever it is. There, the window held no B♭-chord tone above G3 (the part's floor), so the fallback chose A♭. Song 52 never reached the fallback. The rule file said harm68's rules go in unchanged, so the miss stands as recorded.

**Proposed for a 749.290b, rule file first, if the maintainer agrees:** where the window holds no chord tone, the low part takes the nearest chord tone under the lead within an octave, or rests for that beat if there is none. It never takes a note outside the chord. Song 52 is unaffected, since it never reaches the fallback.

**A note on 3/4:** the record gives two chords in a bar ("Gm Bb") with no split point. `harmony.py` splits at half the bar, or at `chord_split` if the record gives one. In 3/4 that's the middle of beat 2. Whatever the engine's chord writer actually does should be written into the record as `chord_split` (or per bar), so the harmony reads the same chord the band plays.

## 749.290b (rule file before code): the low part's fallback

The low part's fallback now takes the nearest chord tone under the lead, within an octave (its floor widened by up to a third), or rests for that beat. It never takes a note outside the chord. The diff touches only `low()`: five lines in, two out.

| Mark | Result |
|---|---|
| 1. Song 52 still note for note | **met**: high 70/70, low 19/19 |
| 2. Lyrics 70 and 76, every condition | **met** on both. Lyric 70: no parallels, similar motion 0.31 and 0.43, every note in B♭ or the chord. The A♭3 is gone. |
| 3. The key turn | **met** |
| 4. Only the fallback changed | **met** |
