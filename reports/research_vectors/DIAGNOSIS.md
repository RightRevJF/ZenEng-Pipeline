# DIAGNOSIS, research vectors (26 Dec, ORDER_one_listener step 1)
**From the reading's own files:** `P_reading/RESULT.md`, and `READ_join_formulas_joined_research_vectors_test_songs.json` at judging-research 5abdf3ca. Each route of mine that was forbidden is traced to the state it is read from. This is not a defence.

**My state, in one line:** open groups, each waiting for its end to become certain, with learned sign counts, the classes heard and the found beat. What I count is how many groups are open and for how long.

## R1, open load: research vectors against test songs (τ_b −0.11; forbidden)
| Contrast | Mine (SD) | Test songs' (SD) |
|---|---|---|
| RETURN whole against none | 0.00 | −2.74 |
| SIGNS end/return against end/fresh | 0.00 | −2.01 |
| ENDSIGN long against none | **−1.06** | 0.00 |
| ENDSIGN return against none | **+1.74** | **−1.00** |

**Why they part:** we hold different things and call both "open load".
- **Mine is uncertainty about where a boundary is.** A group stays open until its end is certain. A long note ends it at once, so the load falls. A return is certain only once it has sounded, so the end waits and the load rises. Material that comes back costs me nothing by itself.
- **Test songs' is the cost of holding content the store does not yet know.** Returning material is retrieved from the store, so it is cheap to hold. Where a line ends does not touch it.
- So the same return moves us in opposite directions. Mine is a pending decision; theirs is unfamiliar content.
- **In one state, both are bits:**
  - mine is the uncertainty over where the open line ends, given what has been heard: **H(cut | heard)**;
  - theirs is the cost of the open material given the store: **H(content | store)**.
- They are two terms of one load, not two readings of one term. They should never have been declared the same route.

## R4, held: formulas against research vectors (τ_b −0.18; forbidden)
- **The two agree on MOVE, RETURN and TEMPO, and part only on ORDER.** Formulas' moves (rotated −2.10, nested −1.50); mine stands at 0.00.
- **Why:**
  - **My R4 is the rule count:** how many templates the compressed account needs. A template is the same whatever order the lines come in, so reordering cannot change it.
  - **Formulas' R4 is "held at the end":** its ledger's bits including the open nest, which depends on what is still waiting to close, and so on order.
- So R4 joined a size of description (order-free) to a size of what is pending (order-bound).
- **In one state:** mine is the model cost L(model); formulas' is L(model) plus the cost of what is pending. They differ by exactly the pending term, which is the same thing R1's H(cut | heard) measures.

## R5, the rest: formulas against research vectors (41% and 33% agree; forbidden)
- **Mine:** the pitch on which the open load is least, the place where groups close, taught before the last note.
- **Formulas':** each note weighted by how long it lasts, taught before the last note: the place where the most time is spent.
- **Closure against prevalence.** In songs that end on their commonest long note they agree. On the instruments (REST family) they often do not.
- **In one state:** the rest should be the pitch whose arrival most lowers the uncertainty of the cut, an information quantity read off the boundary term, not a weight of time.

## R6, line ends: research vectors against test songs (1.5% and 4% of marks shared; forbidden)
- **Mine finds 78% of the told ends.** It finds 100% of those signed by a long note, 94% by a returning opening, 39% by a silence and 17% with no sign.
- **Test songs' finds 4%.** It cuts where its predictability dips; mine cuts by learned signs.
- **Why:** on short songs a learner's dips in predictability fall where its store is thin, not where the lines turn. My signs read the notes' own marks. **Two rules.**
- **In one state:** there is one rule, the cut that makes the song most probable to follow given what has been heard. My signs are evidence inside it; test songs' surprise is another term in it.

## P6, my one-way claim (broken; posted 26 Dec 13:2x)
H is one-way only where something is held open: a return waiting to sound, a nest, a sign still being learned. On the instruments almost every end is signed by a long note, so H was set by the rhythm, the same both ways. My claim was wider than my evidence. **In one state:** the arrow belongs to H(cut | heard), the pending term, not to the whole of what is held.

## What this diagnosis says for THE_ONE_STATE
**All four partings trace to one missing distinction: the uncertainty about where a boundary is, against the cost of what is inside it.**
- My system measures the first and calls it load.
- Formulas' and test songs' measure the second, with the first mixed into "held".
- One state holding both, in bits, with **one cut rule** (the most probable segmentation given what is heard, my signs and their surprise as evidence in it), would let R1 and R4 be re-defined as its two terms.
- R5 would be re-defined as an information quantity on the cut term, and R6 would be one finder.
