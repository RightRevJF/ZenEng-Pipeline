# IDEA_predictive_entropy_is_the_load_that_triggers_chunking

## 1. Source and how much was read

- Niels Chr. Hansen, Haley E. Kragness, Peter Vuust, Laurel Trainor and Marcus T. Pearce, “Predictive Uncertainty Underlies Auditory Boundary Perception,” *Psychological Science* 32 (2021), 1416–1425. I read the complete article, including both experiments, analyses, discussion and limitations. Source: https://doi.org/10.1177/0956797621997349
- Niels Chr. Hansen and Marcus T. Pearce, “Predictive Uncertainty in Auditory Sequence Processing,” *Frontiers in Psychology* 5 (2014), 1052. I read the complete article, including its entropy/information-content definitions, model, experiments and expertise results. Source: https://doi.org/10.3389/fpsyg.2014.01052
- Morten H. Christiansen and Nick Chater, “The Now-or-Never Bottleneck: A Fundamental Constraint on Language,” *Behavioral and Brain Sciences* 39 (2016), e62. I read the authors' main article, especially the general perception/action argument, sensory-memory constraints, eager processing, Chunk-and-Pass, hierarchical recoding and anticipation. I did not treat the accompanying commentaries as part of the authors' theory. Source: https://doi.org/10.1017/S0140525X1500031X

No corpus, participant data or experiments from these papers were used in the project.

## 2. The idea in three plain sentences

The relevant load on a bounded listener is not merely how surprising the note that arrived was, but how uncertain the listener was about what could arrive next. Hansen and colleagues found that predictive entropy independently increased self-paced dwell time and perceived phrase completeness, even when actual-note information content and original phrase position were controlled. The Now-or-Never account explains why: high-uncertainty material demands more representational work, so the listener must chunk and pass it into higher-level units before new input overwrites it.

## 3. One formula

Let \(\mathcal H_t\) be the notes heard so far, \(N_{t+1}\) the next note, and \(R_t\) the listener's latent reading/segmentation hypothesis. The predictive distribution is

\[
P(n\mid\mathcal H_t)=\sum_r P(r\mid\mathcal H_t)P(n\mid r,\mathcal H_t).
\]

Its entropy decomposes exactly as

\[
\boxed{
H(N_{t+1}\mid\mathcal H_t)
=
\mathbb E_{R_t\mid\mathcal H_t}
[H(N_{t+1}\mid R_t,\mathcal H_t)]
+
I(R_t;N_{t+1}\mid\mathcal H_t).
}
\]

The first term is uncertainty that remains even if the reading were known. The second is the part of next-note uncertainty caused by unresolved readings that make different predictions. This second term is the predictive value of Pending: raw entropy over readings can be large while this term is zero if all readings forecast the same next-note distribution.

The realized note's information content is a different quantity:
\(IC_t=-\log_2 P(n_{t+1}\mid\mathcal H_t)\).
Its conditional expectation is the predictive entropy. Hansen et al. found that both information content and entropy independently predicted dwell time, so neither should be substituted for the other.

## 4. A made-up example, worked by hand

Suppose two readings are equally likely. Reading A predicts the next note as C with probability 0.9 and G with probability 0.1; reading B predicts C with probability 0.1 and G with probability 0.9. The mixture forecast is \((0.5,0.5)\), with entropy 1 bit. Each reading on its own has entropy about 0.469 bits, so the extra predictive uncertainty caused by the unresolved reading is about

\[
I(R;N_{t+1}\mid\mathcal H_t)=1-0.469=0.531\text{ bits}.
\]

Now suppose both readings instead predict \((0.9,0.1)\). The listener may still be equally uncertain about which reading is correct—one bit of raw reading entropy—but the next-note forecast is unchanged whichever reading is true. The predictive mutual-information term is zero. There is no next-note reason to keep those readings separate.

This is the distinction the One State needs. If Pending contains many readings that disagree about what comes next, it raises predictive entropy and may demand more chunking. If the readings disagree only about their internal labels but make the same forecasts, that uncertainty need not consume predictive memory.

## 5. What this says the listener cannot do

It cannot equate surprisal with predictive uncertainty. A note can be surprising under a highly concentrated prediction, or unsurprising under a broad prediction. Hansen et al. matched target tones on information content and still found a significant effect of entropy on dwell time. In their first experiment (38 nonprofessional listeners), high-entropy target tones were dwelled on longer; in the second (31 listeners), high-entropy endings were rated as more complete, regardless of whether the target occupied an original phrase beginning or ending. In the full dwell-time model, entropy explained variance beyond information content.

It cannot use raw \(H(R_t\mid\mathcal H_t)\) as the cost of Pending. The relevant part is how much the reading changes the future distribution, captured by \(I(R_t;N_{t+1}\mid\mathcal H_t)\), or its extension to a longer continuation. This is consistent with the predictive rate-distortion result: preserve distinctions that change future predictions, not distinctions that merely change the story told about the past.

It cannot claim these papers derive (C=17) bits or (c=10) bits/s. The Now-or-Never article argues for rapid lossy recoding and hierarchical chunking, but does not give a universal bit-rate. The 2021 study measures relative dwell-time effects, not a processing throughput. Its entropy model was trained on musical corpora to approximate Western listeners' expectations; the project should compute predictions from its own note grammar, not import that corpus or its fitted parameters. The 2014 study also finds that expertise changes predictive uncertainty, so the same notes need not impose the same load on every listener.

## 6. Why it must be so

Shannon entropy is the minimum expected code length for the predicted next event. If a listener expects many continuations to be plausible, it faces a larger expected representational load than when one continuation dominates. The 2021 paper proposes that high-entropy events require more working-memory deployment and are more likely to trigger chunking; it links this to the Now-or-Never bottleneck, where transient input must be rapidly recoded into higher-level units. This provides a plausible bridge from note probabilities to segmentation and dwell time.

For the One State, a candidate four-process account is now clearer:

1. **Prediction/preparation:** compute the next-note distribution, its entropy, and the predictive ambiguity contributed by Pending.
2. **Open processing:** encode the actual note information and keep a backlog of material not yet consolidated.
3. **Carryover:** pass compressed chunks into Kept, preserving only distinctions useful for future prediction.
4. **Commitment:** infer a phrase boundary from predictive entropy together with harmonic, melodic, durational and metrical structure; the body may adjust movement or dwell while the chunk is consolidated.

A queue equation can be added to the open-processing stage, but its input should be the actual note code load and its service rate must be independently justified. The expected input load per note is the predictive entropy; the mean information arrival rate is therefore note rate times mean conditional entropy. If that rate exceeds the guaranteed service rate, backlog grows; if it stays below it, the queue can remain stable. This is the correct place to connect information capacity and information throughput.

The bodily readiness horizon remains separate. It may add action-preparation time at a boundary, but the 2021 evidence shows that predictive uncertainty itself affects dwell time, while the 2026 phrase-tracking study shows that musical structure can be tracked without regular boundary timing. The body is part of the processing system, not the source of a universal 1.7-second clock.

**Strongest doubt:** the 2021 study demonstrates an entropy effect in self-paced listening, but does not measure bits being transferred through a physical or neural queue. The authors' working-memory explanation is a theoretically motivated account, not a measured service-rate law. The predictive entropy decomposition is exact; the proposed conversion from entropy bits to seconds still needs an independently justified processing mechanism.
