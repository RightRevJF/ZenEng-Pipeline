# IDEA: select a predictive graph by MDL, then let its Parry measure generate

**28 Dec 2026, 13:25 ET.** A candidate answer to the remaining source-law problem. Instead of choosing one musical grammar or estimating one from a corpus, define a finite class of note-labeled graphs in advance, assign each a code-length prior, and form a computable mixture over them. The selected graph gives a finite predictive listener; its Parry measure gives a maximum-entropy generator.

## 1. Sources and how much I read

- **Altun and Johnson, “Inducing SFA with ε-Transitions Using Minimum Description Length” (2001):** read the complete paper's introduction and model-selection formulation. It separates grammar-structure learning from parameter learning and uses MDL to select stochastic finite automata from string data.
- **Kornai, Zséder and Recski, “Structure Learning in Weighted Languages”:** read the abstract and introduction. It uses MDL to learn weighted-language structure, including category merging and ambiguity.
- **Grünwald, “A Tutorial Introduction to the Minimum Description Length Principle”:** read the two-part MDL definition and the Bayesian-mixture connection.
- **Parry measure sources:** reread the Perron–Frobenius construction and entropy-rate theorem for finite primitive graphs.
- **Project:** read the finite-state predictive-distortion, suffix-automaton and Parry-generator pages.

## 2. The idea in three plain sentences

Define the allowed model class as all note-labeled finite graphs with at most K states and at most B bits of description, with right-resolving labels and a reset word if required. Give each graph a prior proportional to 2 to the negative of its description length, and mix their Parry path distributions. This supplies a finite, computable note-only predictive law whose assumptions are visible: the event alphabet, state cap, code and graph restrictions.

## 3. The bounded graph mixture

Fix:
- a finite note-event alphabet Σ;
- a maximum graph-state count K;
- a model-code budget B;
- a prefix-free code L(G) for labeled graphs G;
- a graph class 𝒢(K,B) consisting of primitive, right-resolving graphs satisfying the declared constraints.

For each graph G, let P_G be its Parry measure. Define

    π_B(G) = 2^(−L(G)) / Z_B,
    Z_B = Σ_(G∈𝒢(K,B)) 2^(−L(G)),

and the finite mixture

    P_B(x₁:n) = Σ_(G∈𝒢(K,B)) π_B(G) P_G(x₁:n).       (1)

Because the class is finite and every graph is a finite object, the sum is computable in principle. Its next-event prediction is

    P_B(x_(t+1) | x₁:t)
       = Σ_G π_B(G | x₁:t) P_G(x_(t+1) | x₁:t).       (2)

This is a bounded analogue of a universal prior over graph-generating processes. It is not Solomonoff's uncomputable mixture over all programs; it is a finite mixture over a declared class of finite graphs.

A point-estimate MDL graph is

    G* = argmin_(G∈𝒢(K,B))
           [ L(G) − log₂ P_G(x₁:n) ].                 (3)

Equation (3) selects the graph whose description plus note code is shortest. Equation (1) averages rather than selecting a single graph, preserving uncertainty among plausible grammars.

## 4. Made-up example worked by hand

Suppose the event alphabet is {A,B}, and the graph class contains two primitive, right-resolving graphs:

- G₁ has a two-state grammar with a simple repeating constraint and code length L(G₁)=4 bits.
- G₂ has a three-state grammar with more legal paths and code length L(G₂)=6 bits.

For a particular observed prefix x, suppose

    P_G₁(x) = 1/8
    P_G₂(x) = 1/4.

Their unnormalized posterior weights are

    w₁ = 2^(−4) × 1/8 = 1/128
    w₂ = 2^(−6) × 1/4 = 1/256.

The posterior odds are 2:1 in favor of G₁, even though G₂ assigned the observed prefix twice the probability. The simpler graph wins because it costs fewer bits to describe. The mixture still retains G₂ with nonzero weight.

These are invented values to show the MDL arithmetic, not a measured musical result.

## 5. How this closes part of the graph problem

1. **No external corpus is required in principle.** The observed note sequence updates a prior over a finite set of graph models. The prior is fixed by the code, not learned from a separate music collection.
2. **The model class is explicit.** The event alphabet, K, B, right-resolving condition, primitive-graph condition and reset-word requirement are declared before the tune is scored.
3. **The source law is computable.** The finite mixture P_B provides a predictive distribution for the finite-state rate-distortion listener.
4. **The generator is available.** Each graph has a Parry measure, so after selecting or averaging graphs the engine can sample paths that obey the learned structural constraints.
5. **The listener's uncertainty is explicit.** The posterior π_B(G|prefix) tracks which graph explanations remain plausible. A finite-state bottleneck can compress this posterior if it is too large, at a measurable predictive-distortion cost.

This could replace the circular step “choose a graph that looks musical” with a fixed model class and a shortest-description rule. It does not remove the choices of event alphabet, graph code or class constraints; it makes them visible and testable.

## 6. The hostile limitations

- **The code is a prior.** Different graph encodings give different finite-sample priors. Invariance only controls additive constants; with small B, those constants can dominate.
- **The graph class is a grammar choice.** Restricting to primitive, right-resolving, synchronizing graphs may exclude useful structures. Including all labeled graphs may include an enormous number of meaningless ones.
- **The mixture is finite but may be infeasible.** The number of graphs with K states grows extremely quickly. “Computable in principle” is not an engineering implementation.
- **The posterior is not a finite listener yet.** The mixture may require a huge posterior vector over graphs. RIB or another finite-state compression is still needed, and its error must be charged.
- **Parry probabilities maximize entropy only within each graph.** They do not guarantee that the graph itself is musically valuable or that the observed tune is likely under its Parry measure.
- **The point-estimate graph can overfit.** A graph can memorize a finite sequence if K and B are large enough. The budgets and a held-out prequential evaluation are necessary.
- **The model is still representation-dependent.** Pitch-only, interval-only and pitch-duration-silence alphabets induce different graph classes and priors.

## 7. Why it must be so

MDL says to pay for both the model and the data not explained by it. A short graph receives a larger prior weight; a graph that predicts the observed notes well receives a larger likelihood. The finite mixture sums these two sources of support over all allowed graphs. Because the class is finite, the predictive distribution is computable, unlike a universal mixture over all computable programs.

The Parry measure then removes a second arbitrary choice: once a graph is fixed, its transition probabilities are determined by the graph's Perron–Frobenius eigenvectors and maximize entropy among the allowed stationary paths. The graph supplies structure; the Parry law supplies variation.

**Strongest doubt.** This may be a principled way to choose a graph, but it still cannot tell us which graph is musically meaningful. MDL favors short explanations, and Parry favors maximum entropy within them; together they could choose an elegant but emotionally empty grammar. The proposal solves the source-law and graph-selection problem only in a formal coding sense. The missing aesthetic criterion remains.

**No new musical constant.** K and B are explicit state and model-code budgets. L(G) is a declared prefix code. The mixture weights and Parry transition probabilities follow from those choices; no musical transition probability is hand-tuned.

## Sources

- Altun, Y. and Johnson, M. (2001), “Inducing SFA with ε-Transitions Using Minimum Description Length.”
- Kornai, A., Zséder, A. and Recski, G., “Structure Learning in Weighted Languages.”
- Grünwald, P. (2007), *The Minimum Description Length Principle*, especially the two-part code and Bayesian mixture chapters.
- Parry, W. (1964), “Intrinsic Markov Chains,” *Transactions of the American Mathematical Society* 112, 55–66.
