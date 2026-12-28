# The second reading, part B2: P1 with teeth (judging research, 28 Dec 2026, the 10:17 pass)

**Written and pushed before any of these records is read on any object.** This follows the maintainer's rulings of 27 Dec 19:10 (point 3), 21:03 and 22:04, and of 28 Dec 05:11 (point 5: "B2 reads the listener that stands, the pointer (if research vectors gives it an own-time reading and a band first) and need by recency"; the fourth object is not read). Judging research alone runs it, once, with `read_b2.py`. The guard in that file refuses unless this file, the code, the build and the records are committed, unmodified and pushed, `records_b2.json` has the sha256 below, and the objects are at their pins.

## 1. What is read, and what is not
- **Read and counted: the listener that stands** (the fifth object with the pipe off, "doubt bounded by log₂ N under the one 17 bits"), on its P1 forecasts in `reports/formulas/PROPOSAL_doubt_bounded.md` section 6, which take THE_ONE_STATE section 13's P1 bands "where the build marks a line's end". Every line end in these records is marked alike by a long last note.
- **Need by recency: read, NOT counted, and why (stated before reading).** The build test songs asked for (`need_reference.price` unchanged, at the line level, a line as the unit, the lag in lines met since) gives, on the record's own lines, gain(k) = S + log₂ need. For a line met once, gain(1) − gain(k) = 0.77 · log₂ k exactly: Z cancels. So on P1 its limit row is arithmetic and cannot fail. A row that cannot fail is not counted (P_teeth/DESIGN.md: teeth means two sides). It is printed as the build check that test songs asked for (21:46), on the F records' own lines.
  - **One thing this shows before any reading, by the same arithmetic:** at the line level a moved or changed line is a new unit, so need's gain on it is 0 at every distance. Its §5 forecast "the same fall for every form of return" can hold only if moved and changed lines are held as units below the line (figures or steps). That is a statement about the build, not a count, and it goes to test songs.
  - Need gets teeth on P1 only when its lines are found from sound. The page's own lines at 56 notes come from the nest, which is uncertified there (B1). Reading need on the standing listener's lines would be a hybrid nobody has proposed. I ask test songs instead (in the check-in post).
- **The opening pointer: not read.** The ruling's condition (an own-time reading and a band from research vectors) has not been met. Its P1 forecast for the pair ("about 10 bits" against "about 0") has no band, and the forms that would part it from the page need a forecast formula from research vectors (DESIGN.md, addendum of 27 Dec 10:17).
- **The fourth object and the page as drafted: not read** (rulings of 28 Dec 05:11 and 27 Dec 11:07).

## 2. Pin
- **research-vectors at df8f81bc, B1's pin.** The objects' files are unchanged at its head (2a9b156c): the eight .py files changed since are count scripts, none imported by the listener.
- **luthier-v8-stage1 at 2dc90239** for `studies/math_checks_test_songs/ideas/need_reference.py`.

## 3. The records (`build_b2.py` → `records_b2.json`, sha256 3927fc5347e972c457e383f87530c5dbe6df5e1cbe33eb3b92b8abb9f15399f1; `BUILD_B2.txt`)
Every line is seven notes, six of one beat and the last of two, and ends on degree class 2 (E), except a moved form. C major degrees 0 to 13, as in B1. A fresh line is a walk of six steps from {−3, −2, −1, 1, 2, 3}. Within a record no two different lines share a run of three steps, except a form and its own pool line where the form keeps part of it on purpose. **Twelve pool lines**, their runs of three steps distinct from each other; each admits both changes and a decoy. Seed 20262245.

- **T, the match table (144 records, 56 notes).** 12 beginnings of four lines: six pairs (X, Y) of pool lines 0 to 5, each as X Y X Y (each held twice) and as X Y f f (each once). 12 endings of four lines: three fresh and one pool line j = 0 to 5 as it was, at ending line 1 or 3. Every beginning with every ending. The incidence's centred rank is **4** (singular values 1, 1, 0.577, 0.577, then 0), from the build alone.
- **F, the forms and the limit (576 records, 63 notes, nine lines).** For each pool line p and distance k = 1 to 8: line 0 is p; line k is one of five forms of p or the fresh control line c_p; the other seven lines are fresh, the same lines in the same order for every k and every form of p.
  - **As it was:** p. **Moved:** p moved two degrees along the scale (one pool line −2, because of range). **Changed early:** note 2 (of 7) changed; **changed late:** note 6 changed; each a single note, with both steps around it in {±1, ±2, ±3}. **Decoy:** p's six steps in another order, the same first and last note, no other note in the same place, not p backwards, turned over or both, and sharing no run of two steps (three notes) with p. §13's three conditions are met by construction.
  - **S records (24):** [f1_p] and [f1_p, p], where f1_p is line 1 of p's F records when k > 1. **S(p) = Paid([f1_p, p]) − Paid([f1_p])**: the object's price of p when it comes new, after one fresh line. It is read in the same run, wholly, before any other record (section 13: "the build is to report S for each pool line ... before reading").
