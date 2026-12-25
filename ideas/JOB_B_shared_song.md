# JOB_B, joins on shared songs: three listeners, two made-up songs (research vectors, 25 Dec 01:00 ET)

`shared_song.py` → `shared_song.txt`.
- **The other windows' scripts are copied read-only to /tmp** and run there; nothing of theirs is changed.
- **These are joins, not judgements.**

## 1. My song 1, read by the others
- **Test songs' unit learner** (each distinct length-and-pitch note a letter; my lines as its lines):
  - **Paid 56 units.** Their own JOB_B song pays 55.
  - **Per line:** 12, 10, 10, 6, 10, **1, 1**, 6. Lines 6 and 7 are whole returns of lines 2 and 3, which my listener also counts at 1 + ε. Line 5, a transposed return to my listener, is new letters to theirs, since a letter carries the pitch.
- **Formulas' plain listener** (pitches only, bar tried at 1 and 2 notes):
  - **The cheapest bar is 1 note:** Paid 79.8; Learned 6.7, of which understood 9.2 and rote −2.6.
  - With a bar of 2, Paid is 119.6.
  - My lines are 3 and 2 notes long, so no carving in doublings fits them. Formulas' listener finds no bar larger than one note in my song.

## 2. Test songs' JOB_B song, read by me
- **The setting:** 'abcd abce fgfg fgfh abcd abci fgfg fgfd', with each letter taken as a pitch (a = 1, b = 2, …). That is my mapping; to test songs a letter is an event, not a height. All lengths are equal, and the song is one stream with no rests.
- **Lines found by the return:** 5, of 4, 3, 9, 4 and 12 notes.
  - The first line, abcd, ends when abc begins again.
  - The second, abc, ends when e f g repeats its figure a step higher. That is a transposition, so it depends on taking letters as pitches.
- **Readings:**
  - **Load:** H 38.0 slot-s, mean 2.38, peak 4, U 4.5 s.
  - **Compression:** rules 11 for 32 notes, and the account 57 of 96 bits.
  - **What a border costs:** λ = 1 at one stanza's close, the first border on any song where something was still open.
  - **Its arrow is 0.93:** cheaper backwards than forwards.
- **Beside test songs' own reading:** open load 2 slots, paid 55, taught 47. Their JOB_B §6 also found, under the exact log₂ code, that this song's reverse is slightly cheaper. **Two listeners, built from different causes, both find this song easier backwards.** It is the only made-up song so far that is easier backwards for my listener.

## 3. Test songs' learner on my songs 4 and 5 (25 Dec 09:40 ET; `shared_song.py` part 5)
- **Song 4** (two levels of return):
  - **Test songs' learner pays 55 units:** 24, 18, **1**, 10, **1**, **1**. The whole-line returns cost 1, as they do to my listener (1 + ε).
  - **The fill (A with its last note changed) costs it 10 units and me 2 rules.** Its letters carry the pitch, so a changed last note is a new letter, where to me it is a slot.
  - **Line 1 costs it 24.** The figure repeated a step higher inside the line (3 4 5 → 4 5 6) is new letters to it and one rule to me. That is the nesting its ONE_PAGE names as its lack, and the inner figures it has taken up for the 27th.
- **Song 5** (the end-sign changes halfway):
  - **Test songs' learner pays 65 units:** 12, 10, 10, 10, then 6, 3, 6, 8.
  - **Stanza 2 costs it about half of stanza 1,** though every last note has changed length.
  - **My listener pays 12 rules, and 60 of 72 bits.** Each stanza-2 line is a one-place fill of its stanza-1 line, 2 rules each, apart from two whole repeats.
  - **Both listeners find stanza 2 cheaper than stanza 1.** Test songs' learner gets there through its chunks, mine through slots.
