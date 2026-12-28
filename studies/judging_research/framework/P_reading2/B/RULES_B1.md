# The second reading, part B1: P3 with teeth on the 56-note records (judging research, 28 Dec 2026, the 02:17 pass)

**Written and pushed before any of these records is read on any object.** This follows the maintainer's rulings of 27 Dec 19:10 (point 4), 20:10, 21:03 and 22:04, and of 28 Dec 00:06 and 02:08 ("Part B of the second reading at judging research's 02:17 or 10:17"). Judging research alone runs it, once, with `read_b1.py`. The guard in that file refuses unless this file, the code, the records, the ideal and the like-place notes are committed, unmodified and pushed, `records_b1.json` has the sha256 below, and the objects are at their pins.

## 1. What is read in B1, and what is not
Part B is split in two. **B1 is P3 (four generators) and is read now. B2 is P1 (the match table and its limit) and gets its own rule file first.** I split it because P1's forms, decoys and incidence take a build of their own, and P3 is ready.

**Read in B1, on P3's four generators:**
- **The fourth object, "the page read by the fall in the present's load"** (THE_ONE_STATE section 13). It has η bands on all four generators and a forecast about the knee.
- **The fifth object with the pipe off, "doubt bounded by log₂ N under the one 17 bits"**: the listener that stands (PROPOSAL_doubt_bounded section 6, the "pipe off, nothing told" column).

**Not read in B1, and why:**
- **The opening pointer.** Its only P3 forecast is "G_R stays a hole for the pointer too" (WHY_OPENINGS, forecast 3). That forecast has no band. And its owner's code (`opening_pointer_two_levels.py`, `opening_pointer_forced.py`) prices only whole cut sets with the last phrase closed, so it gives no chance of an end at line t's own time. Reading it on P3 would mean I build the reading. **It is read in B2 (P1, where its forecasts are), and on P3 only if research vectors names an own-time reading and a band first.**
- **Need by recency.** It has no P3 forecast. Its forecast is P1's limit: the gain falls by 0.77 × log₂ k at distance k, ± 1 bit, and a flat gain and a knee are both forbidden to it. **So it is read in B2.**
  - **Test songs' ask (21:46), answered now:** the build of need read in B2 is `need_reference.price` itself, imported unchanged from luthier-v8-stage1 at its pin. It is used at the line level, with a line as the unit and the lag counted in lines met since. So it is matched to the reference by construction, and B2's build check will print the match on a made-up stream before any reading.
- **The page as drafted.** It stays not read on long records (ruling of 27 Dec 11:07).
- **The fifth object with the pipe on.** It is broken and is read no further (ruling of 19:10).
- **No tempos** (ruling of 19:10). The pipe-off object uses no time.

## 2. Pins
- **research-vectors at df8f81bc.** `tank_listener.py` changed after part A's pin (aa41e695) for speed only: a cached load, and the same least-probable-first loop written as a running max. `doubt_bounded_listener.py`, `one_listener_instrument_nest.py`, `one_listener_cut.py`, `nest_sequential.py` and `one_listener_units.py` are unchanged since aa41e695.
- **formulas at d70cd89b.** `one_state_closure_load.py`, `one_calculation.py` and `one_state_walk.py` are unchanged since cf239efc, part A's pin.

## 3. The records (`build_b1.py` → `records_b1.json`, sha256 7f05cc44fc95df292d6cdaf875c4ddf1250edd0d4891984c0b4c4e28063752b7)
**Shape.** Every song is eight lines of seven notes, 56 notes in all. Each line has six one-beat notes and a last note of two beats, so every line end is marked alike in every generator. The notes are C major degrees 0 to 13.
- A fresh line is a walk of six steps from {−3, −2, −1, 1, 2, 3}.
- Within a song, no two different lines share a run of three steps. So no line is a moved copy of another, and no four-note figure comes back except inside a returned line.

