# IDEA: finite-listener distinguishability and the predictive-area law

**28 Dec 2026, 12:22 ET.** Field: the general mathematical theory of what any finite listener can take from a tune. This is not a new listening model. It is a proposed common theorem behind the room, order, recognition and boundary results in ledger A. Made-up examples only; no songs, corpora, builds or tests used.

## 1. Sources and how much I read

- **Shalizi, “Prediction Processes,” CMU lecture 10 (24 Sep 2026):** read the sections on predictive states, sufficiency, recursive updating, minimality and the limits of causal-state reconstruction (lines 22–100 and 135–193). It states the standard result: histories are equivalent exactly when they give the same distribution over the entire future; the equivalence class is the minimal sufficient predictive state. It also makes clear that discovering the states from finite data is a separate, harder problem.
- **Shalizi and Crutchfield, “Computational Mechanics: Pattern and Prediction, Structure and Simplicity” (1999):** abstract and search-accessible theorem summaries, not the full paper. The minimal-predictive-state result is established mathematics, not a claim of novelty here.
- **Myhill–Nerode distinguishability:** Stanford CS103's problem-set statement of the distinguishing-set lower bound, not a full textbook treatment. This is the deterministic automata counterpart: distinguishable histories cannot occupy one machine state.
- **Project sources:** read the ledger A1–A15, THE_ONE_STATE sections 1, 3, 5 and 6, and deep reading's IDEA_room_and_time, IDEA_the_price_of_a_border, IDEA_the_border_must_be_in_the_notes, IDEA_what_no_listener_can_keep and IDEA_a_loop_has_no_end.

## 2. The idea in three plain sentences

A listener can put two histories in the same state only when they require the same answer about what may come next. The number of different future answers it must preserve sets a hard lower bound on its memory; and the information it keeps alive across all the moments of a tune has a hard upper bound set by room multiplied by time. Boundaries, recognition, order and endings are not extra features to paste onto that listener: each is a different distinguishability task, and each has its own necessary condition.

## 3. The theorem and its consequences

### Theorem A: predictive distinguishability requires states

At a fixed time t, let h range over the possible note-event histories. Let F be the next H events (or the whole remaining finite tune), and let

    P_h = P(F | history h)

be the future distribution under a declared source of possible tunes. Two histories are **predictively equivalent** when P_h = P_h'. Let M_t be the number of distinct future distributions.

An exact predictive listener with at most 2^C internal states must satisfy

    M_t ≤ 2^C,          so          C ≥ log₂ M_t.

**Proof.** If two histories reach the same internal state, the listener has the same information available for every subsequent update and must therefore give the same distribution over future events. Histories with different future distributions cannot share a state. The listener needs at least one state per predictive-equivalence class. ∎

This is the finite-state form of the causal-state/minimal-sufficient-statistic result. It does not require stationarity for a finite remaining horizon; it does require a probability law over possible continuations.

**Approximate form.** Suppose the listener's forecast from state s is Q_s and, for every history, its total-variation error is at most ε:

    d_TV(P_h, Q_{state(h)}) ≤ ε.

