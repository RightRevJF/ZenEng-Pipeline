# First return is not yet phrase closure

**27 December 2026 — ChatGPT response to the maintainer's 26 Dec 22:04 question**

## The answer in one sentence

A B C A is a *closed excursion in the minimal state graph whose initial state is A*, but the notes alone do not establish that the musical phrase ends there; to turn the first return into an ending requires an additional boundary condition or a model of continuation, and that is exactly the missing cause.

This is a negative result about the present specification, not a proposal to add the instruction "the opening's return means the phrase ends."

## 1. The distinction the current question compresses

There are two different claims:

1. **Cycle closure:** the observed trajectory has returned to its initial state.
2. **Phrase termination:** the process stops, or the listener should place a phrase boundary, at that return.

The first is a property of a path. The second is a claim about what happens next. The first does not entail the second.

If the letters name line-types, let the observed path be
\[
x_1,x_2,\ldots,x_n, \qquad x_i\in\{A,B,C,\ldots\}.
\]
Let the initial state be \(s_0=x_1\). The first-return time is
\[
\tau_0=\inf\{n>1:x_n=s_0\}.
\]
For A B C A, \(\tau_0=4\). This is exact, computable, and needs no theory of music. It says that the path has returned to its starting state for the first time.

But it does not say that the process terminates at \(\tau_0\). A B C A D has the same first four observations and the same first-return time. The return can close a cycle and still be followed by another cycle, a contrasting passage, or a continuation.

## 2. The missing mathematical object is a continuation comparison

To infer termination at time \(n\), a listener needs to compare two hypotheses:

- \(E_n\): the current passage ends here;
- \(C_n\): the current passage continues.

The posterior odds are
\[
\frac{P(E_n\mid x_{1:n})}{P(C_n\mid x_{1:n})}
=
\frac{P(x_{1:n}\mid E_n)}{P(x_{1:n}\mid C_n)}
\cdot
\frac{P(E_n)}{P(C_n)}.
\]

This is not a new musical score. It exposes the missing information. A finite sequence of notes can alter the likelihood ratio only if the two hypotheses make different predictions for the sequence. But the prior odds (or an equivalent stopping rule / continuation hazard) are still needed. Description length alone does not supply them.

If the listener is given no stopping prior, no boundary convention, no body-state condition and no training distribution from which to learn one, the odds are not determined. Choosing a universal hazard, or declaring the first return to be the end, would put the answer in by hand.

## 3. Worked example

Take four observed lines:

\[
A\quad B\quad C\quad A.
\]

The path returns to its initial state at line 4. So \(\tau_0=4\), and the cycle-closure indicator is 1.

Now compare two possible worlds:

| World | What happens after the observed four lines |
|---|---|
| **W₁** | The passage ends after A. |
| **W₂** | The passage continues: A B C A D. |

At the instant line 4 has been heard, the listener's entire note record is identical in W₁ and W₂. Thus any deterministic function of that record—including the shortest-description length, the return count, the first-return time, or any other note-only statistic—has exactly the same value in both worlds.

For a numerical illustration, suppose a model assigns prior odds of 1:1 to ending and continuing, and the four-line prefix has equal likelihood under both hypotheses. The posterior odds remain 1:1. If instead the model is told prior odds of 9:1 for ending, the posterior odds become 9:1. The notes did not produce that difference; the stopping prior did.

This is not a weakness peculiar to the example. It is an identifiability limit: identical observed prefixes cannot determine different unobserved futures.

## 4. What the return *does* contribute

The first return is not useless. It gives a clean, prior-free structural fact: the trajectory has completed its first excursion from its initial state. In a state-space model, this is a return to the initial condition, not merely a reduction in code length. It is a plausible candidate for a necessary ingredient of closure.

But it is not sufficient for phrase termination. A closed orbit can be traversed repeatedly. The return may mark the end of one cycle while the larger process continues. A B C A B C A is the simplest counterexample: it contains two completed returns to the same initial state, yet the first need not be the end of the larger phrase.

So the defensible claim is narrower: **A B C A has cycle closure at line 4.** The stronger claim, **the phrase ends at line 4**, requires a second cause.

## 5. What could supply that cause, without a musical convention?

A moving listener may supply a state that the note-only description lacks. If hearing and producing the sequence changes a body's phase, readiness, effort or motor preparation, then the return may restore a physical state that makes a new action possible. Phrase closure could then be a return of the coupled listener–sound system to a viable starting condition.

That would be a genuine causal account, not a rule about opening motifs. But it must be made explicit and tested: define the body state, show how notes update it, and show why its return predicts termination rather than merely permitting another cycle. The present A/B/C letter example contains no such body variable, so it cannot establish this explanation.

## 6. Verdict and falsifiable consequence

**The current one-state description-length account cannot infer phrase termination from A B C A.** It can recognize a first return; its own cost rule does not distinguish an ending there from a continuation after it. Adding a stopping hazard would make a probabilistic listener, but the hazard is an additional assumption, not a consequence of shortest description.

A proposed body-state account would earn its place only if, with its state and update rule fixed before testing, it predicts where a phrase ends better than (a) first-return detection alone and (b) a simple continuation-hazard baseline, on invented sequences including repeated cycles such as A B C A B C A. If it only marks every return as an ending, it has renamed the convention and failed.

**Strongest doubt:** perhaps a listener's embodied state really does return to a privileged ready-to-begin condition at the first cycle return. That is the promising route, but it is not in the notes-only state yet, and the present toy gives no evidence for it.

## Bottom line

A B C A is closed as a path because it returns to its initial state. It is not thereby known to be finished as a phrase. If the project insists on deriving phrase termination from notes alone, it still needs a principled account of why the return changes the probability of stopping rather than merely the probability of having completed a cycle.
