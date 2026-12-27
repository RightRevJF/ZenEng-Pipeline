# IDEA: the past-future information bottleneck

## 1. Source and how much I read

- **Felix Creutzig, Amir Globerson and Naftali Tishby, “Past-future information bottleneck in dynamical systems” (Physical Review E, 2009).** I read the complete five-page paper: its introduction, information-bottleneck derivation, past/future formulation, Gaussian solution, Hankel-operator analysis, spring-mass example and discussion.
  - Open PDF: https://mcc-berlin.net/~creutzig/Creutzig_PhysRevE.pdf
  - DOI: https://doi.org/10.1103/PhysRevE.79.041925
- **Tishby, Pereira and Bialek, “The Information Bottleneck Method” (1999/2000).** I checked the original paper's abstract and formulation as background, not a full reading.
  - https://arxiv.org/abs/physics/0004057

## 2. The idea in three plain sentences

A listener should not preserve the whole past equally: it should compress the past while retaining the information in it that predicts the future. The past-future information bottleneck makes this a mathematical optimisation, trading the amount remembered against how much predictive information survives in the compressed state. In the linear-Gaussian dynamical systems studied by the authors, the number of useful state dimensions increases in structural steps as more predictive information is demanded.

## 3. One formula

\[
\mathcal L_{\mathrm{PFIB}}
=I(P;Z)-\beta I(Z;F),
\qquad
D_{\mathrm{pred}}=I(P;F\mid Z)
=I(P;F)-I(Z;F).
\]

Here (P) is the past, (F) the future and (Z) the compressed internal state. The first term charges for how much of the past is encoded; the second rewards how much the state tells us about the future. Because (F-P-Z) is a Markov chain, the second expression is the predictive information lost by compression. This gives a distortion measure derived from the joint statistics of past and future, rather than a hand-written list of musically important features.

## 4. One made-up example worked by hand

Suppose the past contains two independent fair bits, (A) and (B), and the future is determined entirely by (A). A compressed state (Z=A) costs one bit of past information and preserves one bit about the future. A state (Z=B) also costs one bit but preserves zero bits about the future. Keeping both bits costs two bits and still preserves only the same one future bit.

With (eta=2), the objective for (Z=A) is (1-2(1)=-1); for (Z=B) it is (1-2(0)=1); for the full past (Z=(A,B)) it is (2-2(1)=0); and for an empty state it is 0. The best compressed state is therefore (A): it discards a real part of the past because that part does not help predict the future. The decision is not “remember the newest thing” or “remember the loudest thing”; it is “remember what carries predictive information.”

## 5. What it says that the listener cannot

This is the strongest candidate so far for deriving the project's distortion function from the notes themselves. Instead of telling the model that melody, rhythm, harmony or phrase boundaries matter, define the past as the notes already heard and the future as the notes that follow. The compressed state is then rewarded for retaining whichever distinctions in the past actually carry information about those future notes. A note sequence that is redundant for predicting the continuation can be discarded; a quiet or distant event that strongly predicts the continuation can be retained.

It also gives a possible mathematical explanation for a changing number of active state dimensions. Creutzig, Globerson and Tishby derive an analytic solution for linear-Gaussian dynamical systems. As the trade-off parameter increases, additional predictive modes become worth encoding; the thresholds are related to the system's Hankel singular values. Their spring-mass example demonstrates the calculation. This is a more principled route to a state representation than choosing a fixed list of musical features in advance.

There are important limits. Their analytic solution assumes a linear dynamical system with jointly Gaussian statistics and a stationary input; symbolic notes, harmony, rhythm and phrase structure are discrete, nonlinear and often nonstationary. The general information-bottleneck objective is not limited to Gaussian data, but the elegant eigenvalue solution and state-dimension thresholds are. The paper also optimises prediction, not beauty, surprise, emotional force or human preference. A model that predicts the next note well may merely learn clichés. Predictive relevance is a candidate for what a listener should remember, not a complete theory of what makes music good.

## 6. Why it must be so

If the internal state (Z) is made only from the past (P), it cannot contain more information about the future (F) than the past already contained; this is the data-processing inequality. The quantity (I(P;F\mid Z)) is exactly the predictive information lost when the past is replaced by (Z). Minimising the information stored about the past while limiting this loss is therefore a genuine rate-distortion problem whose distortion is determined by the predictive relationship between past and future.

In a linear-Gaussian dynamical system, the past-to-future relationship is represented by a Hankel operator. Its singular structure tells us which combinations of past inputs most strongly affect future outputs. The information bottleneck continuously weights these modes rather than simply keeping or deleting them; as the allowed predictive loss decreases, more modes enter the compressed state. The mathematics explains why a compact predictive state can be smaller than the history from which it is computed.

**Strongest doubt:** the method may give us a rigorous note-derived memory objective, but it could still make the listener a prediction machine rather than a musical mind. We need to test whether the state it derives from note-only past/future statistics predicts actual human attention, phrase-boundary judgments and bodily preparation better than a simpler next-note predictor.
