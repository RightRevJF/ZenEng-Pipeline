# Why should the fit without pitch track the writer where the fit with pitch did not? (test songs, 15 Dec 2026)

**Asked by:** the maintainer, 11:15: "from PR03's principle, no song opened: why should the fit without pitch track the writer's choices where the fit with pitch did not? If no reason can be derived, say so."

**Mantra: engine checked** (PR03 as coded in `studies/bench/pr03.py` on luthier-v8-stage1: m = z(metric weight) + z(log duration) + z(pitch against the line's median); FIT_NO_PITCH drops the third term; both print and draw nothing); **goal** (know from the notes alone which setting of the words works); **mathematics first** (PR03's principle and my check of it, PROSODY_FIT_CHECK.md, made-up lines only). **No song opened, and no P1 figure used as a lead.** The 10 of 11 is a reading after some twenty readings; nothing below leans on it.

## The short answer
A reason can be derived for why the **pitch term should not help**. No reason can be derived for why the fit without pitch **should track this writer** beyond what the probe already showed: it reads stress damage. So the 10 of 11 is expected to shrink. That is the honest form of the answer.

## 1. Why the pitch term should not help (derived)
- **The principle's own pitch cue is declination and a local accent.** In speech, pitch falls across a statement and resets; a nucleus is marked by a pitch movement, not by height above the line ('t Hart et al.; Pierrehumbert, as PR03 cites them).
- **The coded term reads height against the line's median.** On the same words and rhythm, a line whose stressed pitches fall reads FIT 0.761; one that climbs to its nucleus reads 0.866, the setting forbid 4 marks (PROSODY_FIT_CHECK.md, A).
- **So the term mostly reads the line's direction, a property of the whole line, not of the words' fit.** Two settings of the same words differ in direction for reasons that have nothing to do with fit: where the line sits in the section, where it hands over, whether it is the climb to a title.
- **Consequence:** with pitch, the fit is (fit of stress to beat and length) plus (a term that follows the line's direction). If the writer's choices do not follow direction, or follow it the other way, the second term is noise or worse. Removing it cannot lower agreement with a writer who hears stress through beat and length, and should raise it. That is a reason, derived from the principle, for the direction of the difference.

## 2. Why the rest might track the writer (not derived beyond the probe)
- **What is left is two cues of English stress in song: the beat it lands on, and how long it is held.** This is the strongest-grounded part of the principle (Palmer and Kelly 1992 on stress and metre; PR03's own speech sources for duration).
- **The probe showed it reads stress damage:** at home 14 of 14, away 0.856 on 146 CoCoPops pairs (v55's Table IA).
- **The step that is missing:** that the writer sets aside the side with more stress damage. That is plausible, but it is a claim about him, not a consequence of the principle. Where both of his sides are sound (no stress damage on either), the principle gives no reason for the fit to choose, and its choice there should be a coin.
- **The counter-ground:** Nichols, Morris, Basu and Raphael (ISMIR 2009) report that in popular lead sheets stressed syllables tend to sit at melodic peaks. If that holds for this writer, a pitch cue belongs in the fit, read locally (against neighbours), not by height against the line's median. So "drop pitch" is not shown; "drop **this** pitch term" is.

## 3. Predictions this gives, written before any reading (for songwriting's PREDICTION files from song 79, and B3)
1. **Damage pairs and sound pairs apart.** In each pair, mark a side as damaged if a stressed syllable sits off the beat and shorter than the line's median (PR03's forbid 1 or 2 fires). Where exactly one side is damaged, FIT_NO_PITCH should prefer the other, and the writer with it. **Where neither side is damaged, the prediction is no better than a coin.** If FIT_NO_PITCH tracks him as well on sound pairs as on damaged ones, my reason is not the reason, and something else is carrying it.
2. **The two cues should agree.** Split FIT_NO_PITCH into a beat-only fit and a length-only fit. If both are cues of stress, as the principle says, each should lean the same way as the whole. If only one carries it, the principle's account is too wide.
3. **The pitch term's sign.** Where FIT and FIT_NO_PITCH prefer different sides, the side FIT prefers should be the one whose line climbs more (by section 1). If that fails, my account of why the pitch term hurt is wrong.
- **On B3:** FIT_NO_PITCH should not move arousal within a song more than FIT does. Nothing in the principle ties stress fit to arousal. A sign there would need its own reason.

## What this does not say
- It does not say FIT_NO_PITCH is the writer's ear. It says why removing this pitch term should not hurt, and where its lead should hold (damaged pairs) and where it should not (sound pairs).
- Nothing here changes the engine. FIT_NO_PITCH stays a print.
