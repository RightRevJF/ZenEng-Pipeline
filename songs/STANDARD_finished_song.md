# The standard for a finished song (the writer's example, 29 Nov 2026)

The writer sent "I Took Him for the Gardener" (songbook, two lead sheets, full score, Nashville chart) as the level to reach: "This is the level you need to get to. Learn and emulate." His files are not copied here; this is what they do, so the general engraver (`songs/engrave_song.py`) and songbook writer (`songs/write_songbook.py`) can do it from a record and an approved arrangement plan, with nothing written by hand per song.

## The printed music

- **Compact.** 82 bars: full score 4 pages, each lead sheet 2 pages, the Nashville chart 1 page (landscape).
- **Title block:** title; subtitle naming what it is and who plays ("Full score: voice, piano, cello, strings"; "Lead sheet · mezzo edition"); "Words and music: Jason Bryant" right; a style line top left ("an Easter solo, 6/8").
- **Section marks that say what happens:** a boxed label per section with a short description ("Intro · piano", "Verse 4 · the garden", "Interlude · the cello sings the refrain"). A double bar line at every section change.
- **Directions on the staff:** "the band silent" over the stop bar; "D major, everyone back, softly" where it changes; tempo changes marked where they happen.
- **Dynamics on every part,** at each section where its level changes.
- **Every part written for its player:** piano on a grand staff (walking left hand, right-hand chords), cello and strings with different jobs by section; a part that rests is hidden on that system.
- **Footer notes on every page:** the song's key moments in one line (the silent bar, the key change, the voice editions and the ossia).
- **Lead sheets:** voice, words and chord names, the section marks, the key change and tempo changes, the silent bar and the ossia; two co-equal voice editions where the song calls for it (a minor third apart).
- **Nashville chart (one landscape page):** a row per section: name, bar count in a box, metre and key, first bar; the numbers bar by bar (1m, ♭6, 4m, 5; small notes such as PIANO, + STR, SILENT, A5); a column of band notes per section; a footer with the numbering key, the voice range and the anchors.

## The songbook (Word, with the producer one-sheet on its own page)

1. **At a glance:** a two-column table (Style, Voice and range, Tempo, Length in bars and minutes, Key, Feel); then **the form** as a table (bars, section, what happens).
2. **What the song is about:** the story in plain words, and **Playing it:** four or five bullets naming the moments that matter, with bar numbers.
3. **The song, section by section:** for each section its bars; the chords beside each line (Chords · Line); then **Melody** (where it sits; the words that land on the high and low notes, with pitch and bar and beat; how each line ends over its chord, open or settled) and **Accompaniment** (who plays, how, who comes in or goes out). A repeated section says "as before" and what is added.
4. **For the players:** one bullet per instrument, its way of playing by section, its entries and silences with bar numbers.
5. **For the singer:** the range and editions; bullets on how to sing each moment.
6. **Lyric sheet:** the words with the bar each line lands on, sections headed with their bars, instrumental sections named with who plays.
7. **Producer one-sheet:** emotional target; three references (one line each on what to take); the dynamic arc (a table: section and bars, level, what changes); numbered non-negotiables; numbered mix priorities (what must never be covered).
8. **Production brief:** the song in a paragraph; the references checked by search; the non-negotiables.
9. **Session notes:** tempo and click (with any tempo changes by bar); key; chords per bar as a table by section; range by section; tracking order; blend and panning.
10. **Score and parts:** what each printed file contains and its page count; "every note in the lead sheets, the full score and the parts matches the record."
11. **Credits.**

No engine terms anywhere. Every bar number, pitch, chord and word is read from the record; prose that names a note or a bar is computed, not remembered.
