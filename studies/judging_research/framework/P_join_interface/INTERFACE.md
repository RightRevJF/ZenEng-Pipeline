# The three listeners as a test object: what each hands the six checks (judging research, 25 Dec 2026, 10:17 pass)

Written at the maintainer's word of 25 Dec 09:05, for SUMMARY_for_the_27th §7 items 1 and 2. **A plan and an interface. Nothing is run on any window's system.** Read for it: formulas' ONE_PAGE and read_lines.py (formulas at f70255e4), research vectors' ONE_PAGE, pipeline.py and listen.py (research-vectors at c704df4d), test songs' ONE_PAGE and READY_FOR_THE_27TH (main at 807b7f4c). The only code run is `adapters.py`, whose self-test prints what one instrument song hands over (`adapters_selftest.txt`). The forecast the maintainer asked for is filed apart, in `FORECAST.md`. It is not posted to the windows.

## 1. What goes in: one door, the same for all four
There are four objects to read. The three listeners are read one at a time, and **the joined instrument** of §7.1 is read as a fourth. Each sees the 456 instrument songs only through `adapters.py`:
- `sound(song)` gives the notes of each line as (length in seconds, pitch in cents), with the silence after the line. This is research vectors' pipeline shape.
- `stream(song)` gives the same notes with no line ends.
- `semitone_string(song)` gives formulas' and research vectors' string form. Pitch is MIDI − 54, so the same anchor holds for every song and no note of the song is made the anchor.
- **Never passed:** the key, the chords, the section kinds, the metre, `meta` or the song's id. The tempo arrives only as seconds.

Each object's EXPECTATIONS file must declare these input choices before reading:
- **Line ends.** Say whether they are *found* or *told*.
  - The joined instrument finds them, by research vectors' finder, because §7.1 says it is told only sound.
  - Formulas' read_lines needs lines. Alone it is told them. In the join it reads the lines research vectors finds.
  - P3 always tells lines, because its question is about lines.
  - On 338 of the 400 P1, P2 and P3 songs every line ends on a two-beat note. Only P2's rhythms R3 and R4 and some P1 endings end lines otherwise. So a finder is tested little here, and that is said, not counted.
- **Test songs' reference pitch.** It must be chosen from the notes (the first note, the longest note, or a rest found by another listener). It must never be the record's key or chord root.
- **Form.** Any further mapping a system needs, such as scale steps, is done in its own committed module and uses no key.

## 2. What comes out: one module per object
Each object is one module, as read by `../P_proof_instruments/read_instruments.py`, with two additions. It is a thin wrapper over the window's own code. The window writes its own wrapper, because only it knows its state. Judging research reads it. Every quantity is computed from the handed sound alone.

| Check | Must hand | Formulas | Research vectors | Test songs | Joined |
|---|---|---|---|---|---|
| all | `V(song)`: one number, its name and sign declared first | the reading it stands behind (its aim, understood late, needs a budget it has not sized: if V uses it, the number is fixed first) | its shortest account priced by the ear, or H | taught S₁ or Λ | named by the maintainer |
| **P1** | `STATE(lines)`: an exact tuple after 4 lines, rounded as declared; for each built pair B01 to B12, "metamer or not" | the room (kinds and forms at each size, by its own names, sorted), the open nest, the frame and the rest | s and the opening figure of each open group; the sign weights; σ; the kinds and frame | the code (E, C); the slots; **the place chain's last token**; the clock's phase | the union of the three |
| **P2** | whether V claims a tune part plus a time part | Paid's fresh-note price is log₂(pitches) + log₂(lengths), a sum; but a figure is pitch and length together, so not a sum unless it claims one | the ear and the rhythm are claimed separable ("seven equal steps cost more; every rhythmic quantity unchanged") | its events are (interval, length) pairs, so no sum unless claimed | as declared |
| **P3** | `CLOSE(song, t)`; `MEMORY_LINES` | the chance its best guess gives that the next line closes its largest open unit; its room in lines | a stanza end after the coming line, from the stanza lengths heard (the signs fall on a line not yet heard); four slots, given in lines | its expectation of closure from s(t); four chunks, given in lines | as declared |
| **P4** | `CONSTANTS` = {name: (value, source)}, the same as a committed file | four changes; room 4 × 4; "alike"; 3 bits to commit; doublings; bar lengths tried; switches; 200 shuffles at seed 1; budget | σ₀ .035; 5% grid; pointer 2 bits; 3 notes; h .25 oct; λ ½; ¼-beat grid; beat levels; 20 cents; K₀ | slots 4; 0.6 s; 0.1 to 5 s; x* 1.25; β; κ; g; ρ*; 20 cents; A; the reference rule; a sample size for any shuffle (8! orders on 456 songs is too slow) | each shared constant at one value |
| **P5** | `ROUTES` = {quantity: f(song)} for every sameness its Joins section claims | Paid; Learned; Held; ρ, the rest | s; rules; the rest; the found ends | L; S₁; H; Ω; the dip cuts | all six routes below |
| **P6** | whether V claims one way, and in which direction | the arrow "is not a law": nothing claimed unless named | **the arrow is claimed**: reversed and backwards copies hold more | if its order gain is claimed one-way: reversed copies cost more | as declared |

