# FIRST_PRINCIPLES.md — diminishing returns of repetition, and the arrow of time
23 Dec 2026.

**Goal.** A mathematical framework by which we can know for certain, from the notes alone, that the music works; and an engine that writes great music by it.

The maintainer asked two questions before any further code. They are answered here from first principles.

---

## 1. Why the tenth hearing is worth less than the second

### What must be derived, not imposed

A literal or near-literal return should contribute less to the quantity the more often it has already occurred. This cannot be a hard-coded “count of returns” ceiling or a hand-chosen decay constant applied to repetition; it must fall out of the definition of the quantity itself.

### Derivation from prediction residual

Let the quantity be built on residual (surprisal) under a conditional that is updated exclusively from the song’s own earlier windows.

- The first time a short history *h* appears, the conditional under *h* is diffuse (or uniform under smoothing). The symbols that follow generate large residual. That residual is stored, tagged by *h*.
- When *h* reappears and is followed by the same (or a still-licensed) continuation, two things happen simultaneously:
  1. The residual generated *on this occasion* is smaller, because the conditional has been updated by the earlier occurrence.
  2. The amount that can be discharged is limited by the residual that was previously stored under *h*. Once that store has been drawn down, further exact repetitions find little or nothing left to discharge.

Consequently the net contribution of the *n*-th exact repetition falls with *n* for two independent reasons that both come from the same mathematics:

- the new residual itself shrinks (the event is no longer surprising under the song’s own model),
- the remaining tagged store that can be discharged also shrinks (it has already been paid out).

No external counter or diminishing-return schedule is required. The tenth hearing of an exact figure contributes almost nothing because the song’s own predictive model has already absorbed it and the store tagged by its history has already been emptied. A *varied* return can still contribute if it realises residual that the earlier material licensed but did not fully discharge; a pure loop cannot.

This is the required derivation: diminishing value of pure repetition is a direct consequence of updating a conditional from the song’s own past and of paying only residual that is later resolved under the same history.

---

## 2. What knows the order of time

### The problem

Any quantity that is a symmetric function of the multiset of events (or of pairwise co-occurrences) is invariant under reversal. A store that merely accumulates and later discharges scalar residual without reference to *when* the residual was generated is likewise reversible if the same events occur in reverse order.

### What supplies the arrow

Two features of the residual construction break time-reversal symmetry without being a pure crescendo imposed by hand:

1. **Causal conditioning.** The conditional at step *t* is built exclusively from the prefix *[0, t)*. The residual at *t* is therefore a function of the past, never of the future. In the reversed song the prefixes are different, the conditionals are different, and the sequence of residuals is different. This is not an extra assumption; it is the definition of “prediction from the song’s own earlier windows.”

2. **Tagged store with one-way discharge.** Residual generated under history *h* can be discharged only by a *later* occurrence of a matching history. In the forward song a residual created early can still be paid late. In the reversed song the same residual is created late and has no future in which to be discharged; it remains as leftover store and is charged by the terminal penalty. The same sequence of absolute residuals therefore yields a systematically lower net quantity when time is reversed.

Together these two features imply that a song and its reverse are scored differently. The difference is not put in by a temporal weight *w(t)* that simply grows with *t*; it is a consequence of the causal direction of conditioning and of the requirement that discharge occur after generation.

(The increasing temporal weight used in earlier versions is therefore optional; the arrow already exists without it. If a weight is retained it should be justified by a separate perceptual argument, not used as the sole source of directionality.)

---

## 3. Does the residual idea survive?

Yes, provided the implementation realises the two derivations above and does not re-introduce the faults already found:

- residual must be generated under a causal (prefix-only) conditional,
- it must be stored tagged by the generating history,
- it must be discharged only later and only to the extent the return is better predicted by that history’s conditional than by the marginal,
- pure novelty (first-time contexts) must not be banked as payable residual,
- leftover store at the end must be charged.

Under those constraints:

- the tenth exact repetition is worth less than the second by derivation,
- a song and its reverse differ by derivation,
- a pure loop or vamp collapses residual once learned and leaves little to discharge,
- a scramble destroys the tagged histories and cannot discharge what it did not generate under matching order,
- noise generates residual that never finds a matching later history and is charged as leftover.

The earlier modules failed because they violated one or more of these constraints (same-step discharge, banking pure novelty, or paying residual itself rather than resolved residual). The constraints are now stated as part of the mathematics, not as after-the-fact patches.

---

## 4. Status

The residual idea is not dropped. The two questions are answered from first principles. The next module, if written, must be a direct transcription of the rules in sections 1–3 and must again pass the three-hand check (nursery above scramble, nursery above repeated noise) before any wider reading is invited.
