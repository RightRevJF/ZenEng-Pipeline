# IDEA_the_one_state_as_predictive_compression

## 1. Source and how much was read

I read the current `reports/formulas/THE_ONE_STATE.md` on `main`, especially sections 0–7 and the later statement that the present bound applies to the dearest Open while Pending is excluded and Kept grows at rate (c). I did not change `main`.

I also read Sarah E. Marzen and James P. Crutchfield, “Predictive Rate-Distortion for Infinite-Order Markov Processes,” *Journal of Statistical Physics* 163 (2016), especially its definition of predictive KL distortion, Lemma 1, Theorem 1 and Corollary 1. Source: https://redwood.berkeley.edu/wp-content/uploads/2018/01/marzen2016predictive.pdf

And I read Pengbin Feng and Chunlei Meng, “Recursive Memory for Prediction and Generation,” arXiv:2611.13760 (2026 preprint), especially Proposition 2.1, Theorem 4.2 and the discussion of persistent state. Source: https://arxiv.org/abs/2611.13760

## 2. The idea in three plain sentences

The One State should not have to preserve every unsettled cut or every reading if those distinctions do not change what it predicts next. The right test for whether a piece of Pending or Kept matters is how much predictive information about future notes would be lost if that distinction were erased. This turns the 17-bit problem into predictive compression, but the compressed state must still be updated recursively and every persistent component that affects prediction must be charged to memory.

## 3. One formula

Let \(\mathcal F_t\) be the full note history, \(Z_t\) the bounded state retained by the listener, \(\Pi_t=P(N_{t+1}\mid\mathcal F_t)\) the ideal next-note distribution, and \(\bar\Pi_t=P(N_{t+1}\mid Z_t)\) the best next-note distribution available from the retained state. For any state-based decoder \(q(\cdot\mid Z_t)\), Feng and Meng's conditional-risk identity gives

\[
\boxed{
\mathbb E D_{KL}(\Pi_t\Vert q(\cdot\mid Z_t))
=
I(N_{t+1};\mathcal F_t\mid Z_t)
+
\mathbb E D_{KL}(\bar\Pi_t\Vert q(\cdot\mid Z_t))
}.
\]

The first term is information about the next note that the full past contains but the bounded state has discarded. The second is avoidable prediction error: even with the best state-conditioned forecast available, the decoder may use the wrong distribution. The identity separates memory failure from model/decoder failure.

Marzen and Crutchfield's predictive rate-distortion function then asks for the minimum average memory rate needed to keep the expected KL loss below a chosen distortion. Feng and Meng add the recursive constraint: if the state is updated from each visible output, per-note losses can accumulate over a generated continuation.

## 4. A made-up example, worked by hand

Suppose two readings remain equally likely after a short passage. Reading A predicts the next note as \((C,G)=(0.9,0.1)\); reading B predicts \((0.1,0.9)\). If the listener merges them into one state, its best mixture prediction is \((0.5,0.5)\). The KL loss under either reading is

\[
D_{KL}((0.9,0.1)\Vert(0.5,0.5))
\approx0.531\text{ bits}.
\]

This is a predictive distinction worth preserving.

Now suppose the two readings instead predict \((0.8,0.2)\) and \((0.7,0.3)\). Their mixture is \((0.75,0.25)\), and the expected KL loss from merging is only about 0.0077 bits if each reading has probability 0.4. In that case, preserving the distinction may be a poor use of a scarce state.

The lesson is not “keep the most probable reading.” It is “keep distinctions that make different predictions.” A reading with low posterior probability may be worth keeping if its future predictions are very different; two likely readings may be safely merged if their predictive distributions are nearly identical.

## 5. What this says the listener cannot do

It cannot call Pending “outside memory” merely because it is doubt between readings. If Pending changes future-note predictions, the information it carries appears in \(I(N_{t+1};\mathcal F_t\mid Z_t)\) and must either be represented or paid for as predictive distortion. If Pending does not change future predictions, it can be discarded without predictive cost. This gives a principled criterion for deciding which doubt is useful.

It cannot call the whole listener a finite 17-bit system while Kept grows indefinitely at (c) and the cut-posterior state is excluded from the bound. It may instead define a two-tier architecture—17-bit working state plus an external store whose growth is rate-limited—but then the total memory is not finite unless the store has its own capacity or eviction rule.

Nor does the 2016 static rate-distortion curve prove that its compressed state can be maintained after every new note. The 2026 recursive-memory paper shows that this extra requirement can change the memory law, especially for generation. A finite-state implementation needs an update map and a bound on the predictive loss it accumulates.

## 6. Why it must be so

Two histories that induce the same distribution over every future continuation are indistinguishable to every prediction task. Preserving their differences cannot improve prediction. Conversely, if two histories imply different future distributions, merging them incurs a measurable loss. Predictive rate-distortion chooses the mergers that do the least damage per bit of memory.

This gives a direct route for repairing the One State without inventing a time constant: define its ideal future-note distribution; compress its readings and cut hypotheses by predictive similarity under a 17-bit state budget; then prove that the compressed state can be updated after each note with a bounded loss. If the generator must write a whole song, use a private latent generative state or specify a per-note loss budget, rather than assuming that the listener's query state automatically suffices to generate.

**Strongest doubt:** the current One State defines probabilities over readings, but it has not yet shown that these induce a calibrated conditional distribution over future notes with the stationarity, finite-alphabet, or contraction properties needed by the cited theorems. This is a precise repair criterion, not a completed proof that the proposed listener or its music works.
