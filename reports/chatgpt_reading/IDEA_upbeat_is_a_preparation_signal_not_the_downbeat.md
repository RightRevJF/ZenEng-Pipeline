# IDEA_upbeat_is_a_preparation_signal_not_the_downbeat

## 1. Source and how much was read

- Justin London, Tommi Himberg and Ian Cross, “The Effect of Structural and Performance Factors in the Perception of Anacruses,” *Music Perception* 27 (2009), 103–120. I read the complete article, all three experiments, results, discussion and appendices. Source: https://doi.org/10.1525/MP.2009.27.2.103
- W. Tecumseh Fitch, “Rhythmic Cognition in Humans and Animals: Distinguishing Meter and Pulse Perception,” *Frontiers in Systems Neuroscience* 7 (2013), 68. I read the sections on metrical heads, melodic/metrical trees and anacrusis. Source: https://doi.org/10.3389/fnsys.2013.00068
- Michal Yoles-Frenkel, Maayan Avron and Yifat Prut, “Impact of Auditory Context on Executed Motor Actions,” *Frontiers in Integrative Neuroscience* 10 (2016), 1. I read the complete article, including EMG/acceleration methods and the preparation/entrainment results. Source: https://doi.org/10.3389/fnint.2016.00001
- Shannon Proksch et al., “Motor and Predictive Processes in Auditory Beat and Rhythm Perception,” *Frontiers in Human Neuroscience* 14 (2020), 578546. I read the full review. Source: https://doi.org/10.3389/fnhum.2020.578546
- W. Tecumseh Fitch, “Dance, Music, Meter and Groove: A Forgotten Partnership,” *Frontiers in Human Neuroscience* 10 (2016), 64. I read the complete essay. Source: https://doi.org/10.3389/fnhum.2016.00064

## 2. The idea in three plain sentences

A musical phrase can begin melodically before its metrical head: the pickup belongs to the phrase that follows, while the downbeat is where the dancer or performer begins the main movement. Listeners can infer this anacrusis from rhythmic grouping, and rhythmic auditory cues reduce variability in muscle preparation before a tap. The upbeat is therefore a plausible preparation signal—a preamble that lets the body get ready for the downbeat—but the causal link between hearing a pickup and motor preparation has not yet been directly demonstrated in one experiment.

## 3. One formula

For an anacrustic phrase, define the preparation interval as

\[
\boxed{
T_{\mathrm{prep}}
=
t_{\mathrm{downbeat}}
-
t_{\mathrm{pickup\ onset}}.
}
\]

This interval is computable from the onsets once the melodic grouping and metrical head have been inferred. It is not a universal constant: it varies with the number and duration of pickup notes, tempo, meter and performance. The motor system's final pre-movement adjustments occur on a shorter scale; in Yoles-Frenkel et al., preparatory EMG differences appeared roughly 200–300 ms before a tap.

## 4. A made-up example, checked against the studies

At 120 beats per minute, a quarter note lasts 0.5 seconds. Suppose a phrase begins with two short eighth notes followed by a longer quarter-note downbeat. The two pickup notes provide a 0.5-second preamble. A dancer can use that preamble to prepare the step, but should place the step on the downbeat, not on the first pickup note.

London, Himberg and Cross tested short-short-long (SSL) versus long-short-short (LSS) openings. In their first experiment, SSL patterns were heard as anacrustic on average about 79% of the time, while LSS patterns were heard as anacrustic about 12% of the time. Rhythmic duration was the dominant cue; melodic direction, interval size and implied harmony had much smaller effects. Tempo also changed anacrusis judgments, but only in interaction with the rhythmic pattern.

Yoles-Frenkel et al. measured finger acceleration and muscle activity in 34 participants. Rhythmic tapping produced lower variability in preparatory muscle activity than random tapping; the EMG difference appeared about 200–300 ms before tap onset, and acceleration differences about 150–50 ms before the tap. With rhythmic cues, participants' taps became predictive after roughly 3–6 beats. This demonstrates bodily preparation and beat anticipation, but not that the pickup itself caused them.

## 5. What this says the listener cannot do

It cannot assume every phrase needs a pickup. Many phrases begin directly on a downbeat; a body can prepare from an already established beat and meter without an anacrusis.

It cannot infer anacrusis from pitch or harmony alone. In London et al., rhythmic duration was the dominant determinant; when rhythmic structure was removed, pitch-based and harmonic cues had only modest effects. A note-only model that ignores durations and rests will miss much of the preparation signal.

It cannot identify the pickup with the action onset. Fitch's two-tree account places melodic grouping and metrical grouping out of phase: the pickup belongs to the coming phrase, but the metrical head is the downbeat. Starting the movement on the pickup would be mistimed for the dance step described.

It cannot claim that the 1.7-second queue ratio is a motor-preparation interval. The measured final muscle-preparation window is on the order of hundreds of milliseconds, while the pickup interval can be shorter or longer depending on tempo and phrase design. These are different temporal variables.

It cannot claim causality from the current studies. London et al. measured anacrusis perception through tapping; Yoles-Frenkel et al. measured motor preparation under rhythmic versus random cues; Fitch proposes that pickups act as a preamble for dancers. No cited experiment directly manipulates anacrusis and measures whether it changes anticipatory muscle preparation in dancers.

## 6. Why it must be so

The body does not merely react after a downbeat. It maintains a predictive beat phase and prepares movement before the expected event. A pickup can provide a melodic and rhythmic signal that the metrical head is approaching. The phrase's melodic organization starts early; the body's principal action begins at the downbeat. This is a concrete reason to keep **preparation** separate from **carryover**: carryover retains what has happened, while preparation reorganizes the body for what is about to happen.

The four listener processes can now be stated more concretely:

1. **Carryover:** retain compressed motifs, harmonic context and other past information that predicts future notes.
2. **Preparation:** maintain beat phase, forecast the next event, compute predictive uncertainty, and ready the relevant motor action; an anacrusis can supply a pre-action cue.
3. **Processing:** encode the actual note event, update Open/Pending, and consolidate information at the available rate.
4. **Commitment:** settle the phrase boundary and pass the completed unit into carryover.

For a note-only generator, a candidate preparation feature is the interval from the first pickup onset to the inferred downbeat, together with the rhythmic grouping that makes the pickup perceptible. The body module should align the main action to the metrical head, while the phrase model groups the pickup with the phrase that follows. In dance-oriented music, offbeat events can also energize the upward part of a movement cycle; Fitch's account is a theoretical explanation of groove and syncopation, not a universal rule for all styles.

**Strongest doubt:** the upbeat is a strong candidate for a preparation signal, but it is not a necessary feature of every phrase and the causal motor mechanism remains untested. The defensible result is a distinction the model can represent: melodic phrase onset, metrical downbeat, and bodily action onset need not be the same event.
