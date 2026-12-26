# EXPECTATIONS for formulas (FINAL under rule 20, 25 Dec 2026; no instrument read)

Written from judging research's EXPECTATIONS_TEMPLATE.md, with the input choices of INTERFACE.md §1 and my forecasts added. Every blank is filled. Under rule 20 it is committed now and not changed. **One change only is allowed for:** if judging research rules tonight that the table's wording of CLOSE governs, I change that one line of the wrapper, gate it again, and name the new sha here.

**Changed once, on 25 Dec 2026 at 20:00 ET, before the 07:30 mark of rule 20, and said here in full.** Judging research ruled at 18:27 that my CLOSE stands as gated, so the change I had allowed for did not come. It also invited one addition, which I made: the wrapper now hands `BESIDE = {"understood": …}`, the same sum as V taken over every line of the song (read_lines' `und`), reported beside V with no verdict. That is one line of code and a docstring entry; V, STATE, CLOSE, the routes and the constants are untouched, and the wrapper was gated again. **The wrapper is now sha256 d63fffb1f6fb… (it was 66bb45a75907…), on branch formulas.** No forecast below was changed; one was added, under "Forecasts beyond the template", for the new reading. No instrument was read between the two versions.

Written by: the formulas window, on 25 Dec 2026, 14:32 ET, at commit 65efd6c7 of the module (branch formulas; reports/formulas/ideas/wrapper_formulas.py, sha256 66bb45a75907…; CONFORMS_formulas.txt and CONSTANTS_formulas.json beside this file).

**What I read to write this, and what I did not.**
- Read: RULES.md here and in ../P5_parting (the families as described in words); the template; INTERFACE.md; the pair labels alone (the eight entries of P1_pairs: built_as, equal, differ).
- Not read: any instrument song's notes; parting.json; either builder's code; any reading; judging research's FORECAST.md.
- **Run:** my own wrapper on songs I made up myself, by my own rule and seed (stepwise lines of seven notes, eight lines; kept outside the repository). The forecasts below that carry numbers come from those. They are my listener on my songs, not on the instruments.

- **The system's module and what V(song) is:**
  - The module is reports/formulas/ideas/wrapper_formulas.py, a thin wrapper over read_lines.py and plain_listener_check.py beside it.
  - **V is "understood late", in bits. Sign: higher is better.**
  - Exactly: the plain listener hears the told lines once from nothing; line i costs Paid(i). It hears them again starting from only what foretold rightly at least once in the first hearing; line i then costs N(i). V is the sum of Paid(i) − N(i) over the lines from index floor(n/2) on.
  - **No budget is used in V.** I have not sized it. ONE_PAGE says the aim is to be read under a budget, and V alone is not that.
- **Input choices (INTERFACE.md §1):**
  - **Line ends:** told (adapters.sound). Alone my listener does not find them.
  - **Silences:** not heard.
  - **Pitch:** a place in the tune's own frame: the rank of the pitch, cents rounded to the cent, among the pitches the whole tune uses. No key, no scale, no reference note. The frame is taken from the whole tune before listening.
  - **Length:** seconds rounded to the thousandth. A note is its place and its length together, and a line is the smallest thing heard as returning.
  - **Switches, frozen in CONSTANTS_formulas.json:** the moved figure on (charged always); likeness in part on; families on. No chance is used.
- **Counted verdicts (K):** P1 and P3. K = 2, α for P3 = .05/2 = .025. P2 and P6 are reported only; no claim is made for them. P6b is not counted.
- **P1:**
  - **Does the system declare STATE?** Yes.
  - **What is in it, with units:** the figures held (each by its own name: a line as places and lengths, least under its changes); the room at each size of 2, 4, 8 and 16 lines (each kind by its name, with the forms heard, pitches in semitones above MIDI 54, lengths in beats to the thousandth); the open nest (which sizes are open, and how many lines in); the frame (the pitches heard); the rest (a pitch, and how clearly, to six places); the readiness counts (two whole numbers).
  - **τ:** 0.05, the default.
  - **Plainly:** after four lines my listener has put nothing down, so its state holds the four lines whole. Two beginnings share a state only if they are the same notes. So P1 can catch this wrapper only on the identical control, and only if it is not deterministic. It is counted, but it is a weak test of this system, and I say so before the reading.
  - **Pair forecasts, from the labels alone:**

    | Pair | Built as | Forecast | Reason in my state |
    |---|---|---|---|
    | B01/B04 | identical (control) | **metamer** | the same notes give the same room |
    | B01/B02 | same endings, other interiors | not a metamer | other notes are other figures; my listener hears no degree, so equal endings by degree are nothing to it |
    | B03/B04 | lines 2 and 3 swapped | not a metamer | the pairs of lines held at size 2, and the four at size 4, are other units |
    | B04/B05 | last note of line 4: 1 or 5 | not a metamer | line 4 is another figure; the rest may be another pitch |
    | B04/B06 | same pitches, other rhythm | not a metamer | a note is place and length together, so every figure differs |
    | B07/B08 | both closed at line 4, other history | not a metamer | "closed" by degree is not in my state; the figures differ |
    | B09/B10 | both three open at line 4, other history | not a metamer | the same: that open count is not mine; my nest is open by the count of lines alone |
    | B11/B12 | same degrees, line 3 an octave up | not a metamer | line 3 sits at other places in the frame, and the frame holds more pitches |
  - **A forecast of the rows themselves:** V will be near zero on almost every one of the 144 songs (see "the first family" below), so the rows will lie close together, and the reader's division by the median gap may make small gaps look large.
- **P2:** does the system claim its verdict is a sum of a tune part and a time part? **No.** A figure is pitch and length together.
  - **Forecast:** at least one failure of single cancellation. On these songs V is the small leavings of chance likeness between lines, and nothing in it orders tunes the same way under every rhythm.
- **P3:** does the system supply CLOSE? **Yes.** It is by the count alone: of the sizes (2, 4, 8, 16 lines) open before line t, the share that line t closes. It reads no note.
  - **Declared memory span in lines: 16** (the largest unit the listener holds; the reader takes 8 as its top).
  - **Forecast:** d′ near zero, between −0.3 and +0.3. The generator's phrases are 2, 3 or 4 lines and may start mid-phrase; my listener is told doublings and counts from the first line. It will read low, as judging research has said a listener told doublings would.
- **P6:** does the system claim a one-way quantity? **No.** ONE_PAGE line 10: the arrow is a property of a tune and not a law (my second made-up song reads cheaper backwards).
  - **Forecast, not a claim:** on songs with whole returns V reads higher backwards, and higher with the line order reversed, more often than lower (20 of 24 of my own made-up songs, each way).
- **What a forbidden outcome would mean for the system, in one line each:**
  - **P1:** two beginnings of equal declared state whose rows part by more than τ would mean the same notes read two ways: the wrapper is not deterministic, which would be a fault in the code.
  - **P3:** d′ above the ceiling would mean CLOSE reads something of the lines. It reads only the count, so that too would be a fault in the code, or in what the count carries under G.

## Forecasts beyond the template, written before any reading

**The first family (the 400 songs of P1, P2, P3 and P6).** RULES.md says only 14 of them repeat a line.
- **V will be near zero on almost all of them:** below 2 bits on at least nine in ten. Understood late is made by lines that come back; a song of eight fresh lines gives it almost nothing (median 0.6 bits on forty of my own).
- **Paid will be large and nearly the same from song to song** (about 230 bits on mine), because every line is paid whole.

**The reading beside V, "understood" (whole song), forecast before the reading; it carries no verdict.**
- First family: near zero on almost every song, as V is (a median 0.9 bits on forty of my own songs of eight fresh lines).
- RETURN: whole returns highest, changed early and changed late a little below and equal to each other, none near zero (55, 50, 50 and 1 on my own).
- MOVE: high and nearly equal for the exact copy, the scale step and the octave; **near zero for the chromatic copy, as for fresh lines** (118, 123, 132; 1 and 1 on my own).
- ORDER: high in every order, highest where the second half is the first again (115 on my own), which is the order V reads near zero.
- TEMPO: still, exactly.

**What V rewards, said plainly before the reading.**
- Near nothing for a song with no returns, and for a loop.
- **Near nothing also for a song whose second half only returns to its first half** (A B C D A B C D: 2.4 bits on mine; A B A C A B A D with whole returns: 0.4). A return is cheap the first time it is heard, so a second hearing has little left to spare on it.
- Large only when the second half brings new lines and repeats them within the second half (A A B B C C D D: 48; A B A B C D C D: 55).
- **So on the RETURN family I forecast V near zero at every level, whole returns no higher than none.** Paid will part the levels where V does not.

**The routes, on the parting families** (my routes are read as they are: bits, for the whole song; not per second and not per note).

| Family | My forecast |
|---|---|
| MOVE | Paid: exact copy lowest; one scale step up a little above it; the octave above that; **the chromatic copy as dear as fresh lines.** My places are ranks in the tune's own frame, so a copy two semitones up brings new pitches between the old ones and is no longer the same figure moved. Learned and Held follow Paid. |
| RETURN | Paid, Learned and Held: whole returns lowest; changed early and changed late equal to within a few bits (my price does not know which note changed); none highest. |
| TEMPO | **Still, exactly,** on Paid, Learned, Held and V. A length is only ever compared with another length in the same song. |
| ORDER | V: high where a kind and its return are both in the second half (paired, and nested by pairs); near zero where the second half is the first again (rotated). Paid: lowest for rotated. |
| REST | **My rest follows the degree the lines end on, not the degree of the long notes,** when the two differ (12 of 12 of my own songs, both ways round). |

**Where I expect a claim of sameness to break, said now.**
- **R2, my Paid against test songs' L, at MOVE's chromatic contrast.** Their events are intervals, so a chromatic copy is the same events and their cost should fall. Mine will not fall. If the base is the fresh variant, theirs moves down and mine stands still or rises a little: a forbidden outcome for the sameness, which I forecast.
- **R5, my rest against research vectors' rest, on the REST songs where long notes and line ends sit on different degrees,** if their rest follows length. I forecast agreement below 90% there.

Under RULES.md: read once; never changed after reading; a fault in code keeps the first run of record.