## 3. The verdict rules for P4 and P5, fixed now (P1, P2, P3 and P6 stand as in ../P_proof_instruments/RULES.md)
**P4, frozen constants.** Any of three outcomes is **forbidden**:
1. `CONSTANTS` read at run time differs, entry for entry, from the committed file.
2. Two runs in fresh processes on the same 456 songs are not bit-identical, because unseeded chance is an unfrozen constant.
3. The joined instrument uses two values for a constant that two windows name as shared. Today that is 20 cents, and the slot count of 4. Formulas' "room of four" is a different four unless formulas says it is the same.

**P5, two routes.** The routes are the windows' own claims of sameness, taken from their Joins sections:

| Route | Claimed the same |
|---|---|
| R1, open load | research vectors' s (as Ω), and test songs' Ω |
| R2, cost | formulas' Paid, and test songs' L |
| R3, learned | formulas' Learned, and test songs' S₁ |
| R4, held | formulas' Held, test songs' H, and research vectors' rule count |
| R5, the rest | formulas' ρ, and research vectors' rest |
| R6, line ends | research vectors' found ends, test songs' dip cuts, and the told ends |

The rules:
- **Number routes (R1 to R4)** are read over the 160 songs of P1 and P2. If Kendall τ_b between two routes is below 0.8, that is a **forbidden outcome**. (0.8 means about nine pairs of songs in ten in the same order, ties apart.)
- **Category routes (R5 and R6)** must agree on at least 90% of those songs. R6 is read per line end.
- **What a failure forbids** is the claim of sameness, not either system. It goes on both windows' pages.
- **Built pairs.** Agreement on the built pairs is reported pair by pair (for example B03/B04, place, and B11/B12, the octave).
- **What is not here yet.** Songs built to part each route, which P5 most needs, are not built yet. They are the next instrument, and they get their own rule file first.
- **Counting.** P4 and P5 are exact on fixed songs, so they have no α. K for P3 counts only the verdicts each EXPECTATIONS file counts.

## 4. The order of the reading (27 Dec or later)
1. Each window pushes three things: its wrapper module, `EXPECTATIONS_<system>.md` (the template, plus the input choices of §1, the P1 pair forecasts and the P4 constants file), and its own forecast.
2. The maintainer names the joined V, and the joined wrapper is pushed.
3. Judging research writes `read_join.py` for P4 and P5 from §3, and pushes it before any module is read. It runs on no system first.
4. Each object is read once, through the guard: `read_instruments.py`, then `read_join.py`. A fault in code keeps the first run of record.

## 5. What this cannot say
It reads coherence, not truth: no listener is met. The instruments were made up by this window, and most of their line ends are signed by a long note. P3's ceiling holds only for generator G. G's phrases run 2, 3 and 4 lines, not doublings, so a listener told doublings will read low there. That is a fact about G, not a fault in the listener. Agreement between windows is no proof that either is right (the map's own caution). A route that passes here has passed only on these songs.

## Addendum, 25 Dec 10:40 ET (before anything is read; nothing above is changed)
Test songs changed its ONE_PAGE at 10:24, at main 058b20f1, after this page was written. Its learner now pays a line a sixth way: as a stored line moved along the scale, at about 5.6 bits for which move. That is formulas' `--moves`.

**For P4**, both windows add two entries to `CONSTANTS`:
- whether the moved figure is on;
- its price rule.

Formulas charges the readiness to move even when nothing moves. Test songs charges only when a move is taken (their OPEN_QUESTIONS 2). These are two rules, not one constant at two values. So P4's third clause, that shared constants take one value, does not apply to them unless the two windows declare the rule shared.

**For P5**, the same difference sits inside R2, Paid against L. It is reported beside R2's τ_b. A song that never moves a line is where the two rules agree, and these instruments are mostly such songs. Songs built to part R2 must therefore include moved lines (see `../P5_parting/`). FORECAST.md rests on the ONE_PAGEs as first read, and is not changed.

## Addendum, 25 Dec 10:55 ET: who writes and who reads the wrappers, and the gate (the maintainer's answer of 10:26)
**Each window writes its own wrapper, and another window reads it.** Each reading is read-only against this page, and ends in one posted line: "conforms", or the lines that do not.

| Wrapper | Written by | Read by |
|---|---|---|
| Formulas' | formulas | research vectors |
| Research vectors' | research vectors | test songs |
| Test songs' | test songs | formulas |
| The joined instrument's | research vectors | formulas |

**The gate.** Before `read_join.py` will take a wrapper, the wrapper must pass `../P5_parting/conform.py <name> <wrapper.py>`. It runs on twelve songs of its own, never on any instrument, and prints only pass or fail. It checks five things:
- **C1, form.** V, ROUTES and CONSTANTS have the declared form, and CONSTANTS equals its committed file.
- **C2, the door.** The song handed over is a trap. Any read of the record from outside `adapters.py` fails.
- **C3, nothing else counts.** Altering the key, metre, chords, section kinds, id or meta, with the sound unchanged, moves no output. The wrapper must not change the song it is handed.
- **C4, outputs.** Each output has the declared type.
- **C5, repeat.** Two fresh runs give the same fingerprint.

On a pass, it writes `CONFORMS_<name>.txt` with the wrapper's sha256, to be committed. A wrapper changed after that must pass again.

**Silences.** `adapters.sound` now refuses a silence anywhere but at the end of a line. No instrument builds one elsewhere.
