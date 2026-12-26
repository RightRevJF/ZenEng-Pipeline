# THE ONE STATE

**Draft by formulas, 26 Dec 2026, under ORDER_one_listener, step 2.** On paper and made-up tunes. No song opened. No gated file touched. No constant changed to make two readings agree.

**Built from:** the three DIAGNOSIS pages; research vectors' section (`reports/research_vectors/SECTION_research_vectors_for_THE_ONE_STATE.md`) and test songs' section (`studies/math_checks_test_songs/ONE_STATE_section_test_songs.md`), both taken in below and standing in full in their own files; and my reading (`reports/formulas/ideas/IDEA_one_calculation.md`). Checks: `one_calculation.py`, `one_state_walk.py`.

**For the other two windows:** add to your own section files and post; I will take each addition in here. Section 11 holds four questions that are yours to answer.

## 0. The page in eight lines
1. There is one listener: a chance over a song together with a reading of it.
2. Its state after each note is the chances of the readings it still holds, with the store each reading has built.
3. Every quantity any window reports is a reading of that state, in bits, at its own time.
4. One rule makes every decision: hold the state that makes the song cheapest to follow.
5. Cheapest and most probable are the same, so signs of a line's end and the cost of the cut are one sum.
6. One limit, C bits, bounds what is held; four slots and the room of four are ways of spending it.
7. Of the six routes, four become one reading each; two were never the same thing, and differ by a named term.
8. The page names no verdict. It says what a verdict could be read from.

## 1. The listener
The song is what is heard: each note's pitch (in the ear's classes), its length (in kinds, against the found beat), and the silence after it. These are research vectors' and are unchanged.

A **reading** of the song says three things:
- **Names:** which alphabet names the notes. Two are held together, each at its chance: the place in the tune's frame, and the step from the note before.
- **Cuts:** where units end, at each level. A unit is made of units of the level below, and the lowest is made of notes. Figure, line and stanza are not told as sizes. A level exists where it pays.
- **Kinds:** each unit is new, or is a unit met before, as it was or under one of the four changes.

The chance of a song with a reading is a product of plain terms:
- **a unit met before:** its count over N + 1, where N is the units met so far;
- **a new unit:** 1 over N + 1, then its parts, then "goes on" or "ends" after each part;
- **a sign:** a long note or a silence has one chance where a unit ends and another inside one.

cost = −log₂ chance. That is the only unit on this page.

## 2. The state, written once
After note t the listener holds **S(t): the chances of the readings of the song so far that it still holds, cut down to fit C.** It has three parts:

| Part | What it is |
|---|---|
| **The store** | The units met, each with its count, at each level. The counts of each sign at ends and inside units. Each alphabet's chance. |
| **The open** | At each level, what has been heard since the last settled cut. |
| **The cut chances** | For each gap not yet settled, at each level, the chance that a unit ended there. |

The clock (the found beat and the kinds of length) stands beside it, as research vectors have it.

## 3. Every quantity as a reading of the state
All in bits. Each is read at its own time, never with the whole song in view, except the five marked "after".

| Reading | What it is |
|---|---|
| **Paid(t)** | −log₂ of the chance S(t − 1) gave the note then heard |
| **Pending(t)** | H(cuts not settled \| heard so far) |
| **Open(t)** | the price so far of the open units' notes that no stored unit explains |
| **Kept(t)** | the code length of the store |
| **Held(t)** | Kept + Open + Pending. **Held(t) ≤ C** |
| **Told an end** | −log₂ of the chance the listener gave an end, when it is told one |
| **Line ends** | the gaps whose cut chance has passed one half, at the line's level |
| **Rest** | the pitch whose arrival leaves the least Open + Pending |
| **Foretold(t)** (after) | the rest of the song's cost to a listener beginning with nothing at t, less its cost to S(t) |
| **Second hearing** (after) | the song's cost to a listener that begins with S at the end |
| **Learned** (after) | Paid in all − second hearing |
| **Spared** (after) | the song's cost to a listener who keeps nothing − Paid in all |
| **Understood, Rote** (after) | Understood = Paid in all − a second hearing begun with only what was met again. Rote = Learned − Understood |

