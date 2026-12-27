# IDEA_bodily_readiness_is_task_dependent

## 1. Source and how much was read

I read the current maintainer request in `coord/chatgpt.md` (27 Dec 14:20 ET) and the prior `reports/chatgpt/FINDINGS_body_pipe_and_owed.md`. This pass went deeper on what determines bodily periods and preparation times:

- R. A. Otis, W. O. Fenn and H. Rahn, “Mechanics of Breathing in Man,” *Journal of Applied Physiology* 2 (1950), 592–607. I read the derivation and figures on minimizing respiratory work at fixed alveolar ventilation. Source: https://doi.org/10.1152/jappl.1950.2.11.592
- M. C. van der Steen and P. E. Keller, “The ADaptation and Anticipation Model (ADAM) of sensorimotor synchronization,” *Frontiers in Human Neuroscience* 7 (2013), 253. I read the full model description, phase/period correction equations, anticipation module, and discussion of the minimum interval history. Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC3677131/
- B. H. Repp and Y.-H. Su, “Sensorimotor synchronization: a review of recent research (2006–2012),” *Psychonomic Bulletin & Review* 20 (2013), 403–452. I read the sections on phase correction, period correction, tempo limits and predictive synchronization. Source: https://pubmed.ncbi.nlm.nih.gov/23397235/
- Renato Pagliara, Mark Snaterse and J. Maxwell Donelan, “Fast and slow processes underlie the selection of both step frequency and walking speed,” *Journal of Experimental Biology* 217 (2014), 2939–2946. I read the abstract, the fast/slow process results and the limitations. Source: https://doi.org/10.1242/jeb.105270
- James L. Croft, Ryan T. Schroeder and John E. A. Bertram, “The Landscape of Movement Control in Locomotion: Cost, Strategy, and Solution,” *Frontiers in Psychology* 10 (2019), 716. I read the sections on gait cost surfaces and rapid versus slow gait adaptation. Source: https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2019.00716/full
- Desbernats, Martin and Tallet, “Which factors modulate spontaneous motor tempo? A systematic review,” *Frontiers in Psychology* (2023). I read the review's scope, reported range and factor categories; it excludes cardiorespiratory rhythms and locomotion with displacement, so its range is not a walking or breathing range. Source: https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2023.1161052/full
- Smith et al., “Pre-Bötzinger complex: a brainstem region that may generate respiratory rhythm in mammals,” *Science* 254 (1991), 726–729. I read the abstract only. Source: https://doi.org/10.1126/science.1683005
- Alberta Health Services, “Vital signs,” for a typical adult resting respiratory rate of 12–16 breaths/min. Source: https://www.albertahealthservices.ca/scns/Page12979.aspx
- Alberta Health Services, “Vital signs,” for the typical resting adult respiratory-rate range of 12–16 breaths/min. Source: https://www.albertahealthservices.ca/scns/Page12979.aspx
- “How Long Is Too Long: An Individual Time-Window for Motor Planning” (2019). I read the study design, results and limitations. Source: https://pubmed.ncbi.nlm.nih.gov/31551838/

No music corpus, experiment or build was used.

## 2. The idea in three plain sentences

The body does have temporal horizons for preparing and coordinating movement, but they are task-dependent control times, not one universal bodily clock. Breathing, gait, repeated movement and sensorimotor synchronization have different mechanisms that set their periods: metabolic demand and lung mechanics, limb mechanics and energetic cost, and neural phase/period correction. The most useful candidate for the project is a readiness horizon measured in movement cycles and error tolerance, separate from the pipe's information-processing rate.

## 3. One formula

In the simplified phase-correction case, suppose each beat corrects a fraction \(\alpha\) of the current timing error and does not change the internal period. Then

\[
e_{n+1}=(1-\alpha)e_n,
\qquad
T_{\mathrm{ready}}
=
T_b\left\lceil
\frac{\ln\varepsilon}{\ln(1-\alpha)}
\right\rceil,
\]

where T_b is the task's beat/movement period and ε is the tolerated residual fraction of the initial phase error. This is an idealized consequence of phase correction, not a universal physiological law. Repp and Su show that the phase-correction gain varies across paradigms and with inter-onset interval; α=0.5 below is an illustrative choice, not a universal measured value. In ADAM, period correction is a separate parameter β that changes the timekeeper's period persistently; anticipation is a third process that predicts upcoming intervals from their recent trend.

## 4. A made-up example, worked by hand

Take a task with beat period (T_b=0.425) seconds, phase-correction gain α=0.5, and a readiness criterion of at most 10% of the initial phase error remaining. Then

