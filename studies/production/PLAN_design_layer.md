# The design layer (plan; the writer's word of 29 Nov 09:25 to 09:28)

The writer put "I Took Him for the Gardener" (song 32, 9 Nov, `songs/p32`) beside today's rebuilt tunes and asked whether they have "similar depth and musicality". They do not. Then: "take your time. Do not waste it writing piece of crap tunes. Make sure you're capable of the old engine before returning abutting anything."

## What song 32 had that the engine has no step for

Read from `songs/p32/melody_p32.py` and `build_p32.py`. Before any note was searched, the song was designed from what the words mean:

| Design | In song 32 |
|---|---|
| The turn | minor while she weeps; the parallel major from the word "Mary" |
| The summit | one top note in the whole song, on "earth", in the last refrain |
| Silence | the whole band silent for the bar of "said my name"; a bar of silence before "and he was" |
| The title cell | the refrain's first line designed (F A G A C | D); verses' first lines open on it and turn away; it returns in major |
| Aimed notes | "dawn" on the fifth over F; "gone" on a half cadence |
| Time | the last refrain broadens, the coda slower |
| Loud and soft | marked by section |
| Parts with jobs | the piano's walking figure, bare in verse 1; the cello answers each line with its last three notes an octave down, then sings the refrain in the interlude with one note changed; strings pad and swell; a coda that states the cell |

The engine since v8 draws and gates notes. It does not design. 749.282, .284, .285 mended the note level only.

## The layer

1. **A design file beside the lyric** (`design.json`), proposed in plain words and approved by the writer before any music, as the lyric is. It says: the turn (section, line, word; what changes: mode, key, tempo), the summit word, the silences, the title cell's lines and where it returns, aimed words (a word and what it lands on), tempo marks, loud and soft by section, the players and each one's job by section.
2. **The engine honours every entry**, and the record says, entry by entry, that it did. An entry the engine cannot honour stops the run; it is not dropped quietly.
3. **Who proposes the design.** Reading what a lyric means is a writer's judgment, so the songwriting session drafts the design from the lyric by a fixed set of questions (the same every song), and the writer approves it. The notes are the engine's alone.

## The test of "capable of the old engine" (no ears, no raters needed to begin)

Song 32's own lyric and its documented design, written as a design file, given to the engine. The engine's song must carry every designed event song 32 carries (each checked from the record), with the tune's counts no plainer than song 32's. Only when that holds does anything go back to the writer.

## Pieces and owners

| Piece | Owner |
|---|---|
| The design file's form, and song 32's design written in it from `songs/p32` | songwriting session |
| Melody side: summit, title cell and its returns, aimed words, the turn (mode and key by bar) | maintainer |
| Marks carried in the record: silences, tempo, loud and soft | maintainer |
| Parts with jobs, general, from the design (the answer, the instrument that sings the refrain, pads and swells, the bare verse, the coda): port of `songs/p32/build_p32.py`'s parts | songwriting session |
| Engraver and songbook writer that print all of it | test-songs window |
| The check that reads a record against its design, entry by entry | maintainer |
