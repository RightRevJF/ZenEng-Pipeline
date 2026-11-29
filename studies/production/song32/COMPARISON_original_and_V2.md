# Song 32 and the engine's V2, compared by the maintainer (29 Nov, at the writer's 13:56 word)

The writer: "compare the two Gardener's music yourself. Being as honest as you can, how do the two compare? If your own assessment is that the original is better, head back to the drawing board... Do not stop working until you yourself are confident that the second Gardener is at least as good as the old one."

Read from `songs/p32/song32_notes.json` (the 15 lines of the original that exist as data), the original's printed lead sheet (the writer's file, read by eye for the other lines), and `third_reading.song.json`.

## Verdict: the original is better.

V2 carries every designed event and its title cell is the original's but for one note. Around those, line for line, the original is the better tune. Where they differ, the original is nearly always the one that moves by step toward somewhere.

| Line | The original | V2 | Which |
|---|---|---|---|
| The cell | F, A G A C, D D D | F, A G A B-flat, D D D | level |
| "just tell me where he's gone" | G, A C D A, A: "where" climbs to the title's D, "gone" rests on A | D D F F E, then a leap up to A: sits a fifth under the refrain and jumps to its last note | original, clearly |
| Verse 1, line 1 | D E, F A G B-flat A F F: rises through a pickup, arches on "brought", settles | F A, G A G F F, D D: starts on the cell and only falls | original |
| Verse 4, line 1 | A, D C-sharp B A G, B C-sharp D D: down the scale and back | A D G G A A B B A G: a leap up, a fifth down, then wanders low | original |
| Verse 4, line 2 | G B A B C-sharp E D C-sharp | G G A B C-sharp E C-sharp C-sharp | level |
| Verse 4, line 3 | A, D C-sharp A B C-sharp D D E: stays high, climbs by step | A G G F-sharp G F-sharp, B B E: low, then two leaps | original |
| Verse 4, line 4 | D E, F-sharp F-sharp E D C-sharp: steps down from its peak | D B F-sharp D A B C-sharp: five changes of direction in seven notes | original, clearly |
| "his hands in the earth again" | A, D E F-sharp, A G F-sharp: steps up to the summit, steps down from it | A D D E, A, then a fifth down to D, up to F-sharp: leaves the summit by a leap | original |
| "and he was" | A C-sharp D: the leading note into home | B B D | original |
| "Mary ... Rabboni" | F-sharp F-sharp, (silence), B B D A, E E | F-sharp F-sharp, (silence), B A B B, E E | level |

## What is wrong with V2, as causes

1. **A rhythmic tic.** Nearly every line has a sixteenth leaning into the beat (749.285, which I added to raise the count of sixteenths). The original has no sixteenth anywhere: plain eighths, held notes and rests, "a slow walking lilt". I chased a count taken from other songs and put a mannerism into this one.
2. **Lines without direction.** The engine draws each note from weighted chances and then rejects lines that break a rule. What survives obeys the rules and goes nowhere in particular. The original's searched lines each move by step toward a note.
3. **Leaving a peak by leap.** The original steps down from every peak. Research vector D1 gave this as a weight-3 score ("turn after the peak") and I left it out of the judge.
4. **No leading note home.** The last sung line reaches its final note by a third.
5. **Rests where the sense breaks.** The original rests after "It was still dark." and at its other full stops inside lines. V2 sings through the punctuation. (Research vector D4, W4: a rest inside a line only at a grammatical boundary.)
6. **The verses' character.** The original's verses recite: low, narrow, repeated notes, "the dark". V2's verses are as busy as its refrains.

## Back to the drawing board

Choosing better among the builds will not mend cause 2: the pool does not hold lines the generator rarely makes. The generator has to change. `PREDICTION_301_directed_line.md` follows.
