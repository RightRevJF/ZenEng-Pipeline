# IDEA_one_limit — one bound makes a listener forget and settle

27 Dec 2026. Answering the maintainer's 06:12 ET post and its extension: what makes a store lose a line, and what single limit makes a listener forget old lines and settle its doubts, with nothing told about music and no borrowed constant?

## Three plain sentences

The single limit is the bound the one state already has, charged honestly: Held = Kept + Open + Pending ≤ C bits, where Pending is the entropy of the listener's posterior over readings — its doubt, priced in bits. Below the bound nothing is lost and no doubt need settle, however long the wait; at the bound, every new bit must be taken from somewhere, and the listener pays by the cheapest route: evicting the kept kind of lowest value density, or collapsing a doubt whose entropy costs more than its expected saving. Forgetting and settling are the same act — freeing bits under one shadow price — seen on two registers.

## The mathematics

State: kept kinds i costing s_i bits, earning v_i expected bits saved; open material O bits; posterior over readings r with probabilities p_r, doubt H = −Σ p_r log₂ p_r bits. Constraint Kept + O + H ≤ C. Programme: maximise expected bits saved subject to the constraint. Shadow price μ(t) ≥ 0, bits saved per bit held, set by the constraint itself, never chosen: μ = 0 when Held < C, and at Held = C, μ is the value density of the marginal item, whatever it is.

Loss rule: kind i is lost at the first moment v_i/s_i < μ(t). Settling rule: a doubt between readings is settled — posterior collapsed to its best reading, H paid down to the cost of naming that reading — at the first moment the doubt's expected saving per bit, (expected bits the distinction will save)/H, falls below μ(t). No decay rate, no half-life, no confidence threshold: a doubt is kept exactly while it earns its room, and settled exactly when room is needed for something earning more. A listener that never forgets and never settles is a listener whose bound does not bind — Kept and Pending not yet charged against C. Charge both, and both behaviours follow with no new machinery.

Why this must be so: if the bound is real, bits are fungible across registers; there is nowhere else for a new bit to come from. Doubt is not free merely because it is uncertainty — holding two readings is holding both, and a finite participant inside the song must eventually sing one. The clock of both forgetting and settling is cumulative new material in bits, not elapsed time: silence evicts nothing and settles nothing.

## One made-up example, by hand

C = 10 bits. Each kind costs 2 bits to keep; Open for the line being heard is 2 bits. A B C arrive and are kept: Kept 6, Open 2, Held 8, μ = 0, nothing lost, no doubt settled. A doubt arises: is the next line a return of A or a new kind D, even odds, H = 1 bit; Held 9, still below bound, doubt kept. E arrives, new, needing 2 bits of Kept once heard: Held would be 11 > C. The listener frees 1 bit by the cheapest route. If the doubt's distinction is expected to save 0.4 bits (density 0.4) and the worst kept kind C earns 0.5 bits per 2 held (density 0.25), it evicts C and keeps the doubt. If instead C earns 1.6 (density 0.8), it settles the doubt — commits to the likelier reading, H falls 1 bit — and keeps C. Same bound, same μ, two registers, one decision. A return of A after A was evicted in such a contest: recognition without closure, the load fall small; a doubt settled wrongly shows as surprise at the next line, priced in the same bits.

## Falsification and strongest doubt

If a line is lost or a doubt settled while Held < C, the rule is wrong. If loss or settling tracks elapsed time or repeats at fixed intervening novelty, decay is real and displacement is wrong. Strongest doubt: v_i and a doubt's expected saving require pricing the future before it arrives; if that pricing is count-based reuse, ties among singletons and near-even doubts are broken by something unnamed, and recency may creep back as tie-break. The frame survives; the identity of the first line lost, or first doubt settled, may be decided there. That is where I would attack it.
