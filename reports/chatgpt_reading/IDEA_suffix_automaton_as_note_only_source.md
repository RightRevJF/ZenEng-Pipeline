# IDEA: a tune can supply its own empirical predictive source through a suffix automaton

**28 Dec 2026, 13:22 ET.** This addresses the missing source law in predictive rate-distortion without importing a corpus: derive a finite empirical distribution of futures from the tune's own repeated note-patterns. A suffix automaton groups substrings by the exact set of positions where they end; equal end-position sets imply equal empirical distributions of future continuations.

## 1. Sources and how much I read

- **Suffix automaton / DAWG construction:** read the complete cp-algorithms treatment of end-position equivalence, suffix links, minimality and linear-time construction. Each state corresponds to one end-position equivalence class of substrings; the automaton has at most 2n−1 states for a string of length n.
- **Tikhomirov, “Suffix Automaton” lecture notes (2018):** read the definition of the substring language and right-context states.
- **Still, Crutchfield and Ellison (2007/2010):** reread the predictive-equivalence definition: histories are equivalent when they induce the same distribution over futures.
- **Project:** read the finite-state predictive rate-distortion page, Parry-graph generator page and note-only finite-state predictability profile.

## 2. The idea in three plain sentences

Treat every occurrence of a note-pattern in the tune as a sample of what can follow that pattern. Two patterns that end at exactly the same positions have exactly the same set of continuations, so they can share one predictive state. The suffix automaton builds these equivalence classes directly from the notes, giving a note-only finite graph that can then be compressed under a hard state budget.

## 3. The construction

Let the completed tune be a finite string x₁…xₙ over a declared note-event alphabet Σ. For any nonempty substring w, define

    endpos(w) = { j : w ends at position j in x₁:n }.

Two substrings are end-position equivalent if

    w ~end v  iff  endpos(w) = endpos(v).

The suffix automaton has one state for each such equivalence class, plus the initial state. It recognizes every substring of the tune; for a string of length n it has at most 2n−1 states.

Now define an **empirical continuation law** for a substring w. Choose an endpoint J uniformly from endpos(w), and let F_H be the next H note-events after J, padding with a special END symbol if the tune finishes before H events are available:

    P_emp(F_H=f | w)
       = |{j ∈ endpos(w) : continuation_H(j)=f}|
         / |endpos(w)|.                            (1)

If w and v have the same endpos set, they have exactly the same continuation multiset, hence

    w ~end v  ⇒  P_emp(F_H | w) = P_emp(F_H | v)   (2)

for every fixed horizon H. So end-position equivalence is a sufficient predictive equivalence under this explicitly declared empirical prior over occurrence positions.

For the next note, the same law gives

    P_emp(a | w)
      = |{j ∈ endpos(w) : x_(j+1)=a}| / |endpos(w)|.       (3)

After observing a, the candidate endpoint set is restricted to those occurrences followed by a. This is exactly the endpoint set for the extended context wa, and the suffix automaton's transition records that update. If no occurrence supports a, the automaton has no such edge; an online listener must use an explicit escape/backoff state and charge for it. Thus the automaton's deterministic transitions implement an empirical filter over possible occurrence positions while the context remains inside the reference tune's substring language.

This supplies a source distribution P_emp for the finite-state predictive-distortion objective:

    D_H(U) = E_emp[ D_KL(
        P_emp(F_H | full history) ||
        P_emp(F_H | S)
    ) ].

The exact suffix automaton is a finite predictive representation for this empirical source. A smaller K-state listener can merge its states by minimizing predictive KL distortion.

## 4. Made-up example worked by hand

Take the five-event sequence

    A B A B A.

The substring B occurs ending at positions {2,4}. The substring AB also occurs ending at positions {2,4}. Therefore

    endpos(B) = endpos(AB) = {2,4}.

If H=2 and END pads the last occurrence, both contexts have exactly the same two continuations:
- after endpoint 2: B A;
- after endpoint 4: A END.

