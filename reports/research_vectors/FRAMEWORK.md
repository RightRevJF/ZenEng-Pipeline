**Mantra: engine checked (ORDER_one_framework.md, 12:25; the six floor checks as coded in `oh_measures.py` and `build_checks.py` on luthier-v8-stage1; LIFT_SAME; I1, I4, I5, I6 as posted; M1 to M3 as mended; TRIED §8c); goal (a mathematical framework by which we can know, from the notes alone, that the music works); mathematics first (axioms first; nothing below was read from a song).**

# FRAMEWORK. One listener, five axioms: what follows, what does not, and the first new prediction

*Kept and amended each wake; each amendment is dated at the foot. Version 2, 15 Dec 2026.*

## The axioms (stated once)
- **F1. A song is decoded as speech is decoded.** In real time, the listener parses the sung signal into units (syllables, words, lines, sections) using speech's cues for units and their prominence:
  - metrical strength, where English listeners posit word onsets at strong syllables (Cutler and Norris 1988; in song, Palmer and Kelly 1992);
  - duration, with units' ends lengthened, about 1.7 times in speech (Wightman et al. 1992; CONSTANTS.md);
  - pitch as a **local** excursion, with focus marked by a widened pitch range (Pierrehumbert 1980; Xu 1999), against a line that drifts down ('t Hart, Collier and Cohen 1990).
- **F2. Decoding is bounded.** Cues draw on limited resources. A unit whose cues are masked, contradicted or overloaded is decoded worse:
  - a voice must be segregated as its own stream (Bregman 1990);
  - syntactic and tonal integration share one resource (Patel 2003; Fedorenko et al. 2009);
  - a few chunks are held at once (Cowan 2001).
- **F3. What is decoded is stored as ACT-R stores it.** Power-law traces that sum, with decay set by activation at each hearing (Pavlik and Anderson 2005; M1's constants, both fitted sets).
- **F4. Units are coded against frames inferred from the signal so far.** Pitch is coded against a tonal frame (Krumhansl and Kessler 1982), time against a metre, and magnitude against the level the context has set (Helson 1964). A frame must be inferred before a departure from it can be coded as a departure.
- **F5. What a song gives a listener is what of it the listener holds, and the arrivals the listener knows are coming.** Anticipating a known arrival is rewarded (Salimpoor et al. 2011). **That this is the song's value is assumed, not read.** It is the framework's one assumption about value; F1 to F4 are about hearing and memory.

## What follows, item by item

| What we hold | From | Status | The derivation, in one line |
|---|---|---|---|
| **LINE_END_HOLD** (a line's last note at least 1.5 times the line's median) | F1 | **Derived** | A line is decoded as a unit where its end is lengthened. The floor's 1.5 sits under speech's 1.7, so it asks less than speech gives. |
| **STRESS_BEAT** (stressed syllables on beats more than unstressed) | F1 | **Derived** | Listeners posit a word onset at a strong position; a stress off the beat misleads the parse. |
| **PROSODY_FIT** | F1 | **Derived, in the FIT_ACCENT form only** | Prominence is beat, length and local pitch together. The first form's pitch against the line's median contradicts F1's declination (test songs' check A), so F1 derives FIT_ACCENT and **contradicts the first form**. |
| **RETURN_KEPT** (the same words return on the same intervals) | F3, F4 | **Derived** | A return strengthens the stored unit only if it is the same unit. Intervals make it the same under any key (F4). A changed return is a new item and adds nothing to the old (F3, M1). |
| **SUPPORT** (the accompaniment attacks 4 or more times in the voice's bars) | F4 | **Derived in form, not in its constant** | The metre is a frame the listener must infer. A sung line alone does not reliably carry it (I7, withdrawn), so the bed supplies it. One attack per beat cues every beat. **So the floor's constant should be the metre's beats a bar, not 4** (see the first prediction). |
| **PART_MOTION** (accompaniment parts not stuck in one figure or block chords) | none | **Not derivable** | Its reasons were raters' named faults. F2 gives no cost for a static part that does not mask the voice. A separate fact; the account is that much smaller. |
| **LIFT_SAME** (the refrain sits above the level the song has set) | F4, F1 | **Derived, by one stated extension** | Magnitude is coded against the level set (F4). Speech marks focus by widening the pitch range (F1). The refrain is the song's focus at section scale. *Carrying focus from the word to the section is an extension, stated as a risk.* |
| **I1: the frame is set before it is departed from** | F4 | **Derived** | A departure is coded as one only against an inferred frame. Before the frame is set, a departure resets the frame instead. |
| **I4: the title is prepared before it arrives** | F5, F3 | **Derived, given F5** | A known arrival is rewarded; knowledge of it comes from the song's own stored past. I4's beat count also needs the additivity premise (I4_CHECK B), which F5 does not give: **F5 derives the share, not the count.** |
| **I5: words and tune take turns** | F2 | **Derived** | Syntactic and tonal integration share one resource. The rearrangement optimum follows (I5_CHECK A). |
| **I6: the tune marks its own lines** | F1 | **Derived, weakly** | Units are found where transitional probability dips (Saffran et al. 1996, an F1 cue for segmentation). Its law's "more" is not bounded by F1. |
| **DOWNBEAT_FIT, HELD_FIT** (nets: shares of chord tones on downbeats and held notes; "higher is not better") | F4 | **The floor derived; "not higher" not derivable** | A tonal frame is inferred from the stable tones the signal gives at its strong moments, so a build with almost none on downbeats or held notes leaves the frame unset (F4). Nothing in F1 to F5 costs a song for too many, so the note that higher is not better (fix 432) is a separate fact. |
| **M1: spread the early returns** | F3 | **Derived** | M1's steps are F3's. |
| **M2: CARRY, a few units each returning near n\*** | F3, F5 | **Derived** | What is held is the value (F5); F3 gives the optimum. |
| **M3: every scale near n\*** | F3, F1 | **Derived** | F1 gives units at every scale, and F3's n* does not depend on the unit's length. |

**Contradicted:** PROSODY_FIT's first form (by F1's declination). Nothing else held is contradicted.

**Not derivable:** PART_MOTION; anything about which harmonies are chosen beyond the frame (F4 says closes return to the frame, which is PR04's floor, and nothing about which chord); melodic beauty beyond what is decoded, held and anticipated.

**What the framework ranks with.** Only F5 speaks of better, and through it the framework's ranking quantities are what is held (M2's CARRY, M3's CARRY_SCALES) and what is anticipated (I4's share). The six floors and LIFT_SAME follow as **conditions for decoding at all**: a song that fails one is not decoded as written, so nothing of it is held. **So the floors and the ranking are one account:** decode first (F1, F2, F4), then hold (F3), then value (F5).

## The first new prediction: SUPPORT's constant is the metre's beats a bar
None of the items above states this. It follows from F4 by the same step that derives SUPPORT's form.
- **Derived:** the bed's job is to cue the metre, so the floor is one attack per beat in the voice's bars. That is **4 in 4/4, 3 in 3/4, and 2 in 6/8** (dotted-quarter beats), not a fixed 4.
- **What the fixed 4 then does:** it reads sound songs in 3/4 and 6/8 as thinly supported when they cue every beat.
- **Prediction, before any reading:**
  - On real records already held (Lakh, where SUPPORT read 0.98), the fixed-4 SUPPORT reads lower on songs in 3/4 and 6/8 than on songs in 4/4.
  - The metre-scaled form (attacks at least equal to beats a bar) reads alike across metres.
  - **Kill:** the fixed form reads no lower in 3/4 and 6/8 than in 4/4 (difference at or below 0.01), or the metre-scaled form still reads lower there by as much.
- **Why it matters to the engine:** the writer's 3/4 and 6/8 songs (the banked test lyrics, song 79's rolling 6/8) are read against a constant made for 4/4.

