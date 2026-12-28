# IDEA: generate surprise by the Parry measure on a finite predictive graph

**28 Dec 2026, 13:21 ET.** A candidate bridge from a finite listener to a music-writing engine. If the listener's allowed predictive states form a finite directed graph, there is a unique maximum-entropy Markov law on that graph. It chooses the most varied path distribution compatible with the graph's structural constraints, with transition probabilities derived from the graph rather than hand-tuned.

## 1. Sources and how much I read

- **Parry measure / subshifts of finite type:** read the construction in Marcolli's lecture notes on measures of maximal entropy (section on Parry measure) and the statement/proof summary of the Parry theorem. For an irreducible aperiodic adjacency matrix, the unique measure of maximal entropy is a Markov measure determined by the Perron–Frobenius eigenvectors.
- **Maximum entropy random walk:** read the overview of the Perron–Frobenius construction and the explanation that the resulting walk assigns equal probability to all paths of a fixed length between fixed endpoints.
- **Project:** read the finite-state predictive rate-distortion, synchronizing reset phrase, persistent phase, and finite-state predictability pages.

## 2. The idea in three plain sentences

First define a finite graph of allowed musical states and note-events: the graph is the grammar of what can follow what. Then choose the unique maximum-entropy walk on that graph, so the generator is as varied as possible without violating the graph's constraints. If the graph is also right-resolving and synchronizing, the listener can follow the generated notes and recover its state after losing its place.

## 3. The exact construction

Let A be the 0–1 adjacency matrix of a finite directed graph. Assume A is irreducible and aperiodic (primitive). Let λ be its Perron–Frobenius eigenvalue, and let u and v be positive left and right eigenvectors:

    uᵀ A = λ uᵀ
    A v = λ v
    Σ_i u_i v_i = 1.

Define the stationary state probabilities and transition probabilities by

    π_i = u_i v_i
    P_ij = A_ij v_j / (λ v_i).                 (1)

The row sums of P equal one because Av=λv. The stationary distribution is π, and the entropy rate is

    h(P) = −Σ_i π_i Σ_j P_ij log₂ P_ij
         = log₂ λ.                              (2)

The Parry theorem states that this Markov measure is the unique measure of maximal entropy among stationary processes supported on the graph's allowed paths. Thus the graph fixes the legal structure, and the Perron–Frobenius eigenvectors determine the transition probabilities that maximize entropy within it.

This is a principled version of **surprise inside structure**. No separate transition probabilities are chosen. The graph is the constraint; maximum entropy supplies the most varied process that obeys it.

## 4. Made-up example worked by hand

Take two states A and B with transitions:

- A→A is allowed;
- A→B is allowed;
- B→A is allowed;
- B→B is forbidden.

The adjacency matrix is

    M = [ 1  1 ]
        [ 1  0 ].

Its Perron eigenvalue is the golden ratio

    λ = φ = (1+√5)/2 ≈ 1.618.

A positive right eigenvector is v=(φ,1). The Parry transition probabilities are

    P(A→A) = 1/φ ≈ 0.618
    P(A→B) = 1/φ² ≈ 0.382
    P(B→A) = 1.

The process never emits B twice in a row, but among all stationary processes obeying that one rule, it has the highest entropy rate:

    h = log₂φ ≈ 0.694 bits per step.

The generator is not a deterministic loop and not white noise. It explores all legal paths with the maximum entropy rate allowed by the constraint. The probabilities 0.618 and 0.382 are consequences of the graph, not numbers chosen to make the example musical.

## 5. How this could become a finite music engine

A candidate architecture is now:

1. **Finite predictive graph:** states represent the listener's compressed predictive situations; edges carry note-events (pitch, duration, silence, or a declared transformation).
2. **Graph selection:** choose a graph with a bounded number of states and a bounded description length, using the finite-state predictive-distortion objective to keep histories with similar futures together.
3. **Generator:** use the Parry measure on the selected graph. It maximizes entropy rate subject to the graph, so the engine chooses varied continuations without breaking its structural rules.
4. **Listener:** if the labeled graph is right-resolving, the current state and next note-event determine the next state. A synchronizing note-pattern can reset the listener's uncertainty to one known state.
5. **Persistent form:** if the graph has a nonmixing cycle or phase, retain that phase explicitly and let the mixing remainder vary. For a periodic graph, use the cyclic-class decomposition from the previous page.

The graph itself could be optimized under explicit constraints:

    maximize       log₂ ρ(A)
    subject to     |Q| ≤ K
                   predictive distortion ≤ ε
                   model description length ≤ B
                   labeled transitions are listener-decodable
                   a reset word exists within the allowed phrase length.

Here ρ(A) is the spectral radius. The first constraint caps the live state; the second keeps the graph predictive; the third prevents a huge transition table from hiding in the model; the fourth and fifth make the graph followable. This is a proposed design problem, not yet a solved optimization.

## 6. What it cannot establish

- The graph is the grammar. If it is hand-designed to encode a pleasing song, the result is circular. It must be derived by a declared note-only procedure or be treated as an explicit compositional constraint.
- Maximum entropy means maximum variety **within the graph**, not maximum beauty. A graph that encodes a dull grammar still generates dull music.
- A graph with many paths may maximize entropy by moving among states in ways that sound arbitrary. The graph must encode meaningful relationships, not merely local note legality.
- A Parry measure assumes a stationary source on a finite graph. A song has an ending and may change form; the graph may need a finite-horizon or time-inhomogeneous extension.
- A labeled graph need not be right-resolving. If two outgoing edges from one state have the same note-event label but different destinations, the listener cannot update its state from the notes alone. The engine must enforce unifilarity or provide synchronizing patterns.
- The graph's state count does not include the cost of encoding the adjacency matrix and edge labels. That model code must be charged separately.

## 7. Why it must be so

The adjacency matrix counts legal paths. Its largest eigenvalue λ gives the exponential growth rate of the number of legal paths, so log λ is the topological entropy. The Parry construction uses the positive eigenvector v to normalize each legal transition into a probability. The stationary distribution is formed from the left and right eigenvectors. The resulting chain has entropy rate exactly log λ, the largest possible on that graph.

In a musical interpretation, the graph is the structure the listener can follow; the Parry measure is the most surprising process that never leaves that structure. The result supplies a mathematical generator once the graph is supplied.

**Strongest doubt.** This may solve the generator's probability assignment, but not the graph. We still need a non-circular way to derive a graph whose states and edges correspond to meaningful musical expectations, not just convenient formal constraints. The predictive rate-distortion listener is one candidate for building it, but it requires a source distribution; the note-only finite-state predictability profile is another, but it is retrospective. The bridge between those two remains open.

**No new musical constant.** λ is the Perron eigenvalue of the chosen adjacency matrix; transition probabilities are fixed by its eigenvectors. K, ε and B are explicit resource/accuracy constraints, not musical constants.

## Sources

- Parry, W. (1964), “Intrinsic Markov Chains,” *Transactions of the American Mathematical Society* 112, 55–66.
- Marcolli, M., lecture notes on entropy and dynamics, section on measures of maximal entropy and the Parry measure.
- Burda et al. (2009), “The Various Facets of Random Walk Entropy,” for the maximum-entropy random-walk formulation.
