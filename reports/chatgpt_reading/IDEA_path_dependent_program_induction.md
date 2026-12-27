# IDEA: path-dependent program induction couples memory cost to bounded search

## 1. Source and how much I read

- **Hanqi Zhou, David G. Nagy and Charley M. Wu, “Harmonizing Program Induction with Rate-Distortion Theory” (Proceedings of the 46th Annual Meeting of the Cognitive Science Society, 2024).** I read the complete eight-page paper, including the program grammar, description-length objective, search budget, adaptor-grammar library, curriculum effects, partial-information-decomposition method and limitations. This is a peer-reviewed conference paper.
  - https://charleywu.github.io/downloads/zhou2024harmonizing.pdf
  - Proceedings: https://escholarship.org/uc/item/86f0j2sp
- **Hanqi Zhou, David G. Nagy, Peter Dayan and Charley M. Wu, “Path-dependent program induction under resource constraints explains human sequence learning” (2026 preprint).** I read the complete main paper and selected supplementary sections on the inference algorithm, program primitives, data preprocessing, participant protocol, model fitting, model recovery and supplemental analyses. I did not reproduce every supplementary simulation. The manuscript says it was compiled 14 December 2026; it is an arXiv preprint, not a peer-reviewed journal article.
  - https://charleywu.github.io/downloads/zhou2026pathdependent.pdf
  - https://arxiv.org/abs/2606.20623
  - Code and data: https://github.com/zhouhq10/program-induction-rdt

## 2. The idea in three plain sentences

A learner can encode a sequence as a short generative program rather than store every observed item verbatim. It chooses among candidate programs by trading reconstruction error against description length, but its ability to find a good program is separately limited by search and revision budgets. As the learner accumulates reusable programs in local and global libraries, earlier experience changes what becomes cheap to remember and easy to discover later.

## 3. One formula

\[
\mathbb E_{\pi\sim q_{\lambda_s,\lambda_b}}
\left[d(X,\widehat X_\pi)+\beta\,\ell(\pi\mid L_{\rm glob},L_{\rm loc})\right]
\quad\text{subject to}\quad
R_{\rm comp}(\pi;\lambda_s,\lambda_b)\le C_{\rm limit}.
\]

Here (d) is reconstruction distortion, (ell) is the program's description length given the current global and local libraries, (eta) sets the memory-cost weight, and (q_{\lambda_s,\lambda_b}) is the distribution of programs that bounded search actually finds. The search budget (\lambda_s) limits how many candidate programs are considered; the backtracking budget (\lambda_b) limits how many recent commitments can be revised. The 2026 model therefore has a soft memory-rate penalty and two computational limits; it does not specify a sensory information rate in bits per second.

## 4. One made-up example worked by hand

Suppose a seven-note sequence is C D E G G G G. Two candidate programs are available:

- Program A: “ascend from C by three steps,” which reconstructs C D E F. It has one wrong note out of four, so its normalized Hamming distortion is (1/4). Suppose its description length is 2 arbitrary code units.
- Program B: “ascend from C by two steps, then repeat G four times,” which reconstructs the sequence exactly. Its distortion is 0, but suppose its description length is 5 code units.

For this made-up code, the objective is distortion plus (\beta\) times description length. At (\beta=0.05), A costs (0.25+0.05(2)=0.35), while B costs (0+0.05(5)=0.25), so the longer exact program wins. At (\beta=0.2), A costs (0.25+0.2(2)=0.65), while B costs (0+0.2(5)=1.0), so the shorter imperfect program wins.

But the memory trade-off is not enough. If the search process never proposes B, it cannot choose it even when B has the better score. A larger search budget makes B more likely to be considered; a larger backtracking budget lets the learner revise an earlier “ascending run” commitment when the later repeated Gs arrive. The example shows why memory cost and computational search are distinct constraints.

## 5. What it says that the listener cannot

This is the closest current literature I have found to the project's broader goal of a system that learns compact, reusable structure from musical notes. The 2024 paper shows in simulation that an adaptor-grammar library can improve both description length and search efficiency, while making the learner sensitive to the order in which melodies are encountered. It uses partial information decomposition to construct “synergistic” training curricula that improve generalization in the model.

The 2026 paper adds a human experiment. One hundred adults were recruited and 96 were analysed. They learned, recalled and continued sequences drawn from real MIDI melodies. The model's local and global program libraries, memory-cost parameter and bounded search/backtracking helped predict recall choices, systematic simplifications, reuse of earlier material, slower reaction times at inferred program boundaries, and free continuations of unseen sequence segments. HAG outperformed the compared alternatives in the reported model comparisons. The authors also report that fitted memory and computational resources predicted individual differences in error rates and chunk size.

The experiment is much narrower than “people listening to music.” The melodies were shown visually on six keyboard keys, without sound, rhythm or note durations. Pitch was normalized to a single octave and reduced to six pitch classes; the task was sequence learning and memory, with an incentivized note-accuracy objective. The authors explicitly say that a fuller musical account needs meter, rhythm, expressive timing, and long-range melodic and harmonic dependencies. The Hamming distortion also treats every wrong note equally, and the program grammar has a fixed set of primitives such as repetition, reversal, ascending/descending runs and concatenation.

There are two further limitations relevant to our work. First, HAG's stored subprograms have independently filled arguments: it cannot yet learn arbitrary relations between slots inside a reusable subprogram, such as “the second note is always two steps above the first,” unless that relation is already expressible by its fixed primitives. It also does not refactor old programs to discover more abstract reusable components. Second, the experiment does not test musical preference, aesthetic quality or whether the generated continuations are good music. It tests recall and structural continuation.

For the bounded-listener project, this is a serious competing architecture, but its resources must not be confused with the tank-and-pipe proposal. The (eta) term prices program description length; (lambda_s) and (lambda_b) limit search and revision. There is no independent sensory intake rate, no explicit number of simultaneously active memory states, and no physical store capacity. The model processes the sequence online, but that is not the same as deriving a 10-bit-per-second sensory channel.

## 6. Why it must be so

The library changes the code itself. A program used repeatedly can be stored once and later referred to by a shorter description; the same stored program also becomes a proposal that the search procedure can reuse instead of generating candidates from scratch. Thus the library reduces both the representational cost of a new sequence and the computational effort needed to find its representation. Since the library is updated after each sequence, the order of examples changes the prior over later programs: the learner's future search space depends on its learning history.

Memory and search cannot be collapsed into one quantity in this model. A compact program may be hard to discover, while an easy-to-discover program may be expensive to store. The memory penalty controls which candidate is preferred after it is considered; the search budget controls which candidates can be considered at all. Backtracking is a third mechanism: it controls how much earlier interpretation can be revised after later evidence arrives. The model's empirical predictions about program boundaries and learning history follow from these mechanisms.

**Strongest doubt:** this is a powerful model of structured sequence memory, but it may explain recall and compositional learning rather than the online listening process we are trying to derive. Its most valuable falsifiable prediction for us is path dependence: present the same musical structures in different orders, hold total exposure constant, and test whether later compression, continuation and boundary judgments change in the direction predicted by the learned library. The project should also test whether a note-derived predictive objective can replace Hamming reconstruction without merely teaching the model to reproduce the experiment's scoring rule.
