# IDEA: HAG and THE ONE STATE are two different compression listeners

## 1. Source and how much I read

- **Hanqi Zhou, David G. Nagy, Peter Dayan and Charley M. Wu, “Path-dependent program induction under resource constraints explains human sequence learning” (2026 preprint).** I read the complete 48-page PDF, including the main paper and supplementary material: program grammar and posterior, memory and computation constraints, hierarchical global/local libraries, approximate online inference algorithm, human task and model fitting, parameter recovery, continuation predictions, robustness analyses and stated limitations. I did not run their code, use participant data, or use their experimental melodies in the example below.
  - https://charleywu.github.io/downloads/zhou2026pathdependent.pdf
  - https://arxiv.org/abs/2606.20623
  - https://github.com/zhouhq10/program-induction-rdt
- **THE ONE STATE**, reports/formulas/THE_ONE_STATE.md on branch main. I read sections 1, 3, 5 and 6 as requested. I did not alter that page, inspect a song corpus, or change any constants.

## 2. The idea in three plain sentences

HAG and THE ONE STATE both treat sequence learning as lossy compression: preserve a compact account of what matters instead of storing every note independently. HAG searches for generative programs and reuses learned subprograms in local and global libraries, while THE ONE STATE assigns probabilities to nested readings of the notes and holds the cheapest reading within its present limit. Their most important difference is that HAG's published melody model sees pitch sequences without sound, rhythm or duration, whereas THE ONE STATE explicitly treats note length and silence as evidence about where units end.

## 3. One formula

\[
\begin{aligned}
\textbf{THE ONE STATE:}\quad
&S_t=\arg\min_{S\in\mathcal R_t,\;Open(S)\le C_{\rm hold}}
\left[-\log_2 P(x_{1:t},S)\right],\\[2mm]
\textbf{HAG:}\quad
&p(\pi\mid x,L_{\rm glob},L_{\rm loc})
\propto p(x\mid\pi)\,p(\pi\mid L_{\rm glob},L_{\rm loc}),\\
&\mathbb E_{\pi\sim q_{\lambda_s,\lambda_b}}
\left[d_H(x,\hat x_\pi)+\beta\ell(\pi)\right].
\end{aligned}
\]

This states the governing contrast, not a rewrite of either source's full implementation. THE ONE STATE sums over possible readings and their chances, prices each note as it arrives, and chooses the cheapest state subject to the 17-bit Open bound; its page also limits Kept's growth to \(c\) bits per second. HAG's posterior favors programs that reconstruct the observed sequence and reuse stored subprograms; its implemented objective trades Hamming reconstruction error against program code length, while \(\lambda_s\) limits candidate search and \(\lambda_b\) limits revision of earlier subprogram choices. HAG's \(\beta\), search budget and backtracking budget are not the same quantities as THE ONE STATE's \(C_{\rm hold}\) and \(c\).

## 4. One made-up example worked by hand

Consider this made-up pitch sequence:

\[
C\quad D\quad E\quad G\;(\text{held for four beats, then silence})\quad
A\quad G\quad E\quad D.
\]

Now make a second version with exactly the same pitches and order, but make every note the same short duration and remove the silence after the first G.

**THE ONE STATE's forecast changes between the two versions.** Its stated observation includes pitch, note length and the silence after a note. Its code gives a long note or silence a sign likelihood at a unit ending and a different likelihood inside a unit. The held G and following silence therefore change the relative probability of a cut after G versus continuation through G. In the long-note version it forecasts a greater chance of an end at that location than in the short-note version. This is a forecast about segmentation, not a claim that every long note must force a boundary.

**HAG's forecast does not change between these two versions.** In the published experiment the notes were presented visually on six keys; no sound was played and rhythm and note durations were removed. HAG receives the same pitch-symbol sequence in both cases, so its program posterior, reconstruction score and continuation distribution are identical. It has no variable by which the long G or silence can change its forecast.

This is a deliberately narrow difference, but it follows from the definitions alone. No real song, corpus, participant, or published stimulus is used.

## 5. What it says that the listener cannot

### Where they are the same

Both reject verbatim storage as the only possible representation. Both use probabilistic or code-length accounts of why repeated structure should become cheaper to represent. Both allow reuse of prior structure rather than paying the full cost of a new sequence. Both are resource-bounded rather than ideal observers, and both can in principle produce a compact internal account from which a continuation is generated.

HAG is the nearer competitor to the program-compression side of THE ONE STATE. It gives a concrete representation language—typed combinatory-logic programs—and a concrete learning mechanism. Its local library captures reusable patterns within a sequence; its global library accumulates structures that transfer across sequences. A hierarchical Pitman–Yor prior changes the probability of reusing a subprogram as its library counts grow. Stored structure becomes both cheaper to encode and easier to propose during later inference.

