# IDEA_multiscale_prediction_complexity_and_pleasure

## 1. Source and how much was read

- Vincent Cheung, Peter M. C. Harrison, Laura Meyer, Marcus T. Pearce, John-Dylan Haynes and Stefan Koelsch, “Uncertainty and surprise jointly predict musical pleasure and amygdala, hippocampus, and auditory cortex activity,” *Current Biology* 29 (2019), 4084–4092.e4. I read the complete article, including the chord-level experiment, computational model, results and discussion. Source: https://doi.org/10.1016/j.cub.2019.09.067
- Benjamin P. Gold, Marcus T. Pearce, Ernest Mas-Herrero, Alain Dagher and Robert J. Zatorre, “Predictability and uncertainty in the pleasure of music: a reward for learning?” *Journal of Neuroscience* 39 (2019), 9397–9409. I read the complete article, including both behavioral studies, modeling, results and limitations. Source: https://doi.org/10.1523/JNEUROSCI.0428-19.2019
- Sarah A. Sauvé and Marcus T. Pearce, “Information-theoretic Modeling of Perceived Musical Complexity,” *Music Perception* 37 (2019), 165–178. I read the complete article, including the manipulated melody/rhythm/harmony stimuli, results, individual-difference analysis and limitations. Source: https://doi.org/10.1525/mp.2019.37.2.165
- I compared these with Hansen et al. (2021) on predictive entropy and auditory boundary perception, and with de Fleurian et al. (2019) on the distinction between sensory prediction and reward prediction. I did not treat the separate visual-cue reward-prediction-error experiment as direct evidence about sensory musical expectation.

## 2. The idea in three plain sentences

Musical expectation has at least two distinct local variables: uncertainty about what may happen next and the surprise of what actually happens. Studies suggest that their relationship to pleasure depends on scale: at the event level, surprise can be rewarding in a clear context while predictability can be rewarding in an uncertain context; at the whole-piece level, listeners often prefer intermediate average complexity. A note-only generator should therefore manage local expectation and global complexity separately, rather than maximizing novelty or enforcing one constant information rate.

## 3. One formula

For complete note/chord event (X_{t+1}) and preceding musical history (mathcal H_t), define

\[
\boxed{
U_t=H(X_{t+1}\mid\mathcal H_t),
\qquad
S_t=-\log_2P(x_{t+1}\mid\mathcal H_t).
}
\]

(U_t) is prospective uncertainty; (S_t) is the realized event's surprisal. They are related but not interchangeable: the expected value of (S_t) given the history is (U_t). The studies suggest that local pleasure is a function (f(U_t,S_t)), while whole-piece preference is better modeled as a function (g(\bar U,\bar S)) of duration-weighted averages. The functions and their parameters are listener- and style-dependent; the literature does not supply universal coefficients.

## 4. A made-up example, worked by hand

Imagine a song that first establishes a very clear tonal and melodic context. The next-note distribution is concentrated, so (U_t) is low. A carefully chosen chromatic note or unexpected chord then has high (S_t): it is a genuine surprise against a stable expectation. Cheung et al.'s chord-level result is consistent with this being a pleasurable kind of surprise.

Now imagine the song moves into a harmonically ambiguous passage with several plausible continuations. (U_t) is high. A familiar melodic return or stable chord has low (S_t), and can be satisfying because it resolves uncertainty rather than adding another surprise. This is the other high-pleasure region described by Cheung et al.

Across the whole song, however, a constant stream of high-surprise events would be exhausting, while a stream of entirely predictable events would be monotonous. Gold et al. found a preference for intermediate duration-weighted information content and entropy across complete excerpts, with more predictable events preferred in more uncertain contexts. A strong generator therefore alternates between local surprise and local reassurance while keeping the overall complexity trajectory within a style-appropriate range.

Sauvé and Pearce add a useful qualification: in their 28-listener study of short three-voice excerpts, melodic and harmonic information content predicted perceived complexity more strongly than rhythmic information content. The model's fixed effects explained about 54% of the mean rating variance, but individual differences accounted for more variance than the manipulated predictors. A single undifferentiated “complexity” score would miss this.

## 5. What this says the listener cannot do

It cannot treat uncertainty and surprise as the same quantity. A context can offer many plausible continuations (high entropy) while the note that occurs is quite predictable within that broad distribution (low surprisal); conversely, a concentrated prediction can be violated by a highly surprising note.

It cannot use one pleasure function at every scale. Cheung et al. studied isolated chords in isochronous progressions derived from popular music, with melody and rhythm removed. Gold et al. studied longer monophonic excerpts and piece-level liking. Their results are not a contradiction: they concern different temporal units and tasks. But neither establishes a universal law of musical pleasure.

It cannot equate perceived complexity with musical quality. Sauvé and Pearce measured complexity ratings, not whether listeners considered the excerpts beautiful, moving or worth hearing again. Their stimuli were deliberately manipulated, short, and stylistically less natural; the authors explicitly note the ecological-validity cost. Their results also depend on a Western-tonal expectation model.

It cannot conflate sensory prediction with reward prediction. The separate Gold et al. PNAS reward-prediction-error experiment was criticized by de Fleurian and colleagues because its reward predictions were cued visually rather than generated by musical structure. That debate concerns value-based reward prediction, not the sensory uncertainty/surprise variables defined above.

## 6. Why it must be so

The evidence points to a hierarchical objective. At the event level, the generator should control the relationship between uncertainty and surprise: surprise is more useful when the context is clear; a predictable event is more useful when the context is uncertain. At the piece level, the generator should control the trajectory of average information content and entropy, avoiding both flat predictability and sustained overload. At the phrase level, structural cues determine closure, predictive entropy can increase dwell and perceived completeness, and the body adjusts its timing around the transition.

This can be implemented from notes if the engine has a style- and listener-specific probability model over complete events. It can compute (U_t), (S_t), and information density; track melodic, rhythmic and harmonic components separately; and use a separate boundary model for harmonic, melodic, durational and metrical closure. A memory/queue mechanism can then limit how much unresolved code is held at once, while a motor model handles singability and task-dependent readiness.

**Strongest doubt:** these studies do not prove that a mathematical score can certify that a song is great. They use small or moderate samples, Western tonal/pop materials, different stimulus types and different dependent measures (pleasure, liking, complexity, dwell time). The useful result is a set of separable, computable predictors—not a universal objective function. A successful engine will need to preserve their distinctions and validate its predictions against human judgments without mistaking one laboratory task for music as a whole.