\[
\frac{\ln(0.1)}{\ln(0.5)}\approx3.32,
\]

so four cycles are needed. Four cycles take (4\times0.425=1.7) seconds. The same body with a one-second beat period takes four seconds; with α=0.3, the 10% criterion takes about seven cycles. The 1.7-second result is therefore possible for one task and one correction gain, but it is not a body constant.

ADAM's anticipation module supplies a different example: it fits a line to recent inter-onset intervals to estimate a changing tempo and uses at least three intervals so the fit is overdetermined in the presence of timing noise. At an interval of about 0.567 seconds, that three-interval context is about 1.7 seconds. Again, the horizon scales with the rhythm and the chosen prediction model.

## 5. What this says the listener cannot do

It cannot infer a universal 1.7-second readiness period from the body. In ordinary resting adults, a respiratory rate of 12–16 breaths/min corresponds to roughly 3.8–5 seconds per full breath, not 1–3 seconds. At fixed required alveolar ventilation, the relation \(\dot V_A=f(V_T-V_D)\) ties breathing frequency to tidal volume and dead-space volume. Otis, Fenn and Rahn minimize elastic, viscous and turbulent work over that tradeoff: slow breathing requires larger tidal volumes and more elastic work, while fast breathing increases flow-related and dead-space costs. The optimum depends on lung resistance, compliance, dead space and required alveolar ventilation; it changes with metabolic demand. The brainstem respiratory rhythm generator and chemoreflex feedback regulate that task-specific solution.

Walking is similarly constrained rather than clocked. Leg length and gravity set a mechanical scale, while speed, step length, balance and the energetic cost surface determine the selected cadence. Since walking speed satisfies \(v=d_s f_s\), fixing speed does not uniquely fix step length or step frequency; people select combinations that minimize energetic cost under the current task and environmental constraints. Pagliara, Snaterse and Donelan measured rapid gait adjustments with response times of 1.4±0.3 seconds after a step-frequency perturbation and 2.7±0.6 seconds after a walking-speed perturbation, followed by slower adjustments of 74.2±25.4 and 79.7±20.2 seconds. They interpret the fast process as predictive and the slow process as gradual optimization of energetic cost. Croft et al. place these findings in a broader cost-surface account of locomotion. These are response times for reorganizing gait after a perturbation, not the period of a step itself.

Repeated motor tempo is not fixed either. The 2023 systematic review reports spontaneous motor tempos from about 333 to 3,160 ms across the included non-locomotor tasks and identifies many moderators, including effector, task, age, health, training and context. In sensorimotor synchronization, Repp and Su report that 1:1 tapping becomes subjectively difficult at inter-onset intervals above about 1.8 seconds, but predictive synchronization has been demonstrated at intervals up to 3.5 seconds. Thus 1.8 seconds is not a hard motor limit.

It also cannot collapse all motor preparation into one delay. Anticipatory postural adjustments, final motor programming, phase correction, period correction and slower whole-body reorganization occur on different timescales. The 2019 individual planning-window study found an individual optimum in a narrow reaching task, not a universal interval; its sample was small and the authors' proposed neural explanation remains speculative.

## 6. Why it must be so

The body is a controlled dynamical system, not a passive information pipe. Its relevant state includes movement phase, internal period, posture, muscle activation and a prediction of the next event. Preparation changes that state before the action; carryover preserves information from previous actions; feedback corrects errors after the action. Those are distinct processes.

The literature gives first-principles or mechanistic determinants for particular tasks. Respiratory frequency can be derived by minimizing mechanical work subject to ventilation demand. Gait timing scales with body geometry and gravity, then is selected on an energetic cost surface. Rhythmic action timing can be modeled by phase and period correction gains, with a readiness horizon that scales in cycles and depends on the tolerated timing error. None of these gives a universal rate that every listener must have.

The most defensible second temporal quantity for the project is therefore

\[
T_{\mathrm{ready}}=T_{\mathrm{ready}}(\text{action},\text{tempo},\text{state},\text{tolerance}),
\]

not a fixed number of seconds. For a listener who is moving, the relevant question is whether the motor system is phase-aligned and sufficiently prepared for the next action. A long note or silence may provide time for that reorganization, but the required time depends on the movement and the listener's current state.

**Strongest doubt:** the motor synchronization models are largely built around tapping and drumming, not the full-body experience of listening to a song. The gait accommodation result is task-specific, and the breathing optimization concerns ventilation, not musical phrase perception. These results establish that bodily readiness is a real, separate, task-dependent temporal process; they do not yet prove that it determines musical phrase boundaries. The 1.7-second match remains a coincidence unless a specific movement task, correction gain and readiness criterion are independently specified.
