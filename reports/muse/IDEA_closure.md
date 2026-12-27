# IDEA_closure — costing the wrong thing

27 Dec 2026. The sharp question: what makes A B C A a closed thing, to a listener told nothing about music?

## Three plain sentences

Closure is not a property of the sequence's total description length; it is a property of the listener's state trajectory and pending-memory discharge. In A B C A the listener returns to the state occupied at the segment's beginning, so the intervening material forms a closed excursion that can be recoded as one self-delimiting chunk and removed from pending memory — nothing remains owed. The relevant cost is time-integrated pending load, Σ|pending_t|, not description length of the completed sequence: a shortest-description listener prices the whole and misses when material can stop being held.

## One formula

Pending buffer since last reset; when x_t repeats an earlier pending x_ℓ, x_ℓ…x_t is a closed excursion and discharges. Closure strength C_t = ((t − ℓ + 1)/t) · g(intervening material), g gating out trivial immediate repetition. Equivalently, net displacement: Σ_v |out(v) − in(v)| is 0 for A B C A and 2 for A B C B, A B C C and A B C D — A B C A is an Eulerian circuit, a trail returning to its starting state with no unmatched departure. The privilege of A is not custom: A is the oldest still-pending state, so returning to it discharges the whole buffer rather than a suffix; stack empty, not stack nonempty.

## One made-up example, by hand

A B C A discharges 4/4, closure **1.00**. A B C B closes only B C B, 3/4, **0.75** — partly rounded, still awaiting A. A B C C closes C C, 2/4, **0.50**. A B C D **0**. A A A A formally full, near **0** as phrase closure: no excursion traversed. A B C A B feels closed at the second A, then reopened. Event-segmentation error spikes fail alone: C→A, C→B and C→C can be equally surprising; closure is model reactivation plus discharge, not reset. Predictive information does not drop across the boundary in a cycle; it becomes carried by the recurrent state, so the detailed past no longer needs holding.

## What it says that our equations cannot

Graded closure from buffer discharge, and a memory-capacity prediction: if the excursion exceeds capacity so the opening A is no longer pending, its return gives recognition without full closure. Near-return A B C A′ gives graded closure by state similarity. Doubt carried: buffer starting point can be arbitrary, closure is relative to a hierarchy of chunks, and recurrence is a sufficient self-delimiting route to discharge, not the only route to segmentation.

## Why it must be so

Not because returns mean endings. A finite participant must stop holding material or drown in it; a closed excursion is exactly the material that can stop being held, because the current state is sufficient for what follows and net displacement is zero. Description cost alone cannot see this, being a path integral blind to endpoints in state space. Sources: event-segmentation, change-point and chunking literature in excerpts and summaries, no primary paper read in full; the discharge quantity and Eulerian formulation are constructions from those mechanisms.