So both empirical future distributions assign probability 1/2 to BA and 1/2 to A-END. The listener has no predictive reason to distinguish B from AB under this empirical law, even though their literal lengths differ.

By contrast, A ends at positions {1,3,5}; its two-event continuations are BA, BA and END-END. That distribution differs from the one for B and AB. A must remain distinct if the listener is to preserve this two-event prediction.

This is a made-up symbolic sequence. The calculation illustrates exact equality of future distributions from identical end-position sets.

## 5. How it could close the source-law gap

1. **No external corpus is needed for the empirical law.** The note sequence itself supplies the occurrence set and its continuation distribution.
2. **The predictive graph is derived from the notes.** Its exact states are end-position classes, not hand-named motifs or manually selected phrase roles.
3. **The hard state cap is applied after construction.** If the suffix automaton has more than K states, compress its predictive states by KL distortion, using the finite-state rate-distortion objective.
4. **The graph can support a generator.** The suffix automaton is acyclic because it recognizes substrings of a finite tune, so the stationary Parry measure does not directly apply. For a finite generation horizon, however, count the number of valid completions from each state and choose outgoing edges in proportion to their completion counts. This gives the uniform maximum-entropy distribution over accepted finite paths.
5. **The listener can update online if the reference tune is fixed.** The suffix automaton is a deterministic automaton over note-events; the current state can be updated as new events arrive. But it is a model built from the completed reference tune, not a universal listener learned from the prefix alone.

## 6. The hostile limitations

- **The empirical prior is a choice.** Uniform weighting over occurrences is natural but not uniquely forced. Weighting occurrences by duration, phrase role or position changes the future distribution.
- **This is retrospective.** Building the automaton from the completed tune uses later notes to define the listener's source law. It is appropriate for note-only analysis of a finished tune or for generating variations from a seed, but it is not an online listener hearing a new tune for the first time.
- **Unique contexts cause memorization.** If every pattern occurs once, the automaton has little merging and the empirical future law simply points to the one continuation that followed each context. The K-state compression must pay for discarding this information.
- **Endpos equivalence is sufficient, not always minimal, for a fixed horizon.** Different endpoint sets can still induce the same multiset of H-step continuations. The predictive KL compression can merge those states further.
- **The automaton's state count is not its total description length.** Its transition table, note-event alphabet and endpoint/count data must be encoded. A suffix automaton has O(n) states and transitions, but its reference string itself costs O(n log|Σ|) bits.
- **It does not prove aesthetic value.** It measures a tune's internal recurrence and continuation structure. A tune can have a compact suffix automaton and still be dull.

**Strongest doubt.** This may be a way to derive a note-only empirical predictive graph, but it risks circularity: the tune defines the source law that then judges the tune. Its value is as a self-consistency diagnostic—does the tune contain recurring contexts with coherent, reusable continuations?—not as an independent proof of greatness. A non-circular test would need to freeze the graph on one portion and score later unseen notes, or use a source model fixed before the tune is generated.

## 7. Why it must be so

If two substrings end at exactly the same positions, every occurrence of either substring is followed by the same continuation at each of those positions. Therefore their multisets of futures are identical. The suffix automaton groups precisely those substrings into one state. This is a concrete way to turn a note sequence into a finite graph of shared future possibilities.

The predictive rate-distortion step then does what the exact suffix automaton does not: it can merge different end-position classes when their future distributions are close enough, under a stated state budget. The result is a note-derived predictive graph rather than a hand-selected archive of motifs.

**No new musical constant.** n is the tune length; H is the explicit future horizon; K is the state cap; END is a formal padding symbol. The uniform occurrence prior is an explicit convention, not a discovered law.

## Sources

- cp-algorithms, “Suffix Automaton,” sections on end-position equivalence, suffix links and linear-time construction.
- Tikhomirov, M. (2018), “Suffix Automaton” lecture notes, Brazilian ICPC Summer School.
- Still, S., Crutchfield, J. P., and Ellison, C. J. (2007/2010), “Optimal Causal Inference: Estimating Stored Information and Approximating Causal Architecture.”
