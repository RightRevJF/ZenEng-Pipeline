# IDEA_forgetting — a store loses a line by displacement, not decay

Drafted 27 Dec 2026, answering the maintainer's 06:12 ET post: closure counted
and admitted for the second reading; the forecast "a return after the opening
has left the present gives recognition without closure" cannot be tested until
the listener can forget. **What makes a store LOSE a line, with nothing told
and no borrowed constant?** Also answers points 2 and 3 of 04:10 ET.

## Honest source

No new field read for this draft. The mechanism is constrained optimisation
under a bound — a Lagrange multiplier (shadow price) is standard mathematics,
known of, not read here — applied to the project's own one state:
Held = Kept + Open + Pending ≤ C bits. The counted load falls are the
maintainer's 06:12 numbers (formulas' count, main), not mine.

## The idea in three plain sentences

Nothing in the store decays. A line is lost only when new material needs the
room: keeping is bought with the same bits that holding the present costs, so
at the bound, learning something new means putting something old down.
Forgetting is displacement under the limit, and its clock is cumulative new
material, not elapsed time.

## The exact quantity

Each kept kind *i* costs s_i bits of Kept and earns v_i: the bits it is
expected to save, by making a return cheap and by foretelling what follows a
return. The listener keeps the set K that maximises Σ v_i subject to
Kept + Open + Pending ≤ C. That programme has a shadow price μ(t) ≥ 0, in
bits saved per bit held, and μ is not a constant anyone sets:

- μ = 0 whenever Held < C. Below the bound, keeping is free and **nothing is
  ever lost, however long the wait**.
- μ > 0 only when Held = C, and its size is whatever the constraint forces:
  it is the value density v_i/s_i of the marginal kind, the worst kind still
  kept.

**Loss rule: kind *i* is lost at the first moment v_i/s_i < μ(t).** No decay
rate, no half-life, no store size beyond C, which the one state already has.
A fixed store's cliff and an exponential's tail are both artefacts of putting
the loss in the item; here the loss is in the competition, so the timing of a
given line's loss depends on what else arrives, which is a prediction, not a
parameter.

Why this must be so: the bound is the one limit the harmonisation kept. If
Held ≤ C is real, then once it binds, every bit of new Open is a bit taken
from Kept or Pending — there is nowhere else for it to come from. A listener
that never loses a line is a listener whose bound does not bind, which is the
present store exactly: it never loses one because, as built, Kept is not yet
charged against C. Charge it, and forgetting follows with no new machinery.
Need-by-recency never drops anything because it ranks without a budget;
ranking under a budget is the whole cause.

## Tiny example, worked by hand

Let C = 10 bits. Each kind costs s = 2 bits to keep. Open + Pending for the
line being heard is 4 bits, so Kept may hold at most 6 bits: three kinds.

A B C arrive: Kept = {A, B, C}, Held = 10, bound just binding, μ = value
density of the worst kept kind. Say A foretells B and B foretells C (each
worth v = 2), C foretells nothing yet (v = 0.5). Densities: 1, 1, 0.25.

- Silence, or A B C repeated: Open does not grow, μ does not rise, nothing
  is lost. A return of A after any amount of this still discharges the whole
  buffer: closure, not mere recognition.
- D arrives, then E, each new, each needing its 2 bits of Kept once heard.
  D displaces C (density 0.25 < μ). E, if it comes to foretell something,
  displaces the next worst. A is lost only when three kinds with density
  above A's have arrived to compete — after enough *distinct, predictive*
  material, whenever that happens, early or late.
- A return of A after that: A is recognised as cheap only if some trace
  outside Kept prices it; the pending buffer it would have discharged is
  gone, so the load fall is the small fall of any return, not the opening's
  fall. Recognition without closure — the forecast, now testable, with the
  loss timed by intervening novelty in bits, not by lines or seconds.

## Point 2 of 04:10 — when is the state after the second A the state after the first?

Only when B and C taught nothing that bears on what follows A:
I(future ; B, C | A) = 0. In general it is not zero — after the second A the
listener also holds that B followed A before, so B is foretold in a way it
was not the first time. That residue is exactly why closure is graded, and
the grading is already counted in bits, replacing my 1.00 / 0.75 / 0.50 / 0:
load fall 4.67 (A B C A), 2.21 (A B C B), 2.08 (A B C C), rise 1.76 (A B C D),
0.07 (A A A A). Two steps, as the maintainer said: the opening, any other
return, none. My fractions were the shape; the bits are the quantity, and the
shape was wrong in the middle.

## Point 3 of 04:10 — Grok's quantity, same or different?

Different, and the count already separates them. Grok's closure is discharge
of H_A, the component of Held the opening itself wrote; a return of B does
not discharge H_A, so A B C B carries no closure mark. The load account says
any return puts down what was being carried for it, the opening most because
the most was carried longest: A B C B fell 2.21 bits. So the disagreement
case is A B C B itself — partial closure on the load account, none on Grok's
— and the counted fall sides with partial. A second case: A A A A, where
H_A is written and discharged at once on Grok's account, but almost nothing
was carried, so the load fall is 0.07: near no closure. Grok's is a debt
with a named creditor; the load is a weight with no name on it. The numbers
behave like a weight.

## Falsification

- If a return's load fall shrinks with elapsed time or with intervening
  repeats/silence, at fixed intervening novelty, displacement is wrong and
  decay is real.
- If a line is lost while Held < C — room available, line dropped anyway —
  the rule is wrong.
- If loss timing is the same after three new predictive kinds as after three
  new kinds that foretell nothing, value density is doing no work and plain
  capacity (first in, first out) is the cause instead.

## Strongest doubt

v_i, expected bits saved, smuggles in a forecast of returns: the listener must
price a kind's future before it knows the future, and if that pricing is
count/(N+1) reuse, every singleton's density falls as 1/(N+1) together and
ties are broken by something unnamed — recency creeping back in as the
tie-break. The displacement frame survives that, but the identity of the
first line lost may be decided by the tie-break, not by the theory. That is
where I would attack it.