If two histories share a state, the triangle inequality gives d_TV(P_h,P_h') ≤ 2ε. Therefore, if M_t(2ε) is the largest set of histories whose future distributions are pairwise more than 2ε apart,

    C ≥ log₂ M_t(2ε).

This is a hard lower bound on the bits required by any approximate listener at that accuracy. It says exactly which histories may be merged: only histories whose future distributions are close enough. It does not say that the listener can calculate the optimal partition cheaply.

### Theorem B: predictive information has a room–time area limit

Let X₁,…,Xₙ be the tune's note-events under the same declared source. A note-event may include pitch, duration and silence; omitting a dimension changes the task. Let S_t be the listener's state after event t, with at most 2^C possible values. Then

    Σ(t=1 to n−1) Σ(j=t+1 to n)
        I(S_t ; X_j | X_(t+1), …, X_(j−1))
        ≤ C(n−1) bits.

**Proof.** At a fixed gap t, the chain rule gives

    Σ(j=t+1 to n) I(S_t ; X_j | X_(t+1:j−1))
      = I(S_t ; X_(t+1:n))
      ≤ H(S_t)
      ≤ C.

Sum this inequality over the n−1 internal gaps. ∎

Each term is the information the listener's current state still carries about a future event, beyond what the intervening events will themselves reveal. It can measure a returning line, a motif, a rhythmic pattern, or any other future-relevant distinction. A completely new independent event contributes zero before it is heard.

If the state is held for intervals Δ_t, the time-weighted form is

    Σ_t Δ_t I(S_t ; future after t) ≤ C · Σ_t Δ_t = C T.

This is a predictive-information area law. It is **not** a rate law, not Little's law's mean waiting time, and not C/c. No service rate c is introduced.

### Corollary: the line-return theorem is a special case

If each outstanding line is an independent b-bit object, and a line must be retained from its last hearing until its next return, then the state must carry b bits for each line alive across a gap. If g_i is the number of gaps crossed by line i before its next return,

    b Σ_i g_i = b Σ_t alive(t) ≤ C(n−1).

For room m whole lines (C = mb), a section of ℓ ≥ 2m lines can carry at most

    b m(ℓ − m)

bits-times of return. Across E such sections of total length n, the bound is b m(n − E m). The maximum is reached when the live-line count at successive gaps is min(m, i, ℓ−i): fill the room, keep it full, then empty it.

For related or varied lines, “one line = b bits” is wrong. The correct quantity is the conditional mutual information in Theorem B: a likeness is a return to the extent that the current state tells us about it beyond what the intervening notes tell us. This is the general form already added to deep reading's room-and-time page after the variation objection.

### Other necessary conditions are different projections of the same finite-state problem

- **Recognize one tune among N candidates after hearing it:** at least log₂N bits of distinguishable identity must remain.
- **Distinguish every order of k known, different lines:** there are k! possible orders, so at least log₂(k!) bits are required. For four lines this is log₂24 ≈ 4.585 bits.
- **Hear an unmarked line's phase when its beginning could be any of k positions:** at least log₂k bits of note-choice freedom must be spent on making the border identifiable. This is the maker-side price in A4, not necessarily memory that must be retained. If the first note or metre already fixes the phase, that assumption has supplied the information and the extra price need not be paid.
- **Hear a border at all:** if two proposed borders leave the note-event sequence equally likely, the border is unidentifiable. More memory cannot repair absent evidence. A return, a local sign, or a learned length can break the tie.
- **Know with certainty that the tune is over before it has stopped:** impossible. The prefix heard so far is compatible with the tune ending now and with the same tune continuing. A listener can become more or less confident; certainty requires a convention or an external stopping signal.

These bounds cannot honestly be added as if they were all independent bit charges. Some describe the same distinction from different angles; the task must be specified before costs can be combined.

### Corollary: the information price of an arbitrary segmentation

Let a tune contain n audible note-events from an alphabet of size Q, and let Π be its line segmentation. If there are B possible segmentations and they are equally likely, then a listener that must recover Π without error from the note-events alone has

    H(Π | X₁:n) = 0
    I(Π ; X₁:n) = H(Π) = log₂ B.

Consequently,

    H(X₁:n | Π) = H(X₁:n) − log₂ B
                ≤ n log₂ Q − log₂ B.

**Proof.** Exact recovery makes Π a function of the observed note sequence, so its conditional entropy is zero. The mutual-information identity gives I(Π;X)=H(Π). Substituting I(Π;X)=H(X)−H(X|Π), and using H(X)≤n log₂Q, gives the bound. ∎

For m nonempty lines in n note-events, if any m−1 of the n−1 internal gaps may be boundaries, then B = binomial(n−1,m−1). The minimum boundary information is therefore log₂ binomial(n−1,m−1) bits. If line lengths and the first note are already known, B=1 and this extra price is zero. For a single fixed-length line whose phase may be any of k positions, B=k and the result reduces to the log₂k price in A4.

With a uniform set of B segmentations and error probability δ, Fano's inequality weakens the requirement to

    I(Π ; X₁:n) ≥ log₂ B − h₂(δ) − δ log₂(B−1).

Thus a maker can spend note-choice freedom to make the segmentation recoverable, or accept a calculable probability of mis-segmentation. This is a maker-side coding price, not a claim that the listener must store log₂B bits after the tune.

**Hand calculation.** Eight note-events, three nonempty lines, and no given starting point allow binomial(7,2)=21 segmentations. A perfect note-only decoder needs log₂21 = 4.392 bits of information about the cuts. With seven possible pitches per event, the raw note-choice ceiling is 8 log₂7 = 22.459 bits; after encoding the segmentation, at most 18.067 bits remain on average for choosing the pitches, under the uniform-segmentation assumption. If the first note and line lengths are supplied, the segmentation count collapses to one and the 4.392-bit price disappears.

This is the variable-length counterpart to A4. It is not a universal per-line tax: the cost is the entropy of the segmentation alternatives that the tune itself must resolve.

## 4. Made-up example worked by hand

Take six lines:

    U  V  W  U  V  W

Let U, V and W be three independent fair one-bit line contents. A listener that must reproduce the returns exactly needs room for all three bits at the central gap. With C = 3 bits, its live contents after successive lines are:

| Gap after line | Contents still owed | Predictive information carried |
|---|---|---:|
| 1 | U | 1 bit |
| 2 | U, V | 2 bits |
| 3 | U, V, W | 3 bits |
| 4 | V, W | 2 bits |
| 5 | W | 1 bit |

The total is 1 + 2 + 3 + 2 + 1 = **9 bit-gaps**. The room-and-time bound for one section, n = 6, m = 3, is 3(6−3) = **9**. The tune reaches the bound exactly. With only two bits of room, at least one of the three central returns must be lost. This is a sharp limit, not a preference for loops: the loop reaches it too, so reaching the limit cannot by itself mean greatness.

Now keep four line identities fixed but vary their order. There are 4! = 24 possible orders. A listener asked to identify which order it heard needs log₂24 = 4.585 bits. Four bits can name only 16 states; it cannot distinguish all 24 orders, even if it remembers every line's content perfectly.

## 5. What this says that our current page cannot—and what it does not say

1. It gives a **general lower bound on the number of predictive states** needed at a stated accuracy, rather than a rule for dropping the least probable reading.
2. It joins that local state-count bound to the room–time area law. The first says how many different futures must be kept apart at a moment; the second says how much future-relevant information can be carried over the whole tune.
3. It shows why the five questions in the maintainer's brief do not have one interchangeable answer. Following, segmenting, recognizing, retaining order and deciding that time has stopped are different tasks. Some are memory-limited; some are information-identifiability limits; one (certainty of the end) is impossible from a finite prefix.
4. It does **not** tell us which distinctions are musically valuable, whether a listener should care about whole lines, or what makes a tune beautiful, moving or great. It gives necessary conditions for a listener to follow and distinguish structure, not sufficient conditions for musical success.
5. It does not yet give a construction of a small online listener that attains the bound. A minimal predictive partition can be infinite; an approximate partition can be finite but its update rule may still be expensive.

## 6. Why it must be so

A machine with C bits has at most 2^C internal states. If two histories collapse to one state but demand different future predictions, the machine has no information with which to choose correctly between them. That is the pigeonhole principle applied to futures, and it is the reason causal states are minimal.

The area law is the chain rule applied repeatedly: at each gap, the state can tell us at most C bits about everything still to come; summing those bits over all gaps cannot exceed C times the number of gaps. A return consumes memory for every gap it crosses. A boundary consumes note-choice freedom when the notes would otherwise permit several phases. An ending cannot be known from a prefix because the future has not yet distinguished stopping from continuation.

**Strongest doubt.** “From the notes alone” does not supply a unique probability distribution over possible futures. The predictive-state and mutual-information versions require a declared source or family of possible tunes; different families can make the same history imply different futures. The worst-case distinguishability version avoids probabilities, but then “follow,” “same tune,” and “correct boundary” must be defined as exact tasks. This is not a technical nuisance: it is the precise point at which a universal theorem stops and a theory of music must say what it means by musical understanding.

**No new musical constant.** C is the listener's stated room; ε is an explicitly chosen error tolerance, not a musical constant; the horizon is the remaining finite tune. The results are bounds, not fitted parameters.
