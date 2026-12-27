# IDEA_information_density_connects_notes_to_time

## 1. Source and how much was read

- David Temperley, “Uniform Information Density in Music,” *Music Theory Online* 25.2 (2019). I read the complete article: the information-theoretic definition, note-duration examples, three UID strategies, evidence from counterpoint and performance, motivic repetition, and the author's objections and limitations. Source: https://mtosmt.org/issues/mto.19.25.2/mto.19.25.2.temperley.html
- John M. McBride, Nahie Kim, Yuri Nishikawa, Mekhmed Saadakeev, Marcus T. Pearce and Tsvi Tlusty, “Information and motor constraints shape melodic diversity across cultures” (2024 preprint). I read the full main text, results, limitations, methods and discussion. It analyzes 113 melodic corpora, but I did not access or use its corpus or data. Source: https://arxiv.org/abs/2408.12635
- I compared the proposal with Hansen et al. (2021), “Predictive Uncertainty Underlies Auditory Boundary Perception,” especially the distinction between realized information content and predictive entropy.

## 2. The idea in three plain sentences

A note sequence has a local information density: how many bits of predictive surprise arrive per second. Music can regulate that density by lengthening rare events, placing them near predictable events, or balancing rarity in one dimension with predictability in another. This gives the One State a concrete way to connect note probabilities, note durations, memory backlog and processing rate, without claiming that the proposed rate is already a measured brain limit.

## 3. One formula

For the complete note event X_t (pitch, duration and any modeled rhythmic attributes), conditional probability P(X_t|H_{t-1}), and time Δt_t until the next event,

\[
\boxed{
D_t=\frac{IC_t}{\Delta t_t}
=\frac{-\log_2 P(X_t\mid\mathcal H_{t-1})}{\Delta t_t}
\quad\text{bits/s}.
}
\]

If the listener's consolidation process is a work-conserving queue with service rate (c), the corresponding workload update is

\[
B_{t+1}=\max(0,B_t+IC_t-c\Delta t_t).
\]

The expected information content before the event arrives is the conditional entropy H(X_t|H_{t-1}); thus expected input rate is event rate times mean conditional entropy. If rhythm is assumed known, X_t can be reduced to pitch alone. This is distinct from the realized surprisal of the note that actually occurs.

## 4. A made-up example, worked by hand

Suppose, for this simplified example, rhythm is already known and the pitch model assigns a particular chromatic pitch probability of 1/16. Its surprisal is 4 bits.

- If the note lasts 0.4 seconds, its information density is (4/0.4=10) bits/s.
- If it lasts 0.2 seconds, density is 20 bits/s. With a 10-bit/s service rate, only 2 bits can be consolidated during the note, so the backlog grows by 2 bits.
- If it lasts 0.8 seconds, density is 5 bits/s. The service can process 8 bits during the interval, so the 4-bit note load can be cleared and 4 bits of earlier backlog can also be processed.

A common note with probability (1/2) carries 1 bit. At 0.4 seconds its density is 2.5 bits/s. Thus the same tempo can produce very different information loads depending on the note probabilities. Lengthening a rare note lowers its density without changing its pitch; placing it near predictable notes can lower the density of a multi-note window. These are Temperley's “stretching” and “juxtaposing” strategies.

If a 17-bit backlog has accumulated, a 10-bit/s guaranteed service rate clears it in 1.7 seconds only when no new workload arrives. With continuing notes, the recurrence—not the ratio alone—determines whether the backlog grows or drains.

## 5. What this says the listener cannot do

It cannot treat 10 bits/s as an established neural processing limit. Temperley's UID paper proposes that composers and performers often smooth information density, but it does not measure a universal channel capacity. McBride and colleagues estimate a crude folk-melody information rate of about 6 bits/s by assuming a tempo of 90 BPM; they explicitly say human perceptual information rate cannot be measured directly from notation and that their estimate is approximate. Their motor-constraint analysis concerns melodic production constraints and does not establish a listener's processing rate.

It cannot impose uniform information density everywhere. Temperley acknowledges that some music deliberately creates strongly nonuniform information flow, including development sections and complex rhythmic passages; he also admits that the evidence is selective and style-dependent. UID is a compositional strategy that can support clarity and manageable flow, not a universal law of great music. Tension, climax and surprise may require deliberate local overload followed by release.

It cannot use actual surprisal alone as the whole processing load. Hansen et al. found predictive entropy independently affects dwell time even when the realized note's information content is controlled. The model therefore needs both the realized code load (IC_t) and a prospective preparation variable based on (H(N_t\mid\mathcal H_{t-1})). Nor can it substitute raw entropy over readings for predictive entropy: only the part of reading uncertainty that changes the next-note forecast is predictively relevant.

## 6. Why it must be so

Information content is measured in bits; dividing by the time available gives bits per second. That is a note-level quantity the model can compute from its own conditional probabilities and the written durations, without consulting a training corpus. A queue model can then compare that input workload with a proposed service rate. If the input rate stays below (c), the backlog can drain; if it persistently exceeds (c), backlog grows until a chunking, compression or eviction decision is required. A long note or rest supplies service time, but the exact time to clear depends on the current backlog and subsequent arrivals.

This offers a possible compositional control system. The generator can smooth information flow locally by stretching rare notes, juxtaposing rare and common notes, or balancing probability across pitch, interval, harmony and rhythm. It can also deliberately violate that smoothing to create a high-information climax, then provide repetition, a stable harmonic region or a longer duration for recovery. The objective is not constant density; it is controlled information trajectories.

The 2021 entropy result adds a prospective load: a listener may dwell longer when the distribution of possible next notes is broad, even before the actual note's surprisal is known. The body contributes the timing mechanism that can lengthen or shorten events; its motor readiness is task-dependent, not the same as (c). The model now has a coherent division between note-level information, prospective uncertainty, processing backlog and bodily timing.

**Strongest doubt:** neither Temperley's UID argument nor McBride et al.'s cross-cultural estimate establishes a universal processing rate. The 10-bit/s service rate and 17-bit buffer remain hypotheses, and the queue recurrence is a proposed mechanism rather than an experimentally established model of listening. UID's empirical support is selective and style-dependent. The useful result is the computable input measure (IC_t/\Delta t_t), not proof that a fixed 10-bit/s ceiling defines musical quality.
