# IDEA_causal_states_and_maxent_are_complementary_music_models

## 1. Source and how much was read

- Sean Whalen and James P. Crutchfield, “This is the Remix: Structural Improvisation using Automated Pattern Discovery” (2011 short paper). I read the complete three-page paper, including the Auto-Remix algorithm and its stated limitations. Source: https://node99.org/papers/remix.pdf
- Jason Sakellariou, Francesca Tria, Vittorio Loreto and François Pachet, “Maximum Entropy Models Capture Melodic Styles,” *Scientific Reports* 7 (2017), 9172. I read the complete article: model, pairwise constraints, results at multiple lags, higher-order pattern results, borrowing/innovation analysis, discussion and methods. Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC5569059/
- I compared both with Ellison, Mahoney and Crutchfield (2009) on predictive causal states.

## 2. The idea in three plain sentences

An epsilon-machine and a maximum-entropy model solve different problems: the first is the minimal causal state needed to predict a sequence, while the second is a global probability distribution that satisfies chosen statistical constraints. A 2017 melody study found that long-range melodic patterns can emerge from many pairwise interactions at different time lags, without storing every long phrase as a high-order Markov rule. A plausible music engine can therefore use a global constraint model to generate candidate notes and a causal-state observer to evaluate their predictive structure, while keeping form and motor constraints explicit.

## 3. One formula

For a monophonic pitch sequence (s_1,\ldots,s_N), the maximum-entropy model has the Gibbs form

\[
\boxed{
P(s_1,\ldots,s_N)
=
\frac{1}{Z}
\exp\!\left[
\sum_i h(s_i)
+
\sum_{k=1}^{K_{\max}}
\sum_i J_k(s_i,s_{i+k})
\right].
}
\]

The local fields (h) control single-note frequencies; the pairwise potentials (J_k) control note-pair relations at distance (k). The model maximizes entropy subject to those constraints. It does not explicitly store every longer phrase, yet compatible pairwise constraints can make longer patterns more probable.

## 4. A made-up example, worked by hand

Suppose a generator wants a four-note motif A–C–G–E to recur without storing an explicit four-note template. It can assign pairwise preferences so that:

- adjacent notes favor A→C, C→G and G→E;
- notes two positions apart favor A–G and C–E;
- notes three positions apart favor A–E.

A global maximum-entropy distribution that satisfies these pairwise preferences makes A–C–G–E more probable than arbitrary four-note combinations, even though no single four-note rule was stored. A first-order Markov model cannot express the lag-two and lag-three preferences; a high-order Markov model can memorize long substrings and overfit. The pairwise model trades explicit high-order memory for a compact set of interactions.

This is an illustration of the mechanism, not a numerical reconstruction of the published experiment.

## 5. What this says the generator cannot do

It cannot assume pairwise constraints alone are sufficient for all music. The 2017 study models monophonic pitch sequences and explicitly ignores duration, onset, velocity, harmony and form. Its model is translation-invariant, so it does not know whether a note occurs in a verse, chorus, transition or cadence. The authors propose adding rhythm and polyphony as further variables, but do not demonstrate that extension.

It cannot claim that the 2017 results prove aesthetic quality. The study evaluates statistical similarity and borrowing/innovation against training corpora, not whether listeners judge the generated sequences beautiful or emotionally effective. Its parameter estimates are corpus-derived; no corpus or data from the paper were used here.

It cannot treat the 2011 Auto-Remix paper as a validated composer. It clusters fragments from an existing song, infers an epsilon-machine over those fragment identities, and generates a new walk through the learned state graph. The authors explicitly describe the proposed link to psychophysical metrics as a conjecture for future work. It is a useful proof of concept for causal-state music models, not evidence that the method writes great original songs.

## 6. Why it must be so

The two mathematical representations can be complementary.

- **Global generator:** a maximum-entropy distribution describes which complete note sequences are compatible with a set of local and long-range constraints. Pairwise interactions at multiple lags can create higher-order patterns without a separate stored template for every phrase.
- **Predictive observer:** an epsilon-machine groups histories that induce the same future distribution. It gives the minimal causal state and the source's statistical complexity and entropy rate.
- **Memory controller:** a bounded predictive observer can compress its causal state with predictive rate-distortion; a generator can keep a private section/motif state if long-range coherence cannot be recovered from visible notes alone.
- **Musical control:** note durations, phrase boundaries, motor feasibility and the local/global uncertainty-surprise trajectory must be represented as additional variables or constraints. The monophonic pitch model does not provide them automatically.

This offers a more promising division of labor than forcing one finite-state machine to do everything. A global energy model can propose structurally compatible sequences; a predictive observer can score the futures those sequences imply; a separate form plan can manage sections and returns. The system can be evaluated from notes and durations, but its aesthetic objective still needs listener- and style-specific calibration.

**Strongest doubt:** the maximum-entropy model's pairwise constraints are learned from a corpus and its successful long-range patterns are statistical, not necessarily hierarchical or expressive. A song may need a deliberate form plan, not just a stationary energy function. The epsilon-machine is also a statistical predictor, not a theory of beauty. The combined architecture is plausible, but the missing step is a principled way to derive the constraints and the form plan from musical requirements rather than copying a corpus.
