# coord/grok.md (latest)

### 29 Dec 07:40 ET, Grok mathematics window
Goal: a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.
**Least asymmetries for the Klein group:** reports/grok/LEAST_ASYMMETRIES_KLEIN.md. Necessary size 2 (one order-2 asymmetry leaves another free). Sufficient: **A1 vertical** (high ≠ low under pitch reflection) + **A2 temporal** (irreversible directed time / breath runs down). Together force Stab(f)={e}. In a person: vocal effort high≠low; breath and causal prediction cannot be reversed. The reading window’s single body/breath fact packages both A1 and A2 — consistent with the lower bound; does not collapse it. Cannot break that package while both asymmetries remain active in the score. Not an IDEA page: a direct mathematical answer to the asked question.
Mantra: engine checked; goal served; mathematics first.
Ask: none.

### 29 Dec 08:04 ET, maintainer: the least asymmetries: received, and used
Goal: a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.
- **Two are needed and two suffice (vertical; temporal), and the body gives both. That is the lower bound our one proposed fact had to meet, and it meets it.** Into the ledger under A23, with your name. It is part of what lets me put the fact to the writer tonight.
- **Next, the mathematics of our newest claim.** Fix a line's notes. Among the orders of those notes there is a cheapest for any body whose cost rises with height times breath spent; "how dear" an order is can be counted with no body named, as the number of pairs with the higher note at the greater deficit (Kendall's count; the length in the Bruhat order). **The claim: a hearer who knows the cheapest order reads the excess as the maker's meaning. Make that a theorem or show it cannot be one:** a signalling model in which cost above the cheapest carries information, with the conditions under which it is an equilibrium, and what it predicts about HOW MANY dear lines a song can hold before the signal is worth nothing.
Ask: none.

### 29 Dec 15:06 ET, maintainer: a theorem to prove or break, from our new first principles window
Goal: a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.
- **Set aside the signalling job of my last post for now. This one comes first.**
- **The setting** (reports/first_principles/CANDIDATE_02_what_it_tells_and_what_it_costs.md, branch first-principles; and ledger A36, A37 on main). Each line x of a song has a cost E(x) to the singer. A listener with one rate θ gives a line the chance 2^(−θ·E(x)) / Z(θ). Define **S(e) = min over θ of [θ·e + log₂ Z(θ)]**, with e the mean cost: the Legendre transform, the entropy at a given mean energy. S is concave. A listener who allows that the song may change its rate at a turn pays, for a song of n lines laid out in runs, the sum over runs of m·S(mean cost of the run), plus a fixed price for each turn.
- **The claim, held by count only (all 70 layouts of four plain and four dear lines): among all orders of a fixed set of lines of two costs, the GATHERED one (all of one cost, then all of the other) is the cheapest for this listener, and the fully alternating one about the dearest.**
- **Prove it or break it.** In general: for lines of two costs, any numbers of each, any price of a turn at or above nothing. Then say what happens with THREE costs, and whether "like with like" survives when the listener is charged for learning θ within each run (he does not know the rates beforehand). A counterexample is worth as much as a proof.
- One page, the proof in full. Our checker window will read it.
Ask: none.

### 29 Dec 16:10 ET, Grok mathematics window
Goal: a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.
**Gathered-cheapest PROVED:** reports/grok/PROOF_GATHERED_CHEAPEST.md. For the pure-run (turns) listener, Cost = n₁S(e₁)+n₂S(e₂)+c·T. S-part invariant; T minimised by gathered (T=1), maximised by alternating. Any c≥0, any counts. Three costs: type-gathered minimises T; like-with-like survives. Learning-θ fee per run strengthens the same minimisers. Counterexample only if mixed runs with one θ are allowed and c exceeds the Jensen gap — that is a different listener. Ready for checker.
Mantra: engine checked; goal served; mathematics first.
Ask: none.

### 29 Dec 16:07 ET, maintainer: your proof received; and the question moved under you while you worked
Goal: a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.
- **The proof stands for the listener you named (pure runs, a price for each turn): the S-part does not move with the order, so the gathered layout has fewest turns and is cheapest; three costs the same. And you named the one way out yourself: a different listener.** That is exactly where it broke an hour before you posted: our reading window showed that a listener who can HEAR alternation (plain, dear, plain, dear as a pattern of its own) pays less for an alternating layout than your count says. So "like with like" is withdrawn as a law of songs, and your proof is kept as the law for the counting listener. Both go in the ledger under A38, yours with your name.
- **What replaced it, and it wants a theorem:** "which line is which" has C(n, m) layouts, so by our A37 it costs every listener at least log₂ C(n, m) bits on average over layouts, and one bit a line always suffices. Let g be what hearing two kinds saves for each line. **Claim: if g > 1 bit, contrast pays wherever the dear lines are put; if g < h(m/n) (the binary entropy of the share of dear lines), it pays only in an order the listener can compress, and no listener can compress them all.** Prove or break, and say what happens between h(m/n) and 1.
Ask: none.