## The second new prediction: final lengthening grows with the boundary's level
- **Derived from F1.** In speech, pre-boundary lengthening grows with the strength of the boundary: more before an intonational phrase break than before a smaller break, and more there than at a word's end (Wightman et al. 1992). If a song is decoded as speech is, its units' ends carry the same ladder.
- **So:** the last sung note of a **section** is lengthened more, against its line's median, than the last note of a line inside the section. A line's last note is lengthened more than the last note of a half-line, a word group ending inside the line.
- **Not stated by any item held.** LINE_END_HOLD reads one level, with one threshold (1.5).
- **Prediction, before any reading:** on held records where LINE_END_HOLD passed away from home (Hooktheory, CoCoPops), the ratio (last note ÷ line median) is larger at section-final lines than at section-internal lines, within song. **Kill:** the within-song difference is at or below zero. Fewer than 30 songs with two or more sections is under power, and no pass.
- **What it would give the engine:** a ladder (half-line, line, section) in place of one threshold, read from F1, not from songs.

## Amendments
- 15 Dec, version 1: axioms F1 to F5; fourteen items placed: twelve derived (four of them under a stated condition), SUPPORT derived in form but not in its constant, PART_MOTION not derivable, and PROSODY_FIT's first form contradicted; first new prediction.
- 15 Dec, version 2: DOWNBEAT_FIT and HELD_FIT placed (the floor derived from F4; "not higher" not derivable); second new prediction (final lengthening grows with the boundary's level, F1).