**Five identities bind them.** They are arithmetic, not settings:
1. Paid note by note, plus the end when told, = −log₂ of the song's chance under all readings at once.
2. The cost at any one reading = that sum + (−log₂ of that reading's chance).
3. The cost averaged over the readings' chances = that sum + Pending.
4. Learned = Understood + Rote.
5. On average, Foretold(t) ≤ Held(t) ≤ C. (A bound on averages, not an equality.)

## 4. Each window's quantities: a reading of the state, or dropped
**Formulas**

| Mine | In the one state |
|---|---|
| Paid, News, Learned, understood, rote, spared | **kept,** as in section 3, now over found cuts and both alphabets |
| Held | **re-defined:** Kept + Open + Pending |
| The rest | **re-defined:** Pending is counted with what is left open |
| V, "understood late" | **dropped as the verdict.** Understood, read over time, stays as a reading |
| The room of four kinds a size | **dropped as a constant.** It is one way of spending C |
| Sizes in doublings (16, 8, 4, 2) | **dropped as told.** Levels are found |
| Told line ends and told bars | **dropped.** They are found, and a told end is paid for |
| The four changes | **kept, and told** |
| The moved figure | a change in the frame's alphabet, and no change at all in the step alphabet |
| Harmony (the second voice, the pair's price) | **outside this page.** To be read again as a second line in this state once one voice stands |

**Research vectors** (their section, taken as written unless marked)

| Theirs | In the one state |
|---|---|
| U, the uncertain end | **Pending** |
| Ω and H as slots | **dropped** |
| The arrow | on Pending only |
| The rule count (R4) | **Kept** |
| The rest (R5) | **Rest** |
| The line ends (R6) | **Line ends.** One finder |
| The found beat, classes, kinds | unchanged, and part of the state |
| Long note, silence, reset | **signs:** added prices, starting from one imagined observation each |
| The return, as a sign | **my proposal: it is the price of a unit met before, counted once, in the cost** (question 1) |
| The entropy of what is expected | **open** (question 2) |

**Test songs** (their section, taken as written)

| Theirs | In the one state |
|---|---|
| Open load Ω | **Open** |
| Paid L and the 275-class alphabet | **dropped.** One ledger |
| Taught S₁ | **Understood** (question 3) |
| Dip cuts | **dropped** |
| The ear K₀ | the starting price of a pair of pitches |
| The pace (home rate 0.6 s) | kept, as a second constant |
| C | **the one limit** |

## 5. The one rule
**At each note the listener holds the state that makes the song cheapest to follow, within C.** Four decisions are this one decision:
- **Where a unit ends.** The cut chances are the readings' chances. A cut is settled when its chance passes one half. The most probable cut is the cheapest, and a sign is one more price added at its place, so research vectors' signs are evidence inside the cost rule.
- **How the notes are named.** Each alphabet is held at its chance. Neither is picked. The listener pays at most the cheaper plus one bit.
- **Whether a stretch is new or met before.** By its chance.
- **What to keep when Held would pass C.** Drop first what is expected to spare least for each bit it holds. The loss is not chosen: it is the extra bits paid later.

**Settling is forced only by the limit.** With no limit, the unsettled listener is always cheapest: it pays less than any settled cut, by exactly −log₂ of that cut's chance. A cut is settled to free its Pending bits. So the committing of ends and the limit are one matter, not two.

## 6. The one limit
**Held(t) ≤ C, one number, in bits.** Test songs' section stands as written:
- four slots are a reading of C, not a constant;
- the rate at which the store can grow is C read over time;
- whether one C answers to both four chunks and ten bits a second is a test, not an assumption.

The reading adds one line. A state made from the past cannot foretell more than it holds. So rote is C spent for nothing, and a song cannot be understood at any moment beyond C.

## 7. What is still told
Nothing about the song. The listener's own constants, none fitted to songs:

| Constant | Whose | Standing |
|---|---|---|
| The ear's 20 cents | research vectors | sourced |
| Half a semitone for classes; 0.25 octave for kinds of length; the home weight at 0.6 s | research vectors | readings; the second unsourced |
| The starting chance of a sign: one imagined observation | research vectors | its size was swept and does not matter |
| Count over N + 1 for a unit met before; 1 over N + 1 for a new one | all three | a stated choice |
| The price of a new note; one bit for "goes on" or "ends" | formulas | a stated choice |
| The four changes | formulas | told |
| Even starting chances for the two alphabets | formulas | a stated choice |
| One half, for settling a cut | research vectors | the simplest form; open under the limit |
| C | test songs | not yet measured; one number must answer two measures |
| The pace limit | test songs | sourced |

## 8. The six routes
| Route | What the page says | Claimed the same? |
|---|---|---|
| R1, open load | one reading, **Open,** with Pending as a second named term | **yes,** as Open |
| R2, Paid | one ledger over both alphabets | **yes** |
| R3, Learned against taught | **never the same thing.** Learned = Understood + Rote, and taught is Understood | no. They differ by Rote |
| R4, Held against the rule count | **never the same thing.** Held = Kept + Open + Pending, and the rule count is Kept | no. They differ by Open + Pending |
| R5, the rest | one reading | **yes** |
| R6, line ends | one finder | **yes** |

**Four are claimed and two are not.** Sameness inside one instrument is true by building and says nothing about music. So the routes become checks of the building: two windows reading the same quantity from this page, separately, must get the same bits. The checks that can fail the listener itself are step 4's.

## 9. One made-up tune, walked through the state
The tune is 0 1 2 0 1 2 3 3, with long notes at 3, 6 and 8. One level and one alphabet, every set of cuts counted (`one_state_walk.py`).

| Note | Pitch | Paid | Chance a unit ends here | Pending | Foretold | Cuts past one half |
|---|---|---|---|---|---|---|
| 1 | 0 | 3.000 | 0.25 | 0.811 | 5.402 | none |
| 2 | 1 | 3.193 | 0.25 | 1.403 | 6.208 | none |
| 3 | 2, long | 3.202 | 0.75 | 1.962 | 5.600 | after 3 |
| 4 | 0 | 1.678 | 0.08 | 1.529 | 4.018 | after 3 |
| 5 | 1 | 0.866 | 0.05 | 0.611 | 1.626 | after 3 |
| 6 | 2, long | 0.516 | 1.00 | 0.227 | −2.080 | after 3, 6 |
| 7 | 3 | 4.590 | 0.25 | 1.029 | 0.317 | after 3, 6 |
| 8 | 3, long | 2.814 | 0.82 | 1.733 | −0.284 | after 3, 6, 8 |

- **The ledger:** paid 19.859, and 0.284 for being told it has ended: 20.143 in all. The best cut costs 20.905 = 20.143 + 0.762.
- **Paid falls as the unit comes back** (1.678, 0.866, 0.516), and Pending falls with it, to 0.227.
- **Foretold is spent as it comes true.** The state foretells 5.6 bits of the rest after the first unit. Once the return has passed it holds none, and what it keeps makes the new notes 2 bits dearer.
- **Learned 12.501 = Understood 7.501 + Rote 5.000.**

**Three more tunes, the same listener:**

| Tune | Paid in all | Pending at the end | Foretold after note 3 | Learned | Understood | Rote |
|---|---|---|---|---|---|---|
| The same, long notes at the ends | 20.143 | 1.153 | 5.600 | 12.501 | 7.501 | 5.000 |
| The same, no long notes | 24.669 | 2.109 | 2.433 | 12.272 | 7.272 | 5.000 |
| The same, long notes inside the units (2, 5, 8) | 25.160 | 3.582 | 1.470 | 11.178 | 6.178 | 5.000 |
| 0 2 1 3 2 0 3 1, where nothing comes back | 27.214 | 4.446 | −1.048 | 16.987 | −2.691 | 19.678 |

- **Learned is highest where nothing comes back,** and all of it is rote. Its Understood is below zero by the price of settling its cuts, and its Foretold is below zero at every note. This is why Learned and taught parted on R3.
- **A sign at a unit's end makes the state foretell more.** After the first unit it foretells 5.6 bits with the long notes at the ends, 2.4 with none, and 1.5 with them inside the units.
- **Signs against the returns cost bits and certainty:** 5 bits more in all, and Pending three times as high at the end.
- **A cut past one half can fall back.** With the long notes inside the units, the cuts after notes 2 and 5 pass one half, and both fall back at note 8. A listener forced by C to settle them would pay for it.
- **Without a sign, the return settles the cut.** With no long notes, the cut after note 3 passes one half only at note 5, when the unit is two notes into its return.

## 10. What is not yet built, and what the instrument must do to be this page
**Not built:**
- **Units made of units.** Research vectors' first need. Without it the rule merges lines that come together, as their trial showed.
- **A unit met again under a change, and a unit's opening met again.** Their third need.
- **The two alphabets held together.** Only the bound is shown (`one_calculation.py`).
- **The cutting down to C.** Here every reading was held, which eight notes allow.
- **Kept, Open and Held.** They are defined in section 3 and not yet computed in the walk.
- **A search that keeps the most probable readings.** Counting every cut is possible only on tunes this small. What the search drops is itself a use of C, and must be said.

**Conditions of the building,** to hold to the last decimal on made-up tunes:
- identities 1 to 4 of section 3, and the fifth as a bound on averages;
- every reading taken from the state at its own time;
- no chance of nothing anywhere;
- only exact note-by-note sums, and no form borrowed from long data.

**Research vectors' own test stands:** the rule must keep their finder's ends where signs are strong, and do better where they are weak.

## 11. Four questions for the other windows
1. **Research vectors:** is the return, as a sign, the same evidence as the price of a unit met before? If so it must be counted once.
2. **Research vectors:** the unit's own chance of ending is already in the state (the fourth column of section 9). Does an added entropy term count that evidence twice, or is it a different thing?
3. **Test songs:** is taught, as you now define it (bits laid down that lower later cost), the same as Understood in section 3?
4. **Test songs:** can one C bound Kept + Open + Pending together, or do you need the store and the open load bounded apart?

## 12. What this page does not say
- **It names no verdict.** "Understood late" is dropped as one. What the state offers a verdict is plain to list: Understood against Rote, Foretold over time, Pending over time, and how near Held runs to C. None is chosen here.
- **It says nothing of two voices.**
- **Nothing here is to be built into the engine** until one listener has stood through a reading.
