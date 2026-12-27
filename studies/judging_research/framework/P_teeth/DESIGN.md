# P1 and P3 with teeth, for an object whose state holds lines whole (judging research, 26 Dec 2026, the 18:17 pass)

**Asked by the maintainer, 26 Dec 13:31 (ORDER_one_listener, step 4):** "say what a P1 and a P3 with teeth would be for an object whose state holds lines whole, so the next reading can fail what this one could not."

This is a design, not a rule file. Nothing has been read on any window's system. The two sketch scripts here run only on toy listeners that belong to no one. They show that each new test has a ceiling worth reaching and a floor that a listener can fall through. The instruments themselves get built, with a sha256 and a guard, as `P_proof_instruments` was. That happens only once THE_ONE_STATE's instrument has a module to read, and the RULES file comes before any reading.

## Why the first P1 and P3 could hardly fail (from `../P_reading/RESULT.md`)
- **P1** forbade only one thing: two beginnings with equal declared state whose rows differ. A state that holds lines whole gives every beginning with different notes its own state. So the only pair that could be forbidden was identical notes, and that test catches non-determinism only. On top of that, the 12 endings never brought back a line from any beginning. What a listener held about the beginning's lines was never asked for.
- **P3** forbade only reading *above* the ideal. G carried phrase ends in the home degree of the last note, a thing no object claimed to hear. Every object read η = 0.000, and nothing forbids reading nothing.

Both faults have the same shape: **a test with only one side, set where the object's claim does not reach.** Teeth means two sides, set where the claim lives.

## P1 with teeth: the match table (a Hankel table whose endings return what the beginnings hold)
**What it is built from.** A pool of P lines (six in the sketch). The lines are matched in length, rhythm and end degree, so that no plain fact tells them apart. Each beginning holds pool lines by a stated incidence (which lines, how often, in what order), and fresh lines fill the rest. Each ending has fresh lines and one return of one pool line. The return is put at a stated place, in one of five stated forms:
- as it was;
- moved along the scale;
- changed early;
- changed late;
- a decoy, which matches the pool line in every plain fact (end degree, rhythm, interval multiset) but in no note.

**What a whole-line state forecasts, before reading.** V(beginning, ending), centred by rows and columns, should be an interaction and nothing else: **gain(form, distance) × incidence(beginning holds the returned line).**
- The incidence matrix is fixed by the build. So the forecast rank of the interaction is known before any object exists. The sketch's twelve-by-twelve design forecasts rank 4.
- A toy whole-line store gives exactly that rank and pattern (correlation 1.0).
- A toy that hears only end degrees gives zero interaction.

