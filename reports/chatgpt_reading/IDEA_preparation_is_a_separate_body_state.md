# IDEA_preparation_is_a_separate_body_state

## 1. Source and how much was read

- Caroline Palmer, “Time Course of Retrieval and Movement Preparation in Music Performance,” *Annals of the New York Academy of Sciences* 1060 (2005), 360–367. I read the complete article, including the retrieval-range model, motion-capture findings and cascade-versus-stage argument. Source: https://doi.org/10.1196/annals.1360.030
- Dietrich Ebert, Harald Hefter, Ferdinand Binkofski and Hans-Joachim Freund, “Coordination between Breathing and Mental Grouping of Pianistic Finger Movements,” *Perceptual and Motor Skills* 95 (2002), 339–353. I read the full abstract and methods/results available through PubMed and the journal record. Source: https://doi.org/10.2466/pms.2002.95.2.339
- Flora Nassrallah, Gilles Comeau, Donald Russell and Isabelle Cossette, “Coordination of Breathing and Various Movement Markers During Pianists’ Performance Tasks,” *Perceptual and Motor Skills* 116 (2013), 1–20. I read the full article, including its eight-pianist scale/arpeggio study and discussion of the conflicting 2002 results. Source: https://doi.org/10.2466/22.25.26.PMS.116.1.1-20
- Yutaka Sakaguchi and Eriko Aiba, “Relationship between Musical Characteristics and Temporal Breathing Pattern in Piano Performance,” *Frontiers in Human Neuroscience* 10 (2016), 381. I read the full article, including 15 pianists, 10 excerpts, breathing analyses and limitations. Source: https://doi.org/10.3389/fnhum.2016.00381
- Anna Immerz and Franka Zebe-Sheng, “Synchronization between singer and pianist in Lied duos—an analysis of respiratory patterns during the performance of classical art songs,” *Frontiers in Psychology* 17 (2026). I read the complete article, methods, statistical results, discussion and limitations. Source: https://doi.org/10.3389/fpsyg.2026.1888535
- Yoles-Frenkel, Avron and Prut (2016) on motor preparation during rhythmic tapping, and Craig et al. (2021) on anticipatory trunk movements by two elite pianists, were also read in full.

## 2. The idea in three plain sentences

Preparation is a distinct body state, not merely stored memory: performers retrieve upcoming items, prepare movements, and coordinate breathing before the next phrase or gesture. These processes overlap but have different time courses—pitch retrieval is earlier and slower, while movement preparation is later and faster; breathing can synchronize with musical grouping and with another performer. The music can cue this preparation through meter, anacrusis, rests, phrase structure and upcoming motor demands, but the timing is performer- and task-dependent.

## 3. One formula

A candidate body-preparation state is a coupled phase-and-action state:

\[
\boxed{
P_t=
\big(
\theta_{\mathrm{meter}}(t),
\theta_{\mathrm{breath}}(t),
M_{t:t+k}
\big),
}
\]

where \(\theta_{\mathrm{meter}}\) is the inferred beat/grouping phase, \(\theta_{\mathrm{breath}}\) is respiratory phase, and \(M_{t:t+k}\) is the motor plan for the next few actions. In some performers and tasks, breathing and meter may phase-lock at an integer ratio, but this is not universal. Palmer's review reports pitch retrieval roughly 400–700 ms before an event and movement preparation roughly 150–500 ms before it, with substantial overlap.

## 4. A made-up example, worked by hand

Imagine a singer–pianist duo approaching a new vocal phrase. The singer begins inhaling before the entrance; the pianist starts preparing and may inhale slightly earlier to support the singer. A short pickup then signals the coming metrical head. The pianist's fingers and the singer's vocal apparatus are prepared before the downbeat, while the melodic phrase may already have begun with the pickup.

A schematic—not a measured universal timing—might be:

- (t=-1.0\) s: singer begins phrase-preparation inhalation;
- (t=-0.8\) s: pianist begins anticipatory inhalation;
- (t=-0.4\) s: the pickup begins and the motor plan is refined;
- (t=0\): downbeat and main phrase entrance.

The 2026 Lied-duo study recorded 282 inhalations from six professional singer–pianist duos performing two art songs. Pianists generally began inhaling earlier than singers; overlapping phrase-initial inhalations showed closer coordination in onset, peak and duration. However, phrase category was not a significant predictor in the onset/peak models, and the study did not measure performance quality. The result is evidence of anticipatory respiratory coordination, not a universal timing law.

## 5. What this says the listener and performer cannot do

They cannot collapse retrieval and movement preparation into one process. Palmer's review reports that pitch items are available about 400–700 ms before production, while finger trajectories begin changing about 150–500 ms before a keystroke. The two processes overlap, which argues against a serial model in which retrieval must finish before movement preparation begins.

They cannot assume one universal breathing pattern. Ebert et al. found integer-ratio relationships between breathing and notated meter in six pianists performing the same finger exercise under different meters. But Sakaguchi and Aiba's study of 15 pianists across 10 excerpts found strong individual differences; a later scale/arpeggio study did not reproduce consistent breath–finger coordination. Breathing depends on musical organization, tempo, task and performer. Nassrallah et al. (2013) found no consistent phase coordination between breathing and scale/arpeggio movement markers in eight pianists, with only a few exceptional cases; this conflicts with the meter-related coupling found by Ebert et al. (2002) for a differently structured exercise.

They cannot infer that synchronized breathing necessarily improves musical quality. Immerz and Zebe-Sheng's 2026 study is exploratory, uses six established duos and two classical songs, and explicitly did not evaluate artistic quality. The authors also cannot determine whether pianists intentionally synchronize their inhalations or whether the musical structure itself elicits the pattern.

They cannot assume notes alone specify the actual breath. The score can reveal rests, phrase length, meter, range, leaps and likely breath opportunities, but actual inhalation depends on the singer, lyrics, dynamics, interpretation and physical capacity.

## 6. Why it must be so

Carryover and preparation solve different problems. Carryover retains information from the past that remains useful; preparation uses that information now to configure the body for an action that has not yet happened. The evidence suggests at least three overlapping preparation channels: retrieval of upcoming pitches, motor planning for the next gesture, and respiratory/beat-phase coordination.

The music can cue those channels. A pickup may provide a preamble before the downbeat; a rest may permit inhalation; a large leap may trigger anticipatory trunk movement; a phrase boundary may synchronize singer and pianist breathing. The cues are computable from notes and durations, but the response is embodied and individual.

For the four-process listener map, Preparation should therefore be its own process, not a component of Kept:

1. **Carryover:** preserve compressed predictive information from the past.
2. **Preparation:** forecast upcoming notes and actions; maintain beat phase, motor readiness and (for singing) respiratory readiness.
3. **Processing:** encode the current note event and update Open/Pending.
4. **Commitment:** settle phrase cuts and pass completed units into Carryover.

**Strongest doubt:** the body-preparation literature is heterogeneous. Some studies show meter–breath coupling, others do not; respiratory synchronization is not yet tied to artistic quality; and the time courses depend on instrument, performer, tempo and task. The defensible result is that preparation is a separate, multi-scale state—not that there is one universal bodily clock.
