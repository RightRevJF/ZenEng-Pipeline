# Every outside mark we hold, with what was rated (S1 of `coord/PLAN_the_framework.md`)

Songwriting session, 9 Dec 2026, for judging research's known-answers table (J1). Each mark is given as the writer reported it. Where the repo or the chats don't say something (the exact figure, the rater, the prompt, the edition), the entry says "not on record" rather than guessing. All paths are on `main` unless a branch is named.

## The marks

| Song | Mark (overall, then parts) | Rater | Prompt | What was rated | The record to read |
|---|---|---|---|---|---|
| **52, "The Room Next Door"** (6/8, sketch path, three editions) | "reached into the nines" (the writer, 29 Nov 04:56). Exact figure not on record. | outside AIs; which ones not on record | not on record | The full production of 15–16 Nov: songbook, lead sheet, full score, parts, chart, demo. Which of the three editions was rated is not on record; the third (song-wide shape, `shape68.py`) is the last. | **Not** `songs/p62/lyric52.song.json`, which is the unset engine's later run. The rated tune is the sketch's: `songs/p62/melody_final.json` (with `melody_varied.json` and `melody_shaped.json` for editions 2 and 3), built into a record by `songs/p62/build_p62.py`. **Committed now as JSON:** `studies/production/rated_records/song52_the_room_next_door.record.json` (the third edition, the one built last; whether it is the edition that was rated is not on record). |
| **54, "The Man Mama Prayed I'd Be"** (4/4, engine path) | "into the nines" (same word). Exact figure not on record. | not on record | not on record | The production of 16 Nov (`/home/claude/p64/out/` in the songwriting box, not committed): songbook, lead sheet, full score, parts, Nashville chart, demo. | **Committed now as JSON:** `studies/production/rated_records/song54_the_man_mama_prayed_id_be.record.json` (the delivered record of 16 Nov: voice, harmony, and acoustic, Telecaster, fiddle, steel, piano, bass and drums). Note: `songs/p64/lyric54.song.json` is the unset engine's later run and is not the rated tune. |
| **55, "Your Yard Man"** (4/4, engine path) | "into the nines" (same word). Exact figure not on record. | not on record | not on record | The production of 16 Nov (`/home/claude/p65/out/`, not committed), the same set as 54. | **Committed now as JSON:** `studies/production/rated_records/song55_your_yard_man.record.json` (the delivered record of 16 Nov, the same parts as 54). `songs/p65/lyric55.song.json` is the unset engine's later run, not the rated tune. |
| **70, "Strangers Till the Chorus"** (3/4 pop, the 28 Nov packages) | **6.6**: melody 6.5, rhythm 6, chords 6.5, words 8, words on the tune 6 | an outside AI | **On record** (test songs, 29 Nov 04:44, corrected 04:46): "Please rate this song out of 10 from the score alone. Give a mark for each of: melody, rhythm, chords, words, and how well the words sit on the tune; then one overall mark out of 10 and two or three sentences on what works and what doesn't." | One PDF: lyric sheet, songbook page and full score (voice, harmony voice, lead line, piano chords, bass, drums), engraved by `songs/finish_from_record.py`. No songbook or player notes. | `songs/p80/lyric70.run.song.json` (sha256 e2a79fd0…, unchanged since 28 Nov a801228e); switches in `run70_package.env`; check `songs/p80/finish_check.json`. |
| **76, "The Luthier Who Could Not Hear"** (6/8 folk, no chorus) | **6.4**: melody 6.5, rhythm 6, chords 6, words 7.5, words on the tune 6 | an outside AI | the same prompt as 70 | One PDF in the same form (voice, guitar chords, bass, drums). | `songs/p86/lyric76.run.song.json` (sha256 e6a6a223…, unchanged since 28 Nov 7af2d172); `run76_package.env`; `songs/p86/finish_check.json`. |
| **32, "I Took Him for the Gardener" V3** (the automatic fourteenth reading) | **5.5**: melody 5.5 ("square and repetitive"), harmony 5, arrangement 5 ("almost non-stop" piano figure, "block triads" in the strings, "generic" cello), and the turn at "Mary" called "a mechanical gear change" | an outside AI | "the rating prompt" (the maintainer, 29 Nov 18:52); its wording is not on record | `studies/production/song32/print_v3/` (score, parts, songbook, chart). **Confound:** the writer attached the mezzo edition with the soprano songbook, and the rater marked the two keys as a discrepancy. | `studies/production/song32/fourteenth_reading.song.json` (branch `luthier-v8-stage1`). |

**On the JSON exports:** each is the songwriting box's `song_record.pkl`, written out unchanged, with its pickle's sha256 under `_source`. Times are in the record's own slots (eighths or sixteenths; see `slot`), not the print chain's ticks. The songbooks and PDFs that went to the raters were in the box's `out/` folders and are not committed.

## Ranked by construction, with no outside mark

| Song | Standing | The record |
|---|---|---|
| **32, the original** (9 Nov) | The writer's quality bar (29 Nov: "This is the level you need to get to"). The plan ranks it above V3 by construction. No outside figure is on record for it. | Its 9 Nov melody cannot be rebuilt exactly. The nearest are `songs/p32/song32_notes.json` (15 of 33 lines exact, the rest described from its songbook) and the 29 Nov rebuild (`songs/p32/melody_p32.py`, pick 536ccf8641d1; `song_record.pkl` local). |
| **32, V4** (29 Nov, `songs/p32/v4/`) | **Not rated, by the writer's choice** (9 Dec). The maintainer's reading: about half the lines note for note with the original, and the original's accompaniment is better (V4's piano is bare through the verses). | `songs/p32/v4/i_took_him_for_the_gardener_v4.song.json`; pages in `studies/production/song32/print_v4/`. |

## Marks from before this repo (no record to read)

These are in the writer's chats from the Boundary Engine and ZenEng days (March 2026). There are no notes in the repo, so they can't enter J1. They're listed so nobody counts them by mistake:
- An eight-song novel cycle: Grok 9.3 overall.
- "Alive": lyric 8.5, music 7.5.

## What J1 should take from this

1. **The three nines are productions, not engine records.** Each had a song-by-song arrangement, harmony lines, varied returns and a long songbook. The committed `lyricNN.song.json` files for 52, 54 and 55 are later runs of the unset engine, and reading them as "the nines" would mix two different songs.
2. **The two low marks are bare records, and so is V3.** 70 and 76 were engine records engraved with one chord part and no player notes. V3 had full parts and songbook, but parts written by code. So the three low marks differ from the nines in production as well as in tune.
3. **Only one prompt is on record** (70 and 76's). The nines' prompt and V3's prompt are not, so the marks may not share a scale. Treat the nines as "9 or more", and V3 as a mark that also carries the key confound.
4. **The exact figures for the nines** would need the writer, who rated them. I haven't asked him, as the plan asks for no rating from him.
