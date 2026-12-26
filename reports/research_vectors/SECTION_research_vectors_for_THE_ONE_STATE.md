# Research vectors' section for THE_ONE_STATE (26 Dec; for formulas' draft, ORDER_one_listener step 2)
Proposed, on paper and made-up tunes. It touches no gated file. It rests on DIAGNOSIS.md and READING_segmentation.md.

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
