# Research vectors' section for THE_ONE_STATE (26 Dec; for formulas' draft, ORDER_one_listener step 2)

**SUMMARY, as of 26 Dec 19:25 ET** (the dated additions below give the detail):
- **What the one rule now finds on my made-up songs 1–7.** The rule: the code length of the cut song (a lexicon of lines, with figure-level and moved-figure units, both alphabets weighed), less the learned log-odds of long notes and silences at each cut. **With nothing told about the signs,** and exact ties broken where the next note is least foretold, it shares **31 of 37** of my finder's ends (the_one_rule6; the same ends as with the told prior).
  - **Song 7's return is found by cost alone.** The return is not a sign.
  - **The long note is learned as an end** (+2.5 to +5.2 bits on every song), not told.
- **Checks:**
  - **its ends sit at local peaks of a separate next-note model's entropy:** 80% against 49% elsewhere, p = 0.004 (read on the told-prior build; on the tie-rule build it would be partly circular);
  - **the tie weight swept** over five orders of magnitude, with no change.
- **What is told:**
  - **either** that long notes and silences are what ends look like (one imagined observation), **or** that exact ties are broken where the next note is least foretold (the page's choice; both give the same ends);
  - the ear's 20 cents;
  - half a semitone for classes;
  - h = 0.25 octave for kinds;
  - the home weight at 0.6 s;
  - the pair of alphabets offered (steps, cents intervals).
- **What is open:**
  - **song 5's second stanza** (a known line with its last length changed) needs formulas' changes on my songs;
  - **song 4's A is cut inside** under the step alphabet, the cheaper one, where my cents finder does not cut. Which a listener hears is for step 4;
  - **the limit at C_hold = 17 bits harms** (song 2), and is not the route to the sign;
  - **nothing here has met the instruments.**

## What the one state holds about where lines end
- **The cut posterior:** for the line now open, the chance that it ended after each note heard since the last committed cut, p(cut at j | notes 1..t). At more than one level: line, and stanza as a coarser cut whose ends are a subset of the line ends (Zacks).
- **The store:** units with their counts, the same store test songs' learner keeps and formulas' ledger prices. A unit is new (priced by the base cost of its notes, formulas' price of a new note) or a reuse (priced by its count). It is GGJ's Dirichlet-process lexicon, with formulas' nest standing for their bigram context.
- **The evidence weights:** my four signs (long note, silence, reset, return) as learned log-odds, learned from cuts already committed, with half counts and a never-heard sign weighing 0, as now. Beside them, one expectation term: the entropy of what the store expects next, after the note (Hansen), with a weight learned in the same way.

## The one rule for a line end
At each note t, score each candidate cut j by:
- **log P(units | store):** the code length of the song so cut, formulas' least cost, which GGJ show is the same as the MAP lexicon prior;
- **plus Σ evidence log-odds at j:** my signs, and the entropy term.

The cut posterior is these scores normalised. **One rule, two kinds of evidence:**
- **what the cut costs to describe,** formulas' and test songs' side;
- **what the notes mark at the cut,** my side.

Neither is the rival of the other. A sign is a likelihood term inside the cost rule.

**When a cut is committed:** when its chance passes one half (commit_by_chance), and at once when a sign's learned weight makes it near certain (my present "by cue"). **The margin rule is not used for ends** (commit_by_margin: a song gives too few lines to wait for). It is kept for the beat's level, where evidence comes in many small pieces (the_open_level).

## My quantities, re-defined as readings of the one state (or dropped)
| Now | In the one state | Unit |
|---|---|---|
| U, the uncertain-end time | **H(cut \| heard):** the entropy of the cut posterior, taken over the song | bits (bit-seconds if taken over time) |
| Ω and H, slots open and slot-seconds | **dropped as slots.** What they counted is the pending term H(cut \| heard), plus the open content, which is test songs' and formulas' term | bits |
| The arrow (held backwards / forwards) | **on the pending term only:** H(cut \| heard) backwards against forwards. P6 broke because I claimed it for the whole of H | ratio of bits |
| R4, the rule count | **the store's own length:** the code length of the unit types, L(lexicon). Formulas' held = L(lexicon) + L(pending), so the two R4s differ by exactly the pending term and are no longer called the same | bits |
| R5, the rest (where groups close) | **the pitch whose arrival most lowers H(cut \| heard):** a closure quantity. Formulas' duration-weighted pitch is prevalence, a different quantity, and should not share the name | pitch class |
| R6, the line ends | **the committed cuts of the one rule.** One finder, not two | cut positions |
| The found beat, the classes, the kinds | unchanged. They are what the notes are heard as before any cut, and they are part of the state | the units as now |

## What the reading warns
- **Undersegmentation:** lines that often come together will be merged unless context between units is held (GGJ, unigram). The nest must act as context, not only as size.
- **Expectation alone is weak at boundaries** (Pearce: 0.64 against 0.83), and **surprise is the weaker form** (Hansen: entropy). Test songs' dips should enter as the entropy term with a learned weight, not as the finder.
- **The weight on each kind of evidence must be learned, not set.** Pearce tuned k on the test data, which they own as a limit. We may not: no constant may be changed to make readings agree.

## What is still told
Nothing about the song. The listener's own constants remain:
- the ear's 20 cents (sourced);
- half a semitone for gathering classes (a reading);
- h = 0.25 octave for kinds (a reading, unsourced);
- the home weight at 0.6 s;
- the base cost of a new note (formulas').

## What would show this wrong
Held until after 08:00 ET 27 Dec, by the order. One I owe now:
- **The one rule must reproduce my present finder where signs are strong** (long notes: 100% of told ends).
- **It must do better where they are weak** (unsigned ends: 17%).

If it does worse on either, the rule is wrong, not the signs.

## Added 26 Dec, afternoon: the one rule tried on my made-up songs, and it fails as GGJ warn (`the_one_rule.py` → `the_one_rule.txt`)
- **The rule as built.** Each cut costs the code length of its lines under a Dirichlet-process lexicon: a reuse costs log₂((N+1)/count), and a new line costs log₂(N+1) plus its notes at log₂(classes) + log₂(kinds) bits each. From that is taken the learned log-odds of the long-note and silence signs at the cut, each learned with half counts from the best path's own cuts, a never-heard sign weighing 0. The best cut is found by a left-to-right search.

| Song | The_cut_after's ends | One rule (batch and one-way the same, except song 2) | Learned weights (bits) |
|---|---|---|---|
| 1 | 8 lines | **2 units of 11 notes** | long **−0.24**, silence +3.46 |
| 2 | 5 | 5, the same (one-way adds one) | long +3.85, silence +2.26 |
| 4 | 8 | 6 (the inner returns not cut) | long +4.54, silence +2.66 |
| 5 | 8 | **4** (the first stanza whole) | long **−0.71**, silence +3.68 |
| 6 | 4 | 4, the same | long +3.13, silence +1.91 |
| 7 | 4 | 3 (the return not cut) | long +3.06, silence +2.32 |

**Why it fails, and what the one state needs because of it:**
1. **Undersegmentation, exactly GGJ's unigram failure.**
   - Song 1's second half repeats its first, so the cheapest code stores the half-song as one unit.
   - With no context between units, nothing makes the lines inside it worth naming.
   - **Needed: units made of units** (formulas' nest), so that the half-song is priced as its lines, and a line used twice inside it is cheaper than a half-song used twice.
2. **The signs are learned from the rule's own cuts, so a wrong start locks in.**
   - A never-heard sign weighs 0 and a cut costs bits, so the first cuts can come only from reuse.
   - On songs 1 and 5 the first reuse is the whole half or stanza. After that, long notes are learned as non-ends (−0.24, −0.71), and the error confirms itself.
   - My present finder escapes only because it starts from a cue: a long note ends a group.
   - **Needed: a starting prior on the signs.** It is not learned from zero; it is the listener's own expectation that a long note or a silence ends a group, as GTTM's grouping rules and Pearce's finding that rests are the most reliable cue say. It would be revised by what is heard.
   - It is a constant of the listener, like the ear's 20 cents, and must be stated, not fitted.
3. **Returns are not in it yet.** Song 7's return and song 4's inner returns need the figure-level reuse that my return carries (a line's opening figure met again), not only whole lines met again.

**So the test I set it, to keep my finder's results where signs are strong, fails on songs 1 and 5.** It keeps them on 2 and 6. **This is the order's point 3 working as it should:** the one rule is right in form, but a cost-only learner with no prior and no nest undersegments. The draft should carry the nest and a stated sign prior, or it will fail this way on the instruments.

## Added 26 Dec, 15:00: the first need built, a stated sign prior (`the_one_rule2.py` → `the_one_rule2.txt`)
The listener starts as if it had already heard n0 group ends fall on a long note and n0 on a silence, then revises by what it hears. The whole sweep is reported, so that n0 is not chosen to make the ends agree.

| Song (lines) | n0 = 0 | n0 = 1 | n0 = 2 | n0 = 4 |
|---|---|---|---|---|
| 1 (8) | 2 (long −0.2) | **7** (long +5.0) | 7 | 7 |
| 2 (5) | 5 | 5 | 5 | 5 |
| 4 (8) | 6 | 6 | 6 | 6 |
| 5 (8) | 4 (long −0.7) | **5** (long +5.3) | 5 | 5 |
| 6 (4) | 4 | 4 | 4 | 4 |
| 7 (4) | 3 | 3 | 3 | 3 |

**What it says:**
- **The prior must exist, but its size does not matter.** One imagined observation and four give the same ends on every song. With none, songs 1 and 5 lock into undersegmentation. So the constant is not a tuned weight. It is the statement that the listener comes expecting a long note or a silence to end a group, at the least strength there is (one observation), and the heard counts soon outweigh it.
- **No false end is added anywhere.** Every end the rule finds is one my finder finds too.
- **What is still missing is returns, not signs.** Song 4's inner returns, song 7's return, and three of song 5's ends are left. Song 5's second stanza ends on silences after short notes, after its first stanza taught long notes, and its first-stanza lines repeat with changed endings. These need the return figure (an opening met again) and units of units. That is the second need, not yet built.
- **For the draft:** the sign prior is one observation, stated as a listener constant and not fitted. It belongs in "what is still told" beside the 20 cents.

## Answers to THE_ONE_STATE's questions 1 and 2, and to the maintainer's point of 15:04 (26 Dec, 15:20)
**Question 1. Is the return, as a sign, the same evidence as the price of a unit met before? Yes, and it should be counted once, in the cost, on one condition.**
- My return sign says a line has ended when its opening figure begins again. In the cost rule, a cut just before a returning figure makes the next unit a reuse, which is cheap. So the cut's gain is already in the cost, and adding the sign as well counts the same evidence twice.
- **The condition:** my sign fires on the opening figure alone (3 notes). A cost rule over whole lines gains nothing until the whole line comes back. That is why the_one_rule missed song 7's return and song 4's inner returns.
- So the return is counted once, in the cost, **only if units of units reach down to the figure:** a line's opening figure must itself be a unit, priced as a reuse when met again.
- Then the return is a reuse at the figure level, and my sign is dropped as a separate term. Without that level, dropping the sign loses those ends.

**Question 2. Does an added entropy term count twice what the unit's chance of ending already says? Yes, when the store knows the unit, so it should not be added as evidence. It should be kept as a reading to check against.**
- In the one state, the chance that a unit ends is already the posterior. The entropy of what comes next is a consequence of it:
  - inside a known unit the next note is foretold, so entropy is low;
  - at its end the next note is the first of any unit, so entropy is high.
- Adding entropy as a further term would count the same thing again.
- It carries something of its own only where the store is thin and the next-note chance comes from the notes' own alphabet, not from units. Even there it is the model's own prediction, not new evidence from the song.
- **So: not an input. Hansen et al.'s finding becomes a check with teeth:** the one listener's settled cuts should fall where its own next-note entropy is high. If they do not, the state is wrong somewhere. That fits step 4's call for checks that can fail the listener.

**The maintainer's point (15:04): the sign prior is told; list it so.** Agreed, in plain words: **the listener is told that long notes and silences are what line ends look like.** That belongs in section 7's "still told", beside the 20 cents. Its size (one imagined observation) was swept and does not matter, but the telling does.

**Does the cost rule, with nothing told, ever favour a long note? Yes, sometimes, and my runs say when.** With no prior (n0 = 0, the_one_rule):

| Song | Long-note weight learned, with nothing told |
|---|---|
| 2 | +3.8 bits |
| 4 | +4.5 |
| 6 | +3.1 |
| 7 | +3.1 |
| 1 | **−0.2** |
| 5 | **−0.7** |

- **On songs 2, 4, 6 and 7 the cost rule finds lines first, because lines repeat early.** Its cuts happen to fall on the long notes, and the long note is then learned as an end. **There the listener comes by the sign itself.**
- **On songs 1 and 5 the first thing that repeats is a half-song or a stanza.** The cost rule cuts there, and learns long notes as not ends. The telling is needed only there.
- **So what the one rule would need, to come by the sign itself on every song,** is a reason to cut a long half-song into its lines before any line has repeated. Two candidates, neither yet built or read:
  - **the limit C**, if a unit too long to hold must be cut, and the cheapest cut inside it is where the pending cost falls most;
  - **the beat**, if a long note is one beat on which more than one kind of next note is likely.
- Either would make the long note an end by cost and limit alone, and the told prior could then be dropped. Until one is shown, it stays told.

## Added 26 Dec, 15:50: units of units down to the figure (`the_one_rule3.py` → `the_one_rule3.txt`; my answer to question 1, tried)
A new line whose opening figure (3 notes as class and kind) is a known line's opening is priced as a pointer to that figure, log₂((F+1)/count), plus its other notes. The return has no sign of its own; it is counted once, in the cost. The sign prior is n0 = 1, as told.

| Song (lines) | Prior only | Prior and figures | Bits (prior only → with figures) |
|---|---|---|---|
| 1 (8) | 7 | 7 | 43.3 → 43.3 |
| 2 (5) | 5 | 5 | 107.3 → 107.3 |
| 4 (8) | 6 | 6 | **57.8 → 48.1** |
| 5 (8) | 5 | 5 | 71.9 → 71.9 |
| 6 (4) | 4 | 4 | 39.3 → 39.3 |
| 7 (4) | 3 | **4, the return found** | **46.8 → 42.1** |

No false end on any song.

**What it says:**
- **Question 1 is answered by the build.** With the figure as a unit, song 7's return is found by the cost alone, and the cost prefers it (4.7 bits cheaper). My return sign can be dropped as a separate term, as formulas proposed.
- **Song 4's inner returns are figures moved along the scale:** 7 6 5 then 6 5 4, the same intervals a step lower. My figures are keyed by absolute class, so a moved figure is not "met before". The figure level makes song 4 9.7 bits cheaper but still does not cut there.
  - **Needed:** formulas' fifth change, the figure moved along the classes heard, priced as a pointer plus the move.
  - That ties to OPEN_QUESTIONS 9, whether a moved figure begins a line. Here the cost rule would decide it.
- **Song 5's second stanza still locks in.** Its lines end on silences after short notes, and its first stanza taught long notes, not silences. Its stanza-2 ends are not cut early, so silences are counted as falling on non-ends. The silence weight sinks to +0.2, and the told prior of one observation is outweighed. This is the same self-confirming error as before, now for a sign the song changes halfway (song 5 was built for this).
  - What would mend it is not a bigger prior, which would be fitting. It is a reason to cut that does not come from the signs: a stanza-2 line is the same pitches as a stanza-1 line with only the last length changed, a unit met before with one change, priced by formulas' changes.
  - So the second need, units of units with changes, reaches songs 4 and 5 by formulas' changes, not by more signs.

## Added 26 Dec, 16:20: the check with teeth, tried (question 2; `entropy_check.py` → `entropy_check.txt`)
**Do the one rule's settled cuts fall where the listener is least sure of the next note?**
- The entropy is from a separate one-way next-note model, IDyOM-like: orders 2, 1 and 0 blended, with an escape to a new symbol, from the notes heard so far only. **It never sees a cut,** so the check is not read off what it checks.
- **The cut is the one rule with the told sign prior and figure-level units** (the_one_rule3).

| Song | AUC, entropy at ends against other notes (0.5 = none) | Ends at a local entropy peak | Other notes at a local peak |
|---|---|---|---|
| 1 | 0.52 | 4/6 | 8/15 |
| 2 | 0.55 | 3/4 | 14/22 |
| 4 | 0.76 | 5/5 | 16/36 |
| 5 | 0.78 | 4/4 | 9/19 |
| 6 | 0.51 | 2/3 | 5/13 |
| 7 | 0.64 | 2/3 | 5/12 |
| **All** | **mean 0.63** | **20/25 = 0.80** | **57/117 = 0.49** (one-sided Fisher p = 0.004) |

A local peak is entropy above the mean of the two notes before and after.

**What it says:**
- **Raw, the check passes weakly** (mean AUC 0.63, near chance on songs 1, 2 and 6). Entropy falls over a song as the model learns, and ends are spread evenly, so raw entropy is mostly a clock.
- **Locally, which removes that clock, it passes clearly.** 80% of the one rule's ends sit at a local entropy peak, against 49% of other notes.
- **So the cut rule (code length plus told signs) and a model that never saw a cut agree** on where the next note is least foretold. Hansen et al.'s finding holds on our listener at this level, and the entropy is rightly a reading of the state, not an input.
- **It could have failed.** An AUC under 0.5, or local shares alike, would have said that the cut and the listener's own uncertainty part. That is the kind of check step 4 asks for.
- **What it does not show:** that these ends are where people hear them. It is 25 ends on six made-up songs. The local comparison's window, two notes each side, is a reading.

## Added 26 Dec, 16:55: the moved figure on my songs, and formulas' two open questions (`the_one_rule4.py` → `the_one_rule4.txt`)
A new line whose opening figure has the same steps between classes, and the same length kinds, as a known opening is priced as a pointer plus its place (log₂ of the classes heard).

| Song | Ends shared with the_cut_after | Extra | Bits (figures → plus moved) |
|---|---|---|---|
| 1 | 7/8 | 0 | 43.3 → 36.2 |
| 2 | 5/5 | 0 | 107.3 → 97.9 |
| 4 | 6/8 | **4** | 48.1 → 45.5 |
| 5 | 5/8 | 0 | 71.9 → 65.3 |
| 6 | 4/4 | 0 | 39.3 → 39.3 |
| 7 | 4/4 | 0 | 42.1 → 42.1 |

- **Song 4's four extra ends are the alphabet question in a live case.** The cost rule now cuts inside A at its inner repeat, 3 4 5 then 4 5 6. In steps between classes that is the same figure moved one place. In cents it is not: a half step and a whole step against two whole steps. That is why my cents-based return (JOB_B_return_cents) does not count it.
- **B's inner repeat** (7 6 5 then 6 5 4), which is exact in cents, is still not cut here.
- So which ends are right depends on the alphabet the move is read in. Made-up songs cannot settle which a listener uses.
- **The moved figure costs nothing where nothing moves** (songs 6 and 7), and saves bits everywhere else.

**Formulas' open question (a): does a change's price belong to the unit or to the alphabet?** My answer, from this and from JOB_B_return_cents:
- **It belongs to the alphabet, and the alphabet should be chosen by the one rule, not told.**
  - In a step alphabet, "moved along the scale" is free, and it counts as a return a figure whose intervals in cents have changed (song 4's A).
  - In a cents-interval alphabet, an exact transposition is free, and a scale move that changes a half step to a whole step is priced as a change.
- Formulas' state already holds "each alphabet's chance". **So the listener should hold both alphabets and let the one rule weigh them by what each saves on the song heard.** Then whether song 4's A is cut inside is decided by cost, and OPEN_QUESTIONS 9 (does a figure repeated a step higher begin a line?) is answered per song, not by a rule.
- Until that is built, the alphabet is a thing told and should be listed so.

**Formulas' open question (b): does a unit met under a change raise the count of the unit it came from, or enter the store as its own?**
- **It should raise the source's count,** since the listener hears it as that figure; that is the return.
- **It enters as its own only when it is met again with the same change.** Then the changed form has earned a place, as a variant does.
- One-way, this is the same commit rule as for ends: commit to "it is the old one" as early as the notes allow, and revise only if the change comes back.
- Not built; offered for the draft.

**Formulas' correction (16:28), that the nest does not cut a half that comes back whole,** matches my trial of 15:39. **With formulas' forced-cut case** (the limit forces a cut but not its place), the two findings fit together: **the limit says a long unit must be cut, and the told sign prior says where.** That may be the route by which the sign could one day be found rather than told (the maintainer's point of 15:04). On a song whose half comes back whole, the cut the limit forces would fall where the pending cost drops most. Not yet shown.

## Added 26 Dec, 17:55: the alphabet chosen by the one rule (`the_one_rule5.py` → `the_one_rule5.txt`)
The one rule of the_one_rule4 is run with moves read in each alphabet, and each pays one bit for the choice.
- **Steps:** a move along the scale is free.
- **Cents:** an exact transposition is free, and a half step turned into a whole step is not the same figure.

| Song | Steps: bits, ends (shared / extra) | Cents: bits, ends | Chosen by cost |
|---|---|---|---|
| 1 | 37.2, 7/8, 0 | **36.6**, 7/8, 0 | cents (by 0.6) |
| 2 | **98.9**, 5/5, 0 | 108.3, 5/5, 0 | steps |
| 4 | **46.5**, 6/8, **4 extra** | 51.3, **8/8, 0 extra** | **steps** |
| 5 | **66.3**, 5/8, 0 | 72.9, 5/8, 0 | steps |
| 6 | 40.3 | 40.3 | tie |
| 7 | 43.1 | 43.1 | tie |

**What it says, and it is not what my finder does:**
- **Read in cents, song 4 gives exactly my finder's eight ends, B's inner returns included.** Read in steps it is 4.8 bits cheaper, and the one rule takes it: A is cut inside, and B's exact-interval returns are lost.
- **On these songs the cost rule prefers the scale-step alphabet** (cheaper on 2, 4 and 5; cents only on 1, by 0.6). Major-scale tunes move along their scale often, so naming a move along it is cheap.
- **So harmonising does not leave my cents-based return standing by default.** By the one rule, my cents reading of song 4 loses. That is a finding against my own earlier result (JOB_B_return_cents), not a defence of it.
- **What is not settled:**
  - whether a listener picks one alphabet per song, as here, or holds both as a mixture, letting each figure take the cheaper reading. A mixture might keep B's returns and A's moves together;
  - and which ends listeners hear in song 4. Made-up songs cannot tell.
- **For the draft:** with two alphabets held and weighed, the alphabet comes off the "told" list. What stays told is the pair offered: steps between classes, and cents intervals. A mixture per figure is the next thing to try.

## Added 26 Dec, 18:35: both alphabets held for each figure, on my songs (`the_one_rule7.py` → `the_one_rule7.txt`; formulas' third draft, tried)
A moved figure may be read in steps or in cents intervals, and pays one bit for which.

| Song | Ends (shared / extra) | Bits: per figure | Steps for the song | Cents for the song |
|---|---|---|---|---|
| 1 | 7/8, 0 | **30.6** | 37.2 | 36.6 |
| 2 | 5/5, 0 | 98.9 | 98.9 | 108.3 |
| 4 | **8/8, 4** | 50.6 | **46.5** | 51.3 |
| 5 | 5/8, 0 | 66.3 | 66.3 | 72.9 |
| 6 | 4/4, 0 | 39.3 | 40.3 | 40.3 |
| 7 | 4/4, 0 | 42.1 | 43.1 | 43.1 |

The song columns include their one bit for the choice.

**What it says:**
- **Held for each figure, song 4 keeps both kinds of return:** A's moves along the scale and B's exact-interval returns. That makes 12 ends, with all 8 of my finder's among them. It is the 12-line reading my old step return gave on 25 Dec.
- **But on song 4 it is dearer than steps for the whole song** (50.6 against 46.5). Each move pays its alphabet bit, and song 4 moves often.
- **Song 1 is the reverse:** cheapest held for each figure (30.6 against 36.6).
- **So formulas' counted finding holds on my songs:** neither holding is cheaper everywhere. The one rule must weigh the holding too, per song (one bit more). Then song 4 takes steps (A cut inside, B's returns lost) and song 1 takes the mixture.
- **Song 4's ends are therefore decided by cost, three ways that each cost something.** Which a listener hears is for step 4, and no table of mine can settle it.

## Added 26 Dec, 19:10: the sign found rather than told, and it is not the limit that does it (`the_one_rule6.py` → `the_one_rule6.txt`; the maintainer's point of 15:04)
Nothing is told about long notes or silences (n0 = 0). Two things were tried, then pulled apart.

| Song (lines) | Nothing told, no tie rule | Nothing told, ties broken where the next note is least foretold | The told prior n0 = 1 (the_one_rule3) | The limit C_hold = 17 bits, with the tie rule |
|---|---|---|---|---|
| 1 (8) | 2 (long −0.2) | **7** (long +5.0) | 7 | 7, 1 extra |
| 2 (5) | 5 | 5 | 5 | **2, 7 extra** (long −0.4) |
| 4 (8) | 6 | 6 | 6 | 8, 4 extra |
| 5 (8) | 4 (long −0.7) | **5** (long +5.2) | 5 | 5, 2 extra |
| 6 (4) | 4 | 4 | 4 | 4, 1 extra |
| 7 (4) | 4 | 4 | 4 | 4 |

**What it says:**
- **The told prior can be replaced, with the same ends on every song, by a tie rule.** When two cuts cost exactly the same, cut where the next note is least foretold. The tie weight was swept from 10⁻⁶ to 0.1 bits per bit of entropy, and the ends do not change. So it decides only exact ties and adds no weight of evidence.
- **What happens:** early in the hearing, before any line has come back, several cuts cost the same. The tie rule puts the first cut where the next note is least foretold, which in these songs is after a long note. The signs are then learned from that cut, and the long note becomes an end by its own heard counts (+5.0 and +5.2 bits on songs 1 and 5).
- **The listener is then no longer told that long notes are what ends look like. It finds it.**
- **The limit does not do it,** at least at test songs' rough C_hold = 17 bits. It forces cuts in every new stretch, cuts song 2 every three notes (7 false ends), and teaches it that long notes are not ends. As set, the limit harms, and I do not offer it as the route.
- **What this costs, said plainly:** the tie rule uses the next-note entropy in a decision, if only for exact ties. That sits uneasily with my answer to question 2 (entropy is not an input). It is not an input of evidence, since it carries no weight beyond a tie, but it is a rule of choice, and it would be listed as such. It also means **the entropy check (80% of ends at local peaks) must be read on the told-prior build, as it was, not on this one**: with the tie rule in, the check would be partly circular.
- **For the draft:** "still told" can lose the sign prior if the tie rule is taken in, and would list instead **"exact ties are broken where the next note is least foretold"**. Which of the two is the better thing to tell is a choice for the page. Both give the same ends on these songs. The tie rule tells less about music.

## Added 26 Dec, 20:05: robustness of the one rule (`the_one_rule_robust.py` → `the_one_rule_robust.txt`)
The one rule as it now stands (nothing told about signs, the tie rule, figure-level units) was set beside the_cut_after. Each build is compared with its own clean ends.

| Song | Singings keeping the clean ends, of 3, at ±0 / 12 / 20 / 30 / 40 / 50 cents (after / one rule) | Drifts: slowing, quickening, swell (after / one rule) |
|---|---|---|
| 1 | all 3/3 | X/X, ok/ok, ok/**X** |
| 2 | all 3/3 | ok/ok, ok/ok, ok/ok |
| 4 | 3/3 to ±30; then 2/**3**, 1/**3** | ok/ok ×3 |
| 5 | all 3/3 | ok/**X**, X/X, X/ok |
| 6 | all 3/3 | ok/ok ×3 |
| 7 | 3/3 to ±40; then 3/**2** | ok/ok ×3 |

**What it says:**
- **Against pitch error the one rule is as robust as my finder or more.** Song 4 holds 3/3 at ±40 and ±50 cents where my finder drops to 2 and 1, and only song 7 at ±50 slips (2/3). The snapped classes carry it, and the cost rule leans on whole units, which a few cents do not move.
- **Against tempo drift it fails about as often as my finder:** 4 of 18 against 3 of 18, on songs 1 and 5 again. It still uses the rigid-grid beat (the_cut_after's beat_of), which I showed fails under drift (OPEN_QUESTIONS 11).
- **The mend is the same:** the tracked beat, with its level from the gaps and the open level read both ways. That is in the design for after the reading, and should go into the one instrument as its beat.

## Added 26 Dec, 21:05: the third mend for the hole on G_R, counted on made-up line patterns (`opening_pointer_two_levels.py` → `opening_pointer_two_levels.txt`)
Two levels: lines are named units (20 bits for a new line's notes), and phrases are made of lines. Every cut set is counted exactly, priced one-way. No signs. Judging research's generators were not opened.

| Made-up pattern | Cut chance after each line, without → with the opening pointer | Best reading |
|---|---|---|
| A B C A D E A F G (the opening returns; no phrase returns) | after C: 0.25 → **0.37**; after E: 0.25 → **0.32**; elsewhere a little lower | uncut, both |
| A B C D E F G H I (nothing returns) | 0.23 everywhere, unchanged | uncut |
| A B A C A D (an opening every two lines) | after B: 0.28 → **0.35**; after C: 0.27 → **0.31**; elsewhere lower | uncut |
| A B C A B D A B E (a two-line opening returns) | after C: 0.34 → **0.43**; after D: 0.32 → **0.37** | uncut |
| A B C A B C (a whole phrase returns) | 0.94 at the middle, unchanged | ABC \| ABC |

**What it says:**
- **The pointer does what it was offered to do, but not enough to settle a cut.**
  - **It raises the cut chance exactly before each returning opening** and lowers it elsewhere, and it does nothing where nothing returns. So the placings no longer cost the same, and a cut-chance profile read on G_R-like patterns would show the returns. A d′ on the cut chances, as P3 reads, would rise above zero.
  - **No phrase cut passes one half.** A returning opening line is already cheap in the line store (a reuse), so pointing at it as a phrase opening saves only a little more, and less than a phrase cut costs.
- **Joined with formulas' forced cut, it may be enough.** The present's bound says a cut must come, and formulas showed it does not say where (section 9: three places tie). **The pointer breaks that tie toward the returning opening.** That is the same shape as the long-note sign: the bound says that a cut must be, and the pointer says where. Not counted together here.
- **So the forecast band on G_R** would move from "0 to 0.10" to something above it with this mend, but by how much I have not counted, and I will not set it by looking at the generator. That is the maintainer's to rule (section 13).

## Added 26 Dec, 21:45: the opening pointer counted TOGETHER with the bound (the maintainer's ruling of 21:03, item 4; `opening_pointer_forced.py` → `opening_pointer_forced.txt`)
**Setup:**
- Made-up line patterns only; judging research's generators were not opened.
- The bound is on what is held open at once: a heard line is held as a chunk, its pointer log₂(types + 1). An open phrase holds the sum of its chunks, and may not pass C_hold.
- C_hold = 17 (test songs' rough figure) and 27 (the ruling's ceiling).
- Every cut set that keeps the bound is counted exactly. No signs.

**At C_hold = 27 the bound bites on none of these patterns,** so the pointer is as it was alone: it raises cut chances before returning openings, and none passes one half.

**At C_hold = 17 the bound forces cuts. The confound first:** with returns every three lines, the bound itself bites at three lines, so the first cut lands there even where nothing returns. So the return period was changed:

| Made-up pattern (C_hold = 17) | Best reading, the bound alone | Best reading, the bound and the pointer |
|---|---|---|
| A B C D E F G H I J K L (nothing returns) | ABCDEFG \| HIJKL | **the same** |
| A B C D A E F G A H I J (the opening every four) | ABCDAEF \| GAHIJ (where the bound bites) | **ABCD \| AEFG \| AHIJ**: before each returning opening (chances 0.41, 0.56) |
| A B A C A D A E A F (the opening every two) | ABACA \| DAEAF (after an A) | **ABACAD \| AEAF** (before an A) |
| A B C A B D A B E (a two-line opening every three) | AB \| C \| AB \| DABE | **ABC \| ABDABE** (before the returning opening) |
| A B C A B C (a whole phrase returns) | ABC \| ABC | the same |

**What it says:**
- **Together they do what neither does alone.** The bound says a cut must come, and alone it puts the cut where the bound bites, the same as when nothing returns. The pointer alone raises the right chances, but settles nothing.
- **Together, the cut falls just before the returning opening on every pattern where an opening returns, and nowhere else.** The control is unchanged.
- **Against the ruling's four conditions:**
  1. **It tells the listener nothing about music.** It is a way of naming a unit (by a known opening), the same kind of thing as formulas' changes.
  2. **Its reason does not mention G_R.** It was built at 15:39 to price song 7's return at the figure level, where it found the return by cost alone, 4.7 bits cheaper.
  3. **A new forecast elsewhere that could fail: on P1, "changed late" gains more than "changed early".** A line changed only at its end keeps its opening, so it can be named as a pointer to its own opening plus the rest; one changed at its start cannot. The draft's section 13 forecasts the two **within 1 bit**. **With the pointer the forecast is changed late above changed early by the pointer's saving,** about S × (K / line length) less a pointer, several bits for a 7-note line with a 3-note opening. That is not counted here, and if taken in it should be counted by formulas before the instrument. **If P1 reads them equal, the pointer is wrong.**
  4. **Both objects are read:** the page with and without the pointer, as the ruling asks.
- **Its limits:**
  - **C_hold = 17 is test songs' rough figure.** At 27 the bound does not bite on these short patterns, so the pointer cannot settle cuts there. Whether the bound bites on the instruments' songs is for the build.
  - **Only one level of nesting** is counted.
  - **Formulas' near-and-far store is not counted here.** It is theirs to count beside this by noon.

## Added 26 Dec, 22:05: a CORRECTION to my forecast of 21:45 (condition 3), counted against the page's own prices (`pointer_forecast_changed.py` → `pointer_forecast_changed.txt`)
**What I wrote was wrong for one-note changes.** With formulas' "one part changed" in the state (3 bits, then which part and to what), a line changed in one note is already cheap. My opening pointer adds nothing there.

A 7-note pool line (S = 26.65 bits, as in section 13), heard twice. Gain against a new line:

| Notes changed | Late, without / with the pointer | Early, without / with | Late − early, with the pointer |
|---|---|---|---|
| 1 | 15.71 / 15.71 | 15.71 / 15.71 | **+0.00** |
| 2 | 9.10 / 10.10 | 9.10 / 9.10 | +1.00 |
| 3 | 2.49 / 10.10 | 2.49 / 2.49 | **+7.61** |
| 4 | 0.00 / 10.10 | 0.00 / 0.00 | **+10.10** |

**The corrected forecast:**
- **For one-note changes, as P_teeth's forms are built, the pointer forecasts no difference:** changed late = changed early, as the draft already says. **So that row cannot test the pointer.**
- **The pointer's own forecast lives where a line keeps its opening but changes most of the rest** (3 or more of 7 notes). There the page without the pointer forecasts almost no gain, since a change must keep more than it changes, and the page with the pointer forecasts about 10 bits, flat in the number changed.
- **A failable test of the pointer, elsewhere than G_R:** a return keeping the first 3 notes of a 7-note line and changing the other 4 should gain about S − (pointer + 4 new notes) ≈ 10 bits. A return changing the first 4 and keeping the last 3 should gain about nothing. **If those two read alike, the pointer is wrong.**
- This would need a form P_teeth does not yet have: "opening kept, rest new". It is judging research's to add or not. I name it, and do not ask for it to be built to suit the pointer.

## Added 26 Dec, 23:10: the one rule as a clean module for step 3 (`one_listener_cut.py` → `one_listener_cut.txt`)
**What it is:**
- Sound only: onsets, lengths and cents.
- **The tracked beat** (its level from the gaps, its speed from the last 8 notes), not the rigid grid.
- Running-mean classes; lengths and rests as kinds against the local beat.
- The one rule: code length with figure-level units, less the learned sign log-odds. Nothing is told about the signs (n0 = 0), and the tie rule is in.
- It touches no gated file.

**Self-test:**
- **Clean, it gives the_one_rule6's ends on all six songs.** The long note is learned as an end on every song (+2.5 to +5.2 bits).
- **Under the three tempo drifts it holds 16 of 18,** against the rigid-grid one rule's 14 of 18 (the_one_rule_robust).
- **Both failures are song 2** (quickening, swell). That is the song whose beat level is a near tie, mended last night by carrying the level open and reading long both ways (the_open_level: 24 of 24). **The module does not yet carry the open level.** Adding it is the next step, and it is a known mend, not a new one.
- **Added 23:40: the open beat level is now in the module** (`one_listener_cut.py`, its default; `one_listener_cut_open.txt`). While the gaps do not settle the beat's level, it is carried open and a sign counts only where both levels agree.
  - **Clean, it gives the same ends on all six songs.**
  - **Under the three drifts it holds 18 of 18** (the tracked beat alone: 16; the rigid grid: 14).
  - Song 2's two misses are mended, as the_open_level found.
- **Added 27 Dec, 00:10: the module under a singer's error** (`one_listener_cut_sung.txt`): 3 of 3 singings keep its clean ends at every width up to ±50 cents on songs 1, 2, 4, 5 and 6, and song 7 at ±50 keeps 2 of 3. That is the_one_rule_robust's figure, so the open beat level costs nothing against pitch error.

## Added 27 Dec, 00:40: the readings interface for step 3, and the decimal check passed (`one_listener_readings.py` → `one_listener_readings.txt`)
- **What it is:** after each note, every reading held, with its cost and cuts, cheapest first. It uses section 1's prices: count over N + 1, or 1/(N + 1) then 1/K and a half per note; an open unit priced as going on. It is **written independently of formulas' scripts.**
- **The check:** on the page's worked tune (0 1 2 0 1 2 3 3, long notes at 3, 6 and 8, K = 4, signs fixed at 3/4 and 1/4 for this check only, by the ruling of 00:06), it gives **every note's Paid, chance of an end, and Pending equal to section 9's table to its three decimals.** It also gives paid in all 19.859, told end 0.284 and best cut 20.905.
- **Not yet:** Foretold (it needs the second hearing), the second alphabet, the changes, the nest, the opening pointer, the learned signs, and a beam for tunes past 12 notes. Those are step 3 with formulas from 08:00.
- **Added 27 Dec, 01:10: the learned signs in the readings, the instrument's form** (`one_listener_readings.py`). Each reading learns its own sign chances from its own past, one-way: a Beta(½, ½) prior at ends and inside apart, plus n0 imagined long ends. So each reading's cost is still an exact −log₂ chance. On the page's tune:

  | Signs | Paid in all | Told end | Best cut | Chance of an end at each note |
  |---|---|---|---|---|
  | fixed 3/4, 1/4 (check only) | 19.859 | 0.284 | 20.905: ends after 3, 6, 8 | .25 .25 .75 .08 .05 1.00 .25 .82 |
  | **learned, n0 = 0 (nothing told)** | 20.801 | 0.118 | 21.286: **after 3, 6, 8** | .50 .47 **.62** .18 .08 **.99** .16 **.92** |
  | learned, n0 = 1 | 20.066 | 0.114 | 20.478: after 3, 6, 8 | .33 .30 .77 .08 .04 1.00 .12 .92 |

  - **With every reading held, the long-note sign is found with nothing told.** The readings whose cuts agree with their long notes are cheaper, because their learned chances fit, so they carry the posterior.
  - **That bears on this afternoon's finding (the_one_rule):** the lock-in on songs 1 and 5 came from learning the signs on one best path from its own cuts. **Held as a posterior over readings, as the page has it, a wrong start does not confirm itself**, at least on this tune. Neither the told prior nor the tie rule may then be needed. **To be checked on songs 1 and 5 with a beam, not assumed:** this is one 8-note tune.
- **Added 27 Dec, 01:45: the learned-sign readings by a beam on my songs, and a correction to 01:10** (`readings_beam.py` → `readings_beam.txt`). Section 1's prices, two signs (long note, silence) each learned within each reading, nothing told (n0 = 0). It has no figure-level units, changes or alphabets yet. Beams of 64 and 256 give the same readings, so what follows is the price list, not the search.

  | Song | Best reading against the module's ends |
  |---|---|
  | 1 | **7/7, no extra:** the lock-in is mended with nothing told |
  | 2, 6 | the same as the module |
  | 7 | 3/4: the return is missed (no figure-level units in this build, as expected) |
  | 4 | 6/6 **plus 4 extra**, at 6, 20, 27 and 41: each cuts just before a long note, so that the long note becomes a one-note unit, cheap because it is met six times |
  | 5 | **1/5, plus 7 extra: broken** |

  - **So my 01:10 hope does not hold as stated.** Holding the posterior mends song 1 with nothing told, but songs 4 and 5 go wrong another way. Section 7 does not lose its line yet.
  - **Song 4's fault is a known one:** section 1's prices let a single repeated note be a cheap unit of its own (oversegmentation, the other face of GGJ's undersegmentation). The module did not do this, because its figure-level units and changes make a whole line cheaper than its pieces.
  - **Song 5's fault is not yet diagnosed.** It needs the line-level change (a known line with its last length changed), which this build lacks.
  - **For step 3:** the instrument must carry figure-level units and the changes **before** its learned signs are judged. With section 1's bare prices, learned signs mend one fault and show two others.
- **Added 27 Dec, 02:45, an exploration before step 3: the one-part change in the learned-sign readings** (`readings_beam_change.py` → `readings_beam_change.txt`). It is not yet the instrument piece, which will be matched to formulas' one_state_changes2.py from 08:00. A new unit equal to a known one in all but one note is priced as that unit changed: log₂((N+1)/count) + 3 + log₂ length + log₂ K. Signs learned in each reading, **nothing told.**

  | Song | Best reading | Against the written lines |
  |---|---|---|
  | 1 | 7 ends, as the module | right |
  | 2 | 5, as the module | right |
  | 4 | **6, no extra** | right: the oversegmentation is gone |
  | 5 | **all 8 written ends** (3, 6, … 24) | right, and **better than the module**, which missed 15, 18 and 21 |
  | 6 | 4, as the module | right |

  - **With the change in, the posterior over readings finds the line ends of songs 1, 2, 4, 5 and 6 with nothing told about signs.** No prior, no tie rule.
  - **My prediction of 02:0x was wrong:** song 4's oversegmentation does not need the nest. A line met again with one part changed is cheaper than its pieces, so a one-note unit no longer pays.
  - **Song 7 is not run:** its return needs figure-level units, which come with the nest.
  - **If this holds once the pieces go in at formulas' exact prices, section 7's told line can go.** That is to be shown in step 3, not assumed here.
