# IDEA: rational inattention and a single information-rate budget

## 1. Source and how much I read

- **Christopher A. Sims, “Implications of Rational Inattention” (Journal of Monetary Economics, 2003).** I read the full 26-page paper, including its information-theory setup, static and dynamic information-flow constraints, tracking examples, permanent-income model, implications and conclusion.
  - Open PDF: https://pages.stern.nyu.edu/~dbackus/Exotic/1Robustness/Sims%20inattention%20JME%2003.pdf
  - DOI: https://doi.org/10.1016/S0304-3932(03)00029-1
- **Filip Matějka and Alisdair McKay, “Rational Inattention to Discrete Choices: A New Foundation for the Multinomial Logit Model” (American Economic Review, 2015).** I read the main paper's model, information-cost derivation, examples, results and conclusion; I did not work through every online appendix proof.
  - Open PDF: https://home.cerge-ei.cz/matejka/logit_fm_am.pdf
  - DOI: https://doi.org/10.1257/aer.20130047
- **Maćkowiak, Matějka and Wiederholt, “Rational Inattention: A Review” (Journal of Economic Literature, 2023).** I checked the abstract and bibliographic information only; the full text was not available in the open page I accessed.
  - DOI: https://doi.org/10.1257/jel.20211524

## 2. The idea in three plain sentences

A decision-maker can be modelled as receiving information through a channel with a finite Shannon capacity, measured in bits per unit time. The decision-maker chooses what to attend to and how accurately to encode it, trading the benefit of better decisions against the information required. This gives one global limit on information throughput, but it does not by itself give a finite storage buffer or a bound on the number of internal states.

## 3. One formula

\[
\max_{p(z\mid x)}\;\mathbb E[U(a(Z),X)]
\qquad\text{subject to}\qquad I(X;Z)\le C.
\]

Here (X) is the state of the world, (Z) is the information made available to the decision-maker, (a(Z)) is the resulting action, (U) is its payoff, and (I(X;Z)) is mutual information. (C) is the maximum information flow allowed per decision period (or per unit time when the model is continuous-time). Sims uses the capacity as a constraint; Matějka and McKay use an equivalent information cost, weighted by a price (lambda), in the objective.

## 4. One made-up example worked by hand

A listener must decide whether the current phrase is continuing (0) or has begun a new phrase (1). Assume both possibilities are equally likely, so the uncertainty is 1 bit. Its internal channel reports the correct answer three times out of four and flips it one time out of four.

For this binary symmetric channel, the information received per report is (1-H_2(1/4)) bits, where
\[
H_2(1/4)=-\tfrac14\log_2(\tfrac14)-\tfrac34\log_2(\tfrac34)\approx0.811.
\]
So the report carries about (1-0.811=0.189) bits. If one report arrives per second, this uses about 0.189 bits per second and fits a 0.2-bit-per-second budget. It does not fit a 0.1-bit-per-second budget; the listener must use a noisier report, report less often, or otherwise reduce the information it receives. The budget controls the rate of uncertainty reduction, not how many bits may remain stored after the report has arrived.

## 5. What it says that the listener cannot

This is the strongest candidate so far for a principled account of a single **processing-rate** limit. Sims explicitly considers one capacity constraint shared across several information-tracking problems: capacity is allocated according to the value and marginal return of attending to each stream. Matějka and McKay show how a decision-maker can choose both how much information to acquire and which features to investigate; the information structure is endogenous rather than imposed in advance. For a listener, this suggests one global rate budget allocated among pitch, rhythm, contour, harmony, voice-leading, and phrase-boundary evidence according to how much each improves the current decision.

It does not solve the tank question. A finite Shannon channel limits how much new information reaches the decision process per second; it does not specify how many bits can remain in the process's memory at once, how old material is evicted, or whether the memory behaves as a FIFO queue. The capacity (C) is therefore a pipe limit, not a tank limit. A separate storage constraint would still be needed if the listener has a finite number of simultaneously retained states.

There is also a serious limitation in Sims's formulation. He explicitly says that the model constrains real-time information processing but assumes that the agent can solve the optimal policy problem without computational limits; he acknowledges that this is unrealistic and incomplete. Rational inattention therefore cannot be imported as a complete bounded-mind theory. It supplies a precise information-flow bottleneck while leaving the cost of computing the optimal encoding largely outside the model.

The most promising project-specific move is to avoid importing economic utility. If the listener's predictive model can assign each candidate encoding a note-derived expected future loss, that loss could supply the objective for choosing which distinctions to preserve. But that must be tested: the loss cannot be defined by simply declaring the musical distinctions we already want the listener to notice.

## 6. Why it must be so

Mutual information is the expected reduction in uncertainty about (X) produced by observing (Z). A communication channel with a finite capacity cannot convey an unlimited amount of such reduction per unit time; if the decision-maker wants more accurate information, it must spend more of the available rate. Sims shows that, in dynamic tracking problems, this constraint produces endogenous smoothing, delay and noise, with the shape of the error depending on the temporal structure of the input. Matějka and McKay show that when information is costly, the optimal agent does not investigate every possible distinction: it acquires information only where the expected decision benefit justifies the cost.

But information flow and information storage are different physical quantities. A channel may transmit one bit per second into a receiver whose storage is either tiny or enormous. To infer a finite tank from a finite pipe, one must add a rule about retention, forgetting, or the time for which information remains available. The mathematics of rational inattention does not supply that rule.

**Strongest doubt:** a single global rate constraint may be enough to explain the listener's selective attention and delayed commitment, while the 17-bit “present” is merely an arbitrary modelling window. The contrary possibility is that a real listener has both a throughput bottleneck and a genuinely finite active-state capacity. The project needs an experiment that distinguishes these, rather than assuming either one.
