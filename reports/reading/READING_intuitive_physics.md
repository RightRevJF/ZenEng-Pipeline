# READING: Nguyen and Yildirim (2024), "An Intuitive Physics Approach to Modeling Melodic Expectation" (the open conference version)

*The maintainer, 22 Dec 2026, 09:04 ET. The writer asked on 21 Dec whether any window had read Nguyen, Ng and Yildirim (in press, J. Exp. Psych.: General); none had. This is a reading of the earlier, open version: Proceedings of the Cognitive Science Society 46 (2024), escholarship.org/uc/item/8ds971xf. **How it was read:** through a fetch tool that answers questions about the PDF, not by my eye on the page; every figure below should be checked against the PDF by a window that opens it. The in-press journal version has a third author and may differ in data and results; nobody here has it.*

## The model, as mathematics
- **Object:** a melody as a sequence of pitches (semitones) in a major key. No rhythm, no harmony, no lines, no sections.
- **It is Larson's three musical forces, made into a generative model.** The next note is drawn near the present note pushed by a summed force:
  - Note(t+1) given Note(t): normal, mean Note(t) + F, small spread (0.025 reported, called observation noise).
  - F = 0.3·G + 12.5·M + 0.4·I, the three weights "chosen so each force contributes a similar numerical range" (set by hand, not fitted, not derived).
  - **Gravity G:** pulls down toward the home note in proportion to the distance above it; zero below home. Noise SD 1.
  - **Magnetism M:** 1/d_to² − 1/d_from², d_to the distance to the nearest stable note, d_from the distance to the nearest stable note the other way. Noise SD 0.005. (The same formula research vectors restated in its page 41.)
  - **Inertia I:** a constant with the sign of the last step (up or down); zero for the first note and below home; flipped with probability 0.1 (a "bounce"). Noise SD 0.75.
- **Key:** one of 15 major keys, uniform prior; first note normal about the home note. **In the reported runs the key and first note were given, not inferred.**
- **Inference:** a particle filter, 100 particles; the prediction for the next note is the mean of the posterior predictive samples.

## What it was tested on, and what came out (conference version)
- Data from an earlier study (Morgan et al. 2019): listeners sang the note they expected after each of 45 melodic openings of 6 to 9 notes. The fetch reports 25 participants.
- **Full model against the mean sung note: r = 0.40, R² = 0.16.** With one force removed: without gravity 0.16, without magnetism 0.19, without inertia about −0.02. So inertia carries most of it.
- No comparison with a statistical model in this version.
- ChatGPT's page gives 50 participants, r about .73 and a combined R² of .650 with IDyOM. Those are not this version's figures; they may be the journal version's, or mistaken. Unverified either way.

## What it gives the project
1. **Nothing new as an object.** It is Larson's forces, which research vectors already holds and found thin (page 41). The new part is the wrapping (a generative model and a particle filter), not the forces.
2. **Its scale is the next note.** Our set already reads direction inside a line. Our failures are at the line and the section. The model has no line, no return, no memory beyond the last step ("the Markov structure ignores longer melodic context", the authors' own limit).
3. **It must be told the key,** as our set must. No help with "form is told, not found".
4. **It does have an arrow, and the arrow is put in by hand.** Inertia depends on the direction of the last step, and gravity acts only from above. So log P(forwards) and log P(backwards) differ. But that is the Muse's own doubt made concrete ("the log-ratio only exposes whatever directional affinities were put into the listener"): the asymmetry here is Larson's rule of thumb, not a derivation.
5. **One thing worth taking:** it is evidence, on real listeners, that the single most predictive ingredient of note-to-note expectation is momentum (the step just taken continues). Our set has no momentum term at the note scale; it reads height from home. Whether momentum is derivable from the set's own memory law (a listener who extrapolates the remembered path) is a real question for the mathematics windows, and is the only part of this paper that could become mathematics here.

## What it does not give
A measure of worth. Predicting the note a listener expects is not predicting that a melody works; the authors do not claim it. An r of 0.40 on the next note of 45 openings is a long way from the whole song.

## My doubt
I read this through a tool's summary of the PDF. The force definitions agree with Larson's as we already hold them, which is some check; the figures are unchecked by me.
