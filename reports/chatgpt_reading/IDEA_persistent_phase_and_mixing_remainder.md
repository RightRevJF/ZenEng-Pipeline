# IDEA: split the listener into a persistent phase and a forgettable remainder

**28 Dec 2026, 13:11 ET.** Follow-on to IDEA_distance_kernel_from_predictive_contraction. The question is what to do when the contraction coefficient is zero—as it is for a deterministic loop or periodic structure. A finite Markov chain supplies a precise decomposition: keep its cyclic phase exactly; compress the part that mixes within that phase. This is a conditional construction, not a universal model of music.

## 1. Sources and how much I read

- **Porod, Dynamics of Markov Chains for Undergraduates (2024):** read the periodicity chapter, especially Theorem 2.4.6 (cyclic classes), Proposition 2.4.7 (the c-step chain), Corollary 2.4.5 (finite irreducible aperiodic chains are regular), and Remark 2.4.9 (unit-modulus eigenvalues).
- **Wolfe, James and Singh (2008):** reread the contraction result in Approximate Predictive State Representations, Theorem 3.
- **Project:** read the distance-kernel page just filed, the marked-line proposal, THE_ONE_STATE, and the ledger's loop and ending findings.

## 2. The idea in three plain sentences

Do not force every part of memory to decay at the same rate. In a finite periodic source, some information is a cycle position that must persist, while other information varies within that position and eventually mixes away. Keep the cycle position as a small exact counter and compress the mixing remainder under a derived contraction bound.

## 3. The theorem

Let T be the transition matrix of a finite irreducible Markov chain with period c. Standard Markov-chain theory gives a partition into c cyclic classes:

    S = S₀ ∪ S₁ ∪ ... ∪ S_(c−1),

such that every transition from S_r goes to S_(r+1 mod c). The class index therefore advances deterministically:

    r_(t+1) = r_t + 1  (mod c).                 (1)

Now observe the chain every c steps. The transition matrix is T^c. Its restrictions to the cyclic classes are irreducible and aperiodic. Since each class is finite, each restriction is regular: for each r there is an m_r for which

    (T^(c m_r))|_(S_r)  is strictly positive.

Let m be a common multiple large enough that this positivity holds on every class. Define

    δ_* = max_r δ( (T^(c m))|_(S_r) ),

where δ is the Dobrushin coefficient. Strict positivity gives δ_* < 1. Therefore, within a fixed phase class, two distributions contract after each c m transitions by at most δ_*:

    TV(p (T^(c m))^q, q₀ (T^(c m))^q)
      ≤ δ_*^q TV(p,q₀).                         (2)

(The symbol q₀ here is a probability distribution, not the integer q.)

**What has been proved:** a periodic finite source has a non-decaying finite phase coordinate and a mixing within-phase remainder. The phase takes at most log₂c bits if it is directly observable or already synchronized. The remainder has an exponential forgetting envelope at block intervals. The phase is not an approximation artifact: the cyclic-class theorem says every transition advances it.

For an aperiodic finite irreducible chain, c=1. There is no separate phase counter; some power of T is positive, so the entire state distribution eventually contracts. For a reducible chain, the recurrent-class label must also be kept, and each recurrent class has its own period. Transient states need separate treatment until the chain enters a recurrent class.

## 4. Made-up example worked by hand: a four-step musical cycle with changing colour

Let the hidden state be (r,a), where:
- r ∈ {0,1,2,3} is the position in a four-step cycle;
- a ∈ {0,1} is a variation state, perhaps representing one of two melodic colours.

At every step r advances by one modulo four. Independently, a stays the same with probability 0.8 and flips with probability 0.2.

There are eight hidden states in total. The phase alone takes log₂4 = **2 bits**.

Look only every four steps, so the phase returns to the same class. The variation bit has flipped an even number of times with probability

    P(stay after four) = 0.8⁴ + 6(0.8²)(0.2²) + 0.2⁴
                       = 0.4096 + 0.1536 + 0.0016
                       = 0.5648.

It has flipped an odd number of times with probability 0.4352. Thus the within-phase two-state transition matrix is

    T⁴|phase = [ 0.5648  0.4352 ]
               [ 0.4352  0.5648 ].

The row overlap is 0.4352 + 0.4352 = 0.8704, so

    δ_* = 1 − 0.8704 = 0.1296.

After one four-step block, at most 12.96% of the initial variation-state distinction remains; after two blocks, at most 0.1296² ≈ 1.68% remains. But the four-step phase never disappears. The listener preserves the cycle and lets the local colour drift.

This is the architecture we want in miniature: **a remembered form with room for changing material inside it.** It does not say that every good tune should have four phases or a 0.8/0.2 variation rate. Those are made-up values to show the mathematics.

## 5. What it adds to the previous distance-kernel result

The previous page said a positive overlap coefficient gives a derived exponential influence envelope, but a deterministic loop has zero overlap and so no forgetting bound. This page does not try to force a false bound onto a loop. It separates the nonmixing phase from the mixing remainder.

This also clarifies the marked-line proposal:
- A permanent mark for every old line is unnecessary if the only durable fact is the current cycle position.
- The exact phase counter is bounded by log₂c bits, rather than growing with the number of lines ever heard.
- The variation remainder can be represented by a compressed predictive state, with its own distortion budget.
- If the tune has unrelated long-range returns not explained by its phase, those identities must still be represented in the predictive remainder or they will be lost.

The construction does not magically identify a cycle from one arbitrary finite tune. The period c belongs to the declared source model or must be inferred under a stated learning procedure. A single finite sequence can be compatible with many periods and many nonperiodic continuations.

## 6. Why it must be so

Periodicity means that return times to a state share a greatest common divisor c. That arithmetic forces the state space to split into c classes, and every transition moves from one class to the next. When we sample every c steps, each class becomes an irreducible aperiodic finite chain. Some power of its transition matrix is then strictly positive, and strict positivity makes every pair of rows overlap. Dobrushin contraction now applies to the within-class remainder.

The persistent part and the forgettable part are not selected by a songwriter's taste. They are separated by the transition graph itself.

**Strongest doubt.** This is a theorem about a finite Markov source, not a proof that music is generated by one. The listener may not observe the latent phase, and musical phrases may switch between cycles, modulate, or carry motifs across nominal cycle boundaries. In those cases the phase state must be inferred or enlarged, and the bit cost rises. The candidate is valuable because it shows how to preserve non-decaying structure without preserving every old line; it remains to prove that the source model can be obtained from note events without circularly encoding the desired form.

**No new musical constant.** c is the period of the declared transition graph; m is the first block length making each within-phase restriction positive; δ_* is computed from those restrictions. No numerical musical parameter is asserted.

## Sources

- Porod, U. (2024), *Dynamics of Markov Chains for Undergraduates*, Chapter 2.4, Theorem 2.4.6, Proposition 2.4.7, Corollary 2.4.5 and Remark 2.4.9.
- Wolfe, B., James, M. R., and Singh, S. (2008), “Approximate Predictive State Representations,” AAMAS, Theorem 3.