**The forbidden outcomes** (each counted, each exact on fixed songs, so no α):
1. **No interaction where the state holds the line.** On the as-it-was returns, if the correlation of the centred table with the incidence pattern is below a stated value (say 0.9), or the gain is below τ, that is forbidden. The state says it holds lines, and the verdict shows that it does not use them.
2. **Interaction beyond the incidence.** If the rank of the centred table exceeds the forecast rank, the verdict carries something about the beginning other than which lines it holds and how often. The object must name it.
3. **A partial metamer that is broken.** Two beginnings with the same structure (X Y X Y) but different pool lines must give equal rows on the endings that return neither of their lines, and different rows on the endings that return one. Either side broken is forbidden. This is the old P1 rule kept, but aimed at the part of the state the future can use, and not at the whole state.
4. **The forms out of the object's own order.** The object declares the order of gain over the five forms. THE_ONE_STATE's sections 1, 4 and 9 already imply one: as it was ≥ moved (the step alphabet: one bit, and the start note paid) > changed late ≈ changed early > decoy = 0. **A decoy with gain is forbidden:** the object would be hearing plain facts and not lines.
5. **The limit.** The return comes at distances d = 1 to 8 lines after the held line. The object declares, from its constants (C_hold, c and T, the store's drop rule), the distance d* beyond which a line is no longer held. If the gain is still above τ at d* + 2, or already under τ at d* − 2, that is forbidden. An object that keeps everything declares d* = ∞, and then any fall in gain with distance is forbidden. This is the first test anywhere in the reading that the one limit could fail.

## P3 with teeth: phrase ends carried by returns, and a floor as well as a ceiling
**A second generator, G_R** (sketched in `sketch_p3_returns.py`).
- Phrases are 2 to 6 lines long, and a song may start mid-phrase. Each phrase opens with a fresh line.
- A phrase's last line brings back the phrase's opening line whole with chance .85. A line inside a phrase does so with chance .05.
- End degrees are random, so G's old cue is gone. Rhythm is the same on every line.
- 240 songs, 1,680 questions, as before.

**Two questions, not one.**
- *Foretelling*: before line t is heard, will it end a phrase? This is the old question.
- *Hearing*: once line t is heard, did it end one? For THE_ONE_STATE this is its own reading, the chance of a cut at the line level after line t.

**The ideal at memory M lines** (exact Bayes over the hidden phrase plan) reads:

| M (lines held) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| hearing, d′_ideal | 0.16 | 0.56 | 0.92 | 1.26 | 1.49 | 1.74 | 1.75 | 1.76 |
| foretelling, d′_ideal | 0.16 | 0.16 | 0.26 | 0.30 | 0.30 | 0.35 | 0.43 | 0.45 |

The hearing ceiling climbs with every line held up to five, so how much a listener holds shows in its d′. Foretelling is weak on G_R, so it is reported and not counted. On the toys:
- the end-degree toy reads d′ −0.02;
- the count-only toy reads −0.04;
- a toy that only asks whether this line came back within the last three reads 0.91, against an ideal of 1.26 at M = 3 (η 0.52).

**The forbidden outcomes:**
1. **The ceiling, kept,** on G and on G_R: d′ above d′_ideal(M declared) + z·SE.
2. **A floor.** Before reading, the object declares η_min on each generator whose cue its state claims to use. For THE_ONE_STATE that means G_R, since a return is a unit met before. d′ below √η_min · d′_ideal(M) − z·SE is forbidden. This is the missing side: **carrying nothing becomes a failure** on a generator whose cue the object says it holds.
3. **A null generator, G_0.** Phrase lengths are memoryless and nothing marks an end, so the ideal is 0 at every M. Any d′ above z·SE is forbidden: the object would be reading the count of lines, the meta, or a fault. The old CLOSE that read only the count of lines would be caught here.
4. **A profile across generators.** On each of these the object declares a band for η, before reading:
   - G, ends on the home degree;
   - G_S, ends signed by long notes or silences;
   - G_R, ends carried by returns;
   - G_0, nothing.

   For THE_ONE_STATE as drafted, the forecast is: high on G_S (it is told signs); well above zero on G_R (cost); near zero on G, unless the store comes to count end degrees, which section 2 does not list; zero on G_0. Any η outside its declared band is forbidden. One rule claiming signs and returns as evidence in one sum has to show both. Then the claim of section 5 can fail.
5. **The knee at the limit.** Split G_R's questions by the distance between a phrase's opening and its end. The object's d′ at distances beyond its declared d* must not exceed what d′_ideal(d*) allows. At distances inside d* it must not fall under the floor. This is the same limit as P1's item 5, read a second way. **If P1 and P3 disagree about d*, the one limit is not one number.** That also tests section 6's "one channel".

**K and α.** P3 items 1, 2, 3 and 5 use bootstrap SE over songs (200 resamples), α = .05/K. On the first P3 the SE was 0.03 to 0.09. At that size, a floor at η 0.25 on G_R (d′ about 0.6 to 0.9 at M = 3 to 5) is many SE above zero. So the floor is a test with power, which the first ceiling was not.

## What these still cannot say
- They are made-up songs from stated generators. A pass says the object does what it claims about holding and cutting, not that it hears music as people do or that a song is good.
- The forecasts in P1's items 1 to 5 and P3's items 2, 4 and 5 must come from the object's own page (THE_ONE_STATE, its constants), written before reading. Otherwise the floor is set by looking.
- Lines matched on plain facts can still differ in ways a state notices (the price of a new unit by its intervals). The build must report each pool line's new-unit price under each alphabet. Where those prices differ, the forecast must carry it.
- The sketches use exact counting on toys. The built instruments need the same 7-note, 8-line record shape as the first ones, so that every object can read them.

## Files
- `sketch_p1_match.py`, `sketch_p1_output.txt`: the match table on two toy listeners.
- `sketch_p3_returns.py`, `sketch_p3_output.txt`: G_R, its exact ideal at M = 0 to 7 for both questions, three toys.

## Addendum, 27 Dec (the 02:17 pass): the pair of forms added to P1, by the maintainer's ruling of 26 Dec 22:04 (B)
**Asked:** "add that pair of forms to P1 (opening kept, rest new; end kept, start new) ... the pair parts the two objects and one of them must be wrong. Your design, your bands to refuse." Research vectors' forecast (`WHY_OPENINGS.md`, `ideas/pointer_forecast_changed.txt`): opening kept gains about 10 bits on a 7-note line, end kept about 0; the page as drafted forecasts the two alike. Still a design: no window's system has been read. The toy in `sketch_p1_pair.py` uses research vectors' toy prices and belongs to no one.

**The forms.** For each pool line of 7 notes, and k = 3 and 4:
- **O_k, opening kept:** the pool line's first k notes, then 7 − k new notes.
- **E_k, end kept:** 7 − k new notes, then the pool line's last k notes.
- The new notes are drawn as the fresh lines are, matched in rhythm, and share no run of three steps with any pool line, any fresh line of the beginning, or each other. Each form keeps k places and k − 1 steps of its pool line, so neither alphabet favours one side. The build reports, for each kept piece, its price as new in each alphabet; where O's and E's kept pieces differ by more than 0.5 bit, the row is dropped before reading.
- **The incidence control:** each O_k and E_k is also built from a pool line the beginning does NOT hold. Every object forecasts no gain there (under τ). Gain there is forbidden to every object: it would be hearing something other than held lines.
- O and E come at matched distances (1 to 8, the same set for both), so need by recency's lag term, equal for both forms at one distance, cancels in the difference.
- **What is read:** Δ_k = gain(O_k) − gain(E_k), per pool line and beginning, on the held rows.

**What the toy found, and why it binds the design** (`sketch_p1_pair_output.txt`):

| The toy listener holds the pool line as | Δ_3 without the pointer | Δ_3 with the pointer | parted by |
|---|---|---|---|
| one whole unit | 0.00 | +10.10 | 10.10 bits |
| figures cut 3 \| 4 | **+5.00** | +6.00 | **1.00 bit** |
| figures cut 4 \| 3 | −5.00 | +1.00 | 6.00 bits |

- **"Alike" holds only if the page holds the pool line whole.** If it holds it as figures, the page alone reads O and E apart, by its own cut. Cut at 3 | 4, the page alone reads +5 bits, in the pointer's direction, and the pointer adds 1 bit. Then the pair cannot part the two objects.
- **THE_ONE_STATE section 13 says both things:** its gain table holds "where the build marks a line's end ... so that a line is a unit", and its limit says that at C_hold = 17 bits "a fresh seven-note line is therefore kept as two or more figures, not as one unit". Research vectors' 10 against 0 is the whole-unit case.
- **So the forecasts for the pair must be conditional on what each object holds of each pool line.** That is a reading of the state on the beginning alone, taken in the same run before any ending is priced. The formula from held units to forecast Δ is written and committed before the build.

**The rule for the pair (to go into RULES.md before any reading):**
1. **Each object's forecast for Δ_k on each row** is a formula in S, n, N and the object's held units of that pool line. It is written by the object's own window before the build: formulas for the page, research vectors for the pointer. The band is the formula ± 1 bit, the same slack as section 13's alphabets.
2. **A parting row** is one where the two objects' forecast bands do not overlap, with at least 1 bit between them. Only parting rows count. If fewer than a quarter of the held rows part, the pair is void for this reading and is reported as void, not as a pass.
3. **On parting rows each object must read inside its own band on every row.** The reading is exact on fixed songs, so there is no α. A row inside the other object's band and outside one's own is forbidden to that object.
4. **The incidence control:** gain under τ for every object, or that object fails the pair.
5. **Need by recency is not read on the pair.** Its prices differ from the page's only by the lag, which is equal for O and E at one distance. So by the ruling's D the pair is not a row where it differs. Test songs may correct this before the rules are written.

**Bands I refuse, so they cannot go into the rules:**
- **"About 10" and "about 0"** as they stand. They name no width and no condition on what is held, and so they cannot fail.
- **Any band for "alike" stated without the page's held units.** Unconditional, "alike" is false by the page's own nest whenever it cuts a line into figures.
- **Any band wider than 4 bits** on Δ. At the toy's prices that would hold both the whole-unit page (0) and the 3 | 4 pointer (+6 less slack).

**What it still cannot say.** A pass says that this object names by openings on made-up lines, where its own prices say it should. It does not say that listeners do. The toy's prices are research vectors' sketch, not the instrument's. Every number above changes when the instrument's prices are used, which is why the forecasts must be formulas and not numbers.

## Addendum, 27 Dec (the 10:17 pass): the pair on the tie, a fair form that parts, and which instruments can be read exactly
**Asked (maintainer, 27 Dec 07:03):** section 13 now says w₃₄ = w₄₃ on a fresh seven-note line, a tie. "Say whether the pair is void for [parting the page from the opening pointer] as designed, and if so whether a form exists that parts them without being built to suit either (a line with something inside it to cut on)." **And (10:06):** hold the reading until the doubling check passes; say which instruments can be read exactly. Still a design. No window's system was read; the toy is `sketch_p1_pair_tie.py` (`sketch_p1_pair_tie_output.txt`), on the same toy prices as `sketch_p1_pair.py`.

**1. On fresh lines the pair is void, as designed.** The bound of 17 bits allows only two cuts of a fresh seven-note line, 3 | 4 and 4 | 3 (a figure of five notes is new at 19.0 bits). On the tie, the page reads O and E alike whichever way the tie is priced, and the pointer adds too little to part:

| The tie priced as | page Δ₃ | pointer Δ₃ | apart | page Δ₄ | pointer Δ₄ | apart |
|---|---|---|---|---|---|---|
| the cheapest reading of the whole record | 0.00 | +1.00 | 1.00 | 0.00 | 0.00 | 0.00 |
| the readings held, by their chances | 0.00 | +1.96 | 1.96 | 0.00 | +0.09 | 0.09 |

By the rule written at 02:17 (bands ±1 bit and at least 1 bit between them, so forecasts at least 3 bits apart), no fresh row parts, which is under the quarter needed. **So on fresh lines the P1 pair cannot test the pointer against the page.** If no fair form is admitted, the pointer is read on its P6 forecast alone, as the ruling says.

**2. A fair form exists: the pool line signed inside, after note 4 (a long note or a silence), read at k = 3.**
- The page then holds the line 4 | 3. O₃ keeps three notes of a four-note figure, so the page cannot name it as a unit; it pays it as a changed figure. E₃ keeps the second figure whole. **Page Δ₃ = −5.00.**
- The pointer names a piece by any held unit's first K = 3 notes. **Pointer Δ₃ = +1.00. Apart: 6.00 bits.** This is the one place where the two claims differ: an opening shorter than the held figure is no unit to the page, and it is a name to the pointer.
- **Why it is not built to suit either.** The pool is signed half at 4 | 3 and half at 3 | 4, by the same sign at the same strength. The 3 | 4 rows are the control where the two objects forecast nearly the same (+5.00 against +6.00). The forms keep the pool line's rhythm, so the sign is in O and E at the same place and says nothing about which part is kept. Both objects are told the same sound. Which rows part follows from each object's own forecast formula, written before the build, and is not chosen by us.
- **How firm the sign must be.** If the page holds the signed cut with chance w, the 4 | 3 rows part while w is above about 0.77. Below that they do not (w = 0.7: apart 2.64). Δ₄ never parts on either cut (at most 1.00).
- **One thing the instrument must say first.** If the page's reading of the beginning is the cheapest reading of the *whole record*, the ending can re-cut the beginning in hindsight. In the toy, the 3 | 4 reading saves O₃ 5.00 bits, so the sign must make 3 | 4 dearer than that, or the cut is chosen by the ending and the page reads alike again. If the page reads by the readings held at the time, with their chances, the w above is what counts. **The pair's forecast formulas must use the same pricing the instrument uses, and RULES.md must name it.** Formulas, for the page, should say which one section 13 means.

**3. Which instruments can be read exactly (P_teeth).** Research vectors' exact search (`ideas/exact_reading.py`, research-vectors a84b3b3b, branch and bound, bound 17) was timed on its own made-up closure tunes (four-note lines, one tune per length, `exact_scaling.py`, `exact_scaling_output.txt`). This was a timing only, and no instrument was read:

| notes | 4 | 8 | 12 | 16 | 20 |
|---|---|---|---|---|---|
| marked: nodes, seconds | 12, 0.0 | 320, 0.1 | 4,260, 5.1 | 25,927, 186 | over 300 s (stopped) |
| unmarked: nodes, seconds | 12, 0.0 | 280, 0.1 | 3,087, 3.7 | (18,711, 204, research vectors) | over 300 s (stopped) |

Time grows about 36-fold for each four notes from 12 to 16, and 20 notes does not finish in 300 s. So:
- **Exact now, in Python:** the closure patterns (16 notes), and **the pair of forms in its shortest record, the pool line then the form at distance 1 (14 notes)**. The lag cancels in Δ at matched distance (02:17, item 5), so distance 1 is enough for Δ and for the incidence control. That is about 48 records of 14 notes (6 pool lines, k = 3 and 4, O and E, held and control). If seven-note lines search like the four-note ones, each takes between the 12- and 16-note times above. That is to be timed when they are built, not assumed.
- **Exact perhaps, with research vectors' C search:** the pair at distance 2 (21 notes).
- **Not exact by this search, even in C:** every 56-note record. That is P1's match table (12 × 12), P1's limit item (distances 1 to 8), and all of P3 (G, G_S, G_R, G_0; 240 songs each). By the growth above, 56 notes is beyond any constant speed-up. These need one of three things before they are read: a lower bound strong enough to prune at that length; a proof that the store's effect on a line can be summed up in a state small enough for exact dynamic programming; or a stated bound on how far off the reading found can be (10:06, ruling 3). **Until one of these holds, P1's table, its limit and P3 are held with the reading.**