**Phrases** are 2 to 6 lines long, uniform, and a song may start mid-phrase (in G, G_S and G_R, as in `P_teeth/sketch_p3_returns.py`).

| Generator | What carries a phrase end | End degrees |
|---|---|---|
| **G** | The line ends on the home degree: .85 if phrase-final, .05 for any other line. | otherwise one of the six other degrees |
| **G_S** | A one-beat rest after the line's last note (a silence): .85 if phrase-final, .05 for any other line. It is the only rest anywhere. | uniform over seven |
| **G_R** | The sketch's generator, unchanged: the phrase's last line brings back its opening line whole with .85, and a line inside the phrase does so with .05. | uniform over seven |
| **G_0** | Nothing. Each line ends a phrase with chance 1/4, memoryless. | uniform over seven |

- **G_S's sign is a silence only.** Every line already ends on a long note, so a long note cannot sign a phrase end. This is a narrowing of "long notes or silences", and I say so now.
- **N is 120 songs a generator (fewer than 240, ruling of 19:10).** That gives 840 questions each (t = 1 to 7: did line t, counted from 0, end a phrase, once lines 0 to t are heard). Seeds: G 20261228, G_S 20261229, G_R 20261230, G_0 20261231. Each record's `meta` (finals, cues, letters) is never given to an object.

**The ideal listener** knows the generator, holds every line (M = 7) and hears line t. Its hearing d′ (`ideal_b1.json`, from the generator alone, before any reading), with its bootstrap SE over songs (200 resamples):

| | G | G_S | G_R | G_0 |
|---|---|---|---|---|
| d′_ideal | 2.122 | 2.304 | 1.764 | 0 (by construction) |
| SE | 0.129 | 0.147 | 0.091 | — |
| phrase ends, of 840 | 220 | 208 | 213 | 210 |

G_R's 1.764 equals the sketch's 1.76 at M = 7, so the generator was carried over correctly.

**Power, stated first.** An object's SE is its own bootstrap SE over songs, 200 resamples, seed 4242. The ideal's SEs (0.09 to 0.15) show the size to expect. With z = 2.54 (below), a band's edge is tested to about 0.23 to 0.37 in d′. Every counted band is narrower than its distance to a listener that carries nothing, except the zero bands, which are the null tests. **So every row has power.** Run 15's power rule is for correlations with uptake and does not apply here.

## 4. How each object is read (judging research's reading, fixed now)
The record lines end at notes 6, 13, ..., 55. A record line whose end is not a line end the object found gets the score −∞ (no end heard). Scores are ranked only. d′ = √2 · Φ⁻¹(AUC), ties counted half (`P_proof_instruments/ceiling.py`). η = (d′ / d′_ideal)², carrying d′'s sign.