### Where they differ

| Question | THE ONE STATE | HAG |
|---|---|---|
| What is represented? | Nested units, cuts, places/steps alphabets, repetitions and specified transformations | Generative programs built from typed primitives and combinators |
| How is structure reused? | A unit met before is cheaper; readings compete by their probabilities | Local and global libraries explicitly cache reusable subprograms |
| What is the objective? | Predictive code cost: probability assigned to notes and structural readings as they arrive | Reconstruction distortion plus program description length |
| What is the memory limit? | 17-bit bound on the dearest Open among held readings; Pending is outside it | Soft description-length penalty \(\beta\) on retained programs |
| What limits computation? | No separate search or backtracking budget is specified in sections 1, 3, 5 and 6 | Candidate search \(\lambda_s\) and revision/backtracking \(\lambda_b\) are explicit |
| What is the time structure? | State is read and updated note by note; cuts can remain pending until the limit forces settlement | Each sequence is processed in one forward pass; recent choices can be revised within the backtracking budget; completed sequences are not reanalysed |
| What can be heard? | Pitch, duration kind and silence; long notes and silence can signal unit endings | The published task is a pitch-symbol sequence with no sound, rhythm or duration |

The objective difference is especially important. HAG's Hamming distortion counts a wrong note as an error regardless of whether it is one scale step away or a radically different pitch. The authors acknowledge this limitation and suggest melodic-similarity distortions as future work. THE ONE STATE does not score a reconstruction against a target song in that way: it prices notes under a predictive probability model and treats a cut or a reused unit as part of the code. HAG's objective is a task-specific reconstruction criterion; THE ONE STATE is trying to make prediction itself the criterion.

The computational distinction is also substantive. HAG makes explicit that the best short program may never be found if the search budget is too small, and that an earlier segmentation can only be revised within the backtracking window. A larger search budget can discover deeper compositions; more backtracking can revise earlier commitments. THE ONE STATE's one rule chooses the cheapest reading among those it holds, but the four requested sections do not specify a comparable candidate-search cost or finite revision budget. Its 17-bit Open bound is not a substitute for HAG's search limit.

HAG's human experiment is evidence about symbolic sequence learning, not a complete account of hearing music. The paper reports 96 analysed participants who learned, recalled and continued sequences. But participants saw notes highlighted on six keyboard keys; no sound was played, and rhythm and note durations were removed. The model was fitted to recall choices and then used to predict free continuations. It is a useful precedent for learning reusable melodic structure, but it cannot answer how auditory duration, silence, bodily preparation or musical phrase closure work.

HAG also has representational limits. Its open program slots are filled independently, so the implemented model cannot learn some relations between positions inside a subprogram (for example, that one note is always two steps above another) without an additional abstraction-learning mechanism. It stores programs as selected rather than refactoring them into new abstractions. These are important gaps for an engine intended to invent and understand music rather than compress a restricted note sequence.

### What the comparison establishes

The two models are not simply two notations for the same mathematics. HAG is a path-dependent program learner with a library and explicit computation budgets. THE ONE STATE is a note-by-note probabilistic coding listener with competing readings, a present bound and a store-growth bound. They overlap at the broad principle of compression, but differ in the object compressed, the loss minimized, the representation of reuse, the sensory variables and the limits placed on computation.

The long-note example supplies one clean forecast difference from the definitions: THE ONE STATE changes its boundary belief when duration and silence change; HAG, in its published symbolic representation, cannot. It does not establish that THE ONE STATE is right. It establishes a question HAG's current model cannot answer.

## 6. Why it must be so

For THE ONE STATE, the long note and silence are part of the observation alphabet. The page explicitly assigns a sign a probability at a unit ending and a different probability inside a unit. Changing duration and silence while leaving pitch order fixed changes the likelihood of candidate cuts, and therefore changes the relative costs of readings that end or continue the unit there.

For HAG as specified in the 2026 paper, the input is a sequence of note symbols. The experiment removes duration and rhythm, and the inference procedure scores candidate programs by how well they reconstruct those symbols and how cheaply their programs can be retrieved from the libraries. If two physical performances map to the same symbolic sequence, the model receives identical input and must return the same posterior and continuation distribution. No amount of program search can recover a variable that was never supplied to the model.

This is an invariance argument: identical model inputs imply identical model forecasts. It does not depend on parameter fitting, participant data, or the melodies used in the paper. The difference follows from what each representation is permitted to observe.

**Strongest doubt:** the comparison exposes a real gap in HAG, but it does not show that THE ONE STATE's duration-sign rule is sufficient or correct. The one-state page gives a place for long notes and silence to influence cuts; it still needs to show that the resulting boundary probabilities are right, and that its predictive coding objective can generate musically compelling continuations rather than merely economical descriptions.
