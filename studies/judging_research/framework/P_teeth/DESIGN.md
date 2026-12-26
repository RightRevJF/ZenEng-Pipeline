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