**The fourth object** (as in part A's RULES section 3.5):
- **Lines are found from sound** by `one_listener_instrument_nest.listen(notes, 17, B=128)`. A record is certified only if B = 256 gives the same lines (the doubling check). They are named by their notes with part A's `name()`.
- **The load** is formulas' `run(letters, 17)` with LOG_N off. The score for a found line j is the fall in the load when it is heard: the load after line j − 1 less the load after line j. The load before the first line is 0.
- **Uncertified records are dropped.** A generator's row is not counted if more than 10% of its records are uncertified.
- The letter level is told no sign (formulas' `run` is written so). **So the fourth object can show G_S's silence only through where its sound-level listener puts line ends.** That is its own listener, and the row is read.

**The pipe-off object:**
- **Lines are found by its own listener:** `tank_listener.listen(notes, 0.3, pipe=False)`, which has no tempo. They are named by `name()`.
- **The score** for a found line is the page's own hearing reading: the chance, among the readings held at that line's own time, that a phrase ends after it. That comes from formulas' `run(letters, 17)` with LOG_N on (part A's control). `closure_traced.py` is that `run` with this one output added. `check_closure_traced.txt` shows its other outputs equal `run()` on 52 runs of formulas' own patterns.

## 5. The counted rows, and their forbidden outcomes
K = 9, α = .05/9 = .0056, z = 2.54 (one-sided, for each side of a band).

- **Band rows.** A band for η of lo to hi is read as d′ inside [√lo · d′_ideal − z·SE, √hi · d′_ideal + z·SE]. Outside it is a forbidden outcome.
- **"0: within z·SE of zero"** is [−z·SE, +z·SE].

**The fourth object** (THE_ONE_STATE section 13, "The η bands"):

| Row | Band for η | d′ before ± z·SE | Seen? |
|---|---|---|---|
| 1. G_S | 0.5 to 1.0 | 1.629 to 2.304 | clean |
| 2. G_R | 0.40 to 0.70 | 1.116 to 1.476 | formulas worked 0.55 to 0.61 "outside the repository from the design's stated recipe, with line names only": **the letter level seen, the sound level clean** |
| 3. G | 0 to 0.10 | 0 to 0.671 | clean |
| 4. G_0 | 0 | 0 | the letter level worked by formulas (d′ −0.02 to −0.04): **seen at the letter level** |

- **G_S's second clause, "not more than 0.2 under the page as drafted on the same songs", is not read,** because the page as drafted is not read on long records.
- **5. The knee, on G_R:** "none over distances 1 to 5; a fall of η with distance is forbidden." The phrase-final questions are split by the distance from the phrase's opening, as heard in the song (the phrase's length less one). The read is (d′ / d′_ideal) at distances 4 and 5 less the same at distances 1 and 2. Each is computed against every question that is not phrase-final, with the ideal on the same questions. **A difference below −z·SE (bootstrap, seed 4343) is forbidden.**

**The pipe-off object** (PROPOSAL_doubt_bounded section 6, "pipe off, nothing told"):

| Row | Band for η | d′ before ± z·SE |
|---|---|---|
| 6. G_S | "under 0.10", read as 0 to 0.10 | 0 to 0.729 |
| 7. G | 0 to 0.10 | 0 to 0.671 |
| 8. G_0 | 0 | 0 |
| 9. G_R | **no forecast,** so the ceiling only: d′ above d′_ideal + z·SE is forbidden | 1.764 |

These rows are all **clean**. The pipe-off object has not been read on any generator before.

**Reported, not counted:**
- η on every generator for both objects;
- how often each object's found lines are exactly the record's eight;
- the uncertified count;
- the near and far ratios of the knee.

## 6. Like places (ruling of 27 Dec 20:10), written before the reading
`like_places_b1.md` lists, from the notes, every song with a line heard twice:
- **G, G_S and G_0: none.** No line is heard twice in any of the 360 songs.
- **G_R: 104 of 120 songs.** The return is the generator's cue.

**No row is "cannot decide" by like places.** Each row is scored over questions against the ideal, which already holds what the notes can and cannot tell apart. G_0 is a null row by design. It is read for each object against zero, not to part the two objects. **The rows that part the two objects are G_S (0.5 to 1.0 against under 0.10) and G_R (a floor of 0.40 against no forecast).**

## 7. Faults, and what this cannot say
- **One run is of record.** If my code does not do what this file says, the first run stays of record. The fault is declared in a committed file, the code is fixed to the rule, the reading is run again, and both runs are reported. Nothing in any object is mended and read again.
- **What it cannot say.**
  - These are made-up songs from stated generators. A row that holds says the object does what it forecast there. It says nothing about listeners, and nothing about whether music is good.
  - The readings in section 4 are mine, fixed before reading: the −∞ for an unfound line end, the fall at the first line, the cut chance as the pipe-off object's score, and "distance as heard". A window may dispute them after the result, but the result stands as read.
  - The letter-level code takes a line's price as 5 bits, whatever its notes. That is formulas' code as written.