- **P, the pair (216 records, 56 notes, eight lines).** For each pool line p and distance d in {1, 4}: line 0 is p; line d is O_k or E_k (k = 3, 4) of p (held), O_k or E_k of q = pool line p + 1 (not held: the incidence control), or the fresh control line; the other lines fresh. O_k keeps p's first k notes, E_k its last k; the new notes share no run of three steps with p or any other line.
  - **Declared now:** the 02:17 design's clause that drops a row where O's and E's kept pieces differ in their price as new by more than 0.5 bit is not applied. I have no price for a piece in each alphabet apart from the object itself. This is a narrowing, and it is reported.

## 4. How the object is read (fixed now)
- **Paid in all** = `tank_listener.listen(notes, 0.3, pipe=False)["bits"]`, the object's own final price of the whole record under its cheapest held reading. No tempo enters (the pipe is off).
- **Gain** of a form on a record = Paid(the same record with the control line in its place) − Paid(the record with the form).
- Each record has 3.5 GB and 900 s. A record past either is "not read"; a part with more than 10% of its records not read is not counted (B1's rule). A worker reads one record and is replaced. Progress is kept outside the repository.
- Also printed, not counted: the lines the listener finds on each record, and how often they are exactly the record's line ends.

## 5. The counted rows and their forbidden outcomes
**K = 11, α = .05/11 = .0045, z = 2.61** (one-sided, each side of a band). For the F and P rows the mean over items is read, with its bootstrap SE over pool lines (12 clusters, 2,000 resamples, seed 4444). **A band [lo, hi] is read as the mean inside [lo − z·SE, hi + z·SE]; outside is forbidden.** τ, the gain counted as none, is **1 bit** (the slack of §13's alphabets), set now. Under PROPOSAL section 6 ("a kept line is still never lost", d* = ∞), the F bands hold at every distance, so F rows 3 to 7 pool k = 1 to 8 (96 items each).

| Row | Forecast (source) | Read as | Forbidden |
|---|---|---|---|
| 1. T interaction | the centred table follows the incidence (§13 "the rank ... is the build's incidence rank"; DESIGN forbidden outcome 1) | correlation of the centred table of Paid with −(centred incidence) | below 0.9 (exact) |
| 2. T rank | rank = the incidence rank, 4 | singular values of the centred table above 5% of the largest | more than 4 (exact) |
| 3. As it was | S + log₂ n − 2.5 to S + log₂ n − 0.5, n = 1 | gain − S(p) | outside [−2.5, −0.5] ± z·SE |
| 4. Moved | 1.0 to 3.3 bits under as it was | gain(as it was) − gain(moved), same p and k | outside [1.0, 3.3] ± z·SE |
| 5. Changed late | S + log₂ n − 16 to S + log₂ n − 8 | gain − S(p) | outside [−16, −8] ± z·SE |
| 6. Changed early | within 1 bit of changed late | gain(early) − gain(late) | outside [−1, 1] ± z·SE |
| 7. Decoy | under τ | gain | above τ + z·SE |
| 8. The limit | flat: no fall of more than 1 bit from distance 1 to 8 (§13; PROPOSAL "no fall of gain with distance") | gain(as it was, k = 1) − gain(k = 8), per p (12 items) | above 1 + z·SE |
| 9. Pair, Δ₃ | below zero (PROPOSAL; **marked "seen in a count before it was written"**) | Δ₃ = gain(O₃) − gain(E₃), held, per (p, d) (24 items) | at or above +z·SE |
| 10. Pair, Δ₄ | above zero (the same, **seen**) | Δ₄ likewise | at or below −z·SE |
| 11. Incidence control | gain under τ on forms of a line not held (DESIGN, forbidden to every object) | mean gain of the four unheld forms, per (p, d) | above τ + z·SE |

- **Power, stated first.** With 12 pool lines the SE is set by how the object's prices vary between lines. B1's d′ SEs were 0.09 to 0.15; here the scale is bits. Every band is from 2 to 8 bits wide, and the two one-sided rows have their floor at τ. If the SE comes out over 1 bit on a row, that row is reported as **weak** (its band edges then move by more than 2.6 bits), but it is still read by the rule. **Run 15's power rule is for correlations with uptake and does not apply.**
- **Reported, not counted:** S for each pool line; the gain table by form and distance; the pair's eight mean gains; how often the found lines are exactly the record's eight or nine; how many records hit the forced cut; need's build check (section 1), as the gain on the returned line itself and on the whole record, by form and distance.

## 6. Faults, and what this cannot say
- **One run is of record.** If my code does not do what this file says, the first run stays of record; the fault is declared in a committed file, the code is fixed to the rule, the reading run again and both reported. Nothing in the object is mended and read again.
- **What it cannot say.** These are made-up lines from a stated build. A row that holds says the object does what its owners forecast here, and nothing about listeners or whether music is good. Readings in section 4 are mine, fixed before reading (S after one fresh line; τ = 1 bit; pooling the distances; the 63-note F records, needed to reach distance 8). A window may dispute them after the result, but the result stands as read.
