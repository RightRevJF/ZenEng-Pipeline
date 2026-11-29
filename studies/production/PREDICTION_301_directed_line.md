# 749.301: a line built from its goals (rule file, before code)

From `song32/COMPARISON_original_and_V2.md`: the original is the better tune; V2's searched lines obey the rules and go nowhere. Sources for the forms: research vector D1 (parts 1 and 2), D4 (W4), D7 (P1 to P7, S1 to S8), and song 32's writer's account. Nothing is drawn from a table of songs for the pitches of a directed line.

## The forms (design route only; all inert without the spec keys)

1. **The directed line** (`directed`): a searched line's pitches are built, not drawn note by note. First its goals: the first note (near the line before, a chord tone where the syllable is stressed on a beat), every pinned note, a peak (the shape's, where the design gives one; else on a stressed syllable past the line's middle, two to five scale steps over the first note by the section's kind, inside its range), and the last note (a chord tone at or under the first, where not pinned). Then the notes between goals are filled by step: where there are more notes than steps, the spare notes repeat a pitch (never more than three alike in a row) or turn on a neighbour; where there are fewer, one leap of a fifth or less is taken, at the start of a rise or the end of a fall, so a rise is filled after its leap and a peak is left by step. A long note a semitone from a chord tone moves onto it. Seeded, pinned, shaped, copied and again lines keep their rules; the shape checks still run.
2. **No lean** on the design route unless a design asks for it (749.285 stays a switch on the lyric route).
3. **A rest where the sense breaks** (`caesura`): after a word that ends in a full stop, a semicolon or a colon inside a line, the note is shortened to leave an eighth's rest, where its length allows.
4. **The judge, four more scores:** S10 (3) the move after a line's highest note is a step down, or the line ends on it; S11 (2) inside a word no fall of more than a fourth and no rise onto its unstressed syllable; S12 (2) the song's last sung note is reached by step; S13 (2) the main stress of a word of two syllables or more begins on a beat (full marks at 9 in 10).

## Marks (song 32's lyric and design version 3; 1,000 builds; fixed now)

1. Every row of `check_design.py` honoured (63).
2. Read before the judge picks: under the judge as it will stand (S1 to S13), the new pool's median line score on the 15 lines is above the 749.300 pool's median on the same scores (`third_reading.pool.json.gz`), and song 32's own lines are reported against both.
3. In the pick: no sixteenth in the voice beyond 5 notes in 100; a rest after "dark." in Verse 1 and after "cried." in Verse 3; the last sung note reached by step; S10 at 0.9 or more.
4. In the pick, of the six lines the comparison gives to the original "clearly" or plainly, at least four are no longer worse by the comparison's own reasons: "just tell me where he's gone" does not sit a fifth under the refrain and leap; Verse 4's lines 1, 3 and 4 have no more than two changes of direction beyond their shape and no leap not recovered; "his hands in the earth again" leaves the summit by step; "and he was" comes home by step. I read these from the notes and write each down, met or not.
5. Unset byte for byte (54, 55, 52, lyric 53; 76 and 77 on the 749.285 arm); the 749.300 reading reproducible with `directed` off.

Then I compare again, whole, as the writer asked, and say plainly which is better.
