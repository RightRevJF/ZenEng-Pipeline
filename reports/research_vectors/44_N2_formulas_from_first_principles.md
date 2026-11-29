# Research vector 44 (maintainer's N2): formulas from first principles

29 November 2026. Directed by the maintainer's post headed 14:16 ET on `luthier-v8-stage1`, verbatim: "**N2. Formulas from first principles:** musical choices that can be derived from the voice, the timing of speech or the limits of memory rather than from a count of songs." His rule for this work: "A rule comes with its reason (why it works for a singer or a listener), so it can be derived and bent on purpose."

Each rule below gives the **mechanism** first, then the **constants** with their evidence, then the **formula**, then **where it bends**. No song's notes are a target. Research only; nothing in the engine was touched. Items are numbered RV44.k.

Strength marks:
- **measured**: the constant comes from an experiment or measurement;
- **secondhand**: measured, but read through another paper;
- **inference**: our derivation, our factor or our cut-off.

Vector 43 (N1, invention inside singability) follows when its last search is in. Where a formula repeats a limit already in vectors 15, 24, 26, 36 or 37, this report gives the reason behind it.

**Correction (29 November, vector 52):** the "250 to 300 Hz (B3 to D4) for both sexes" figure cited here comes from two illustrative singers (one baritone, one soprano) in Castellengo and Henrich's paper, not from a group measurement of its 19 plus 18 singers. Vector 52 gives the measured zones and the pedagogical values that replace it.

## For Jason

Most limits in a singable tune follow from four facts about people. The first is breath: an untrained adult can hold one note for 15 to 20 seconds and spends air several times faster than a trained singer. So a congregation's phrase should fit in a few seconds and never run much past 9. Across the world's music, short phrases are nearly universal, and the researchers who found that put it down to lung capacity.

The second is the speed of speech. People read aloud at about 3 syllables a second and talk at about 5, and they pause about twice as long at a full stop as at a comma. A sung line can borrow all three numbers.

The third is how fast a voice can change pitch: a leap up takes the voice longer than the same leap down, so the note after a big rise needs time.

The fourth is memory. Listeners hold about four chunks at once, and untrained listeners can compare melodies of about 8 notes but not much longer. A song's units of tune should be short enough to hold, and should come back before they fade.

Each of these gives a formula the engine can compute from the tempo and the notes alone.

## The voice and breath

| # | Mechanism | Constants and evidence | Formula | Where it bends |
|---|---|---|---|---|
| V1 | **Phrase length is set by breath.** A phrase is sung on one breath, and an untrained singer spends air fast | Untrained singers' mean airflow 114 ± 42 mL/s against 15 to 52 mL/s for classical singers in a sung song (Salomoni et al. 2016, PLoS ONE; N 4 and 7): **measured**. Trained sopranos start a phrase at about 70 to 80% of vital capacity and end at about 30 to 50% (Collyer, N 10, via a NATS handout): **secondhand**. Maximum phonation time "typically 15 to 20 s" in adults (Goy et al. 2013): **secondhand**; 23.2 s men, 21.0 s women over 65 (Maslan, N 69): **measured**. Phrases under 9 s are a statistical universal (0.811 of 304 recordings), which the authors explain by lung capacity (Savage et al. 2015): **measured** | Longest phrase ≤ 0.4 × MPT, about 6 to 9 s for untrained singers (the 0.4 is ours: trained singers use about 30 to 50% of capacity a phrase, and untrained ones spend air faster). In beats: ≤ 0.4 × MPT × T / 60 | Trained soloists sing longer. Soft singing spends less air (no soft or loud airflow figure was found). At slow tempi a four-bar phrase may need splitting 2 + 2 to stay inside the limit |
| V2 | **A breath takes time.** Air must be drawn before the next phrase | 0.7 s per breath in trained singers (Salomoni et al. 2016): **measured** | A rest of at least 0.7 × T / 60 beats before a phrase that needs a full breath. At ♩ = 100 that is about 1.2 beats. For untrained singers, take about 1 s (inference) | A quick top-up breath can be shorter at a comma; a held note can be shortened to make room (vector 35, F6) |
| V3 | **Effort rises with pitch.** Higher pitch needs higher subglottal pressure, and the voice changes register near 250 to 300 Hz | About 4 Hz of pitch rise per cm H₂O of pressure (Sundberg 1992); 2 to 5 Hz per cm H₂O, threshold pressure 3 to 4 cm H₂O (Titze 1994): **secondhand**. Chest-to-head switch about 250 to 300 Hz (B3 to D4) for both sexes (Castellengo and Henrich; 19 plus 18 singers): **measured**. Untrained comfortable range, 597 non-music students: B-flat3 to G4 covers 98%, G3 to B4 84%, G-flat3 to C5 75%, E-flat3 to E-flat5 50%; self-chosen starting pitch A-flat3 to B-flat3 (Kuhn 1979): **secondhand**, and whether men's notes were written an octave up is unclear | A congregation's tessitura (where most of the notes sit) inside G3 to B4. Notes above C5 are brief and few (vector 13's D5 ceiling at a climax). The song's centre near the self-chosen pitch plus a few semitones (inference) | A choir or soloist has its own range. A peak may pass B4 when it is short, on an open vowel (V5), and reached by step |
| V4 | **The voice needs time to change pitch,** more for a rise than a fall | Minimum time for a pitch change of d semitones: 89.6 + 8.7d ms rising, 100.4 + 5.8d ms falling (Xu and Sun 2002, speech, via a 2017 PLoS ONE paper; N not seen): **secondhand** | Shortest note after a rise of d semitones ≈ 210 + 8.7d ms; after a fall ≈ 220 + 5.8d ms (adding about 120 ms to be heard on pitch, our figure). An octave rise: about 315 ms, so at ♩ = 120 (an eighth = 250 ms) the note after an octave leap up is a quarter or longer | Slides and scoops (vector 24, O4) are the bend: the voice is heard moving, by design |
| V5 | **A vowel blurs once the pitch passes its first resonance** | First resonances in speech run from about 350 to 410 Hz ("who'd") to about 700 to 830 Hz ("hard"); sopranos raise the resonance to the pitch once the pitch reaches it (Henrich, Smith and Wolfe 2011, N 22): **measured**. /e o ø/ fall to about 50% recognition at 523 Hz and to chance near 1 kHz; /i a u/ stay at about 70% or better up to 1,046 Hz (Friedrichs et al. 2017; 3 talkers, 21 listeners): **measured** | Held notes at or above C5 (523 Hz) on "ah", "ee" or "oo"; "ay" and "oh" kept below about C5 (vector 36, Y1 to Y4, with this as the reason) | Short passing notes on any vowel; men's voices meet this an octave lower only in falsetto |
| V6 | **Time spent high tires the voice** | Titze's vocal doses: a time dose and a cycle dose (pitch × time on each pitch), countable from a score; in one worked aria the singer's dynamic range shrank from 30 dB to 10 to 15 dB in the upper range: **secondhand**. No measured fatigue limit was found | Report the cycle dose Σ(f × t) above C5 per song and per verse, as a reading; any cap is a design choice | — |

## The timing of speech

| # | Mechanism | Constants and evidence | Formula | Where it bends |
|---|---|---|---|---|
| S1 | **A sung line cannot run faster than the words can be said clearly,** and song runs slower than talk | Spontaneous American English 4.96 syllables a second (SD 0.60, 192 speakers); read sentences 3.20 (SD 0.39, 190 speakers) (Jacewicz et al. 2010): **measured**. Speech's modulation spectrum peaks at 4.3 to 5.4 Hz, music's at 1 to 2 Hz, with peaks at 1 and 2 times the tempo (Ding et al., over 25 h of speech and 39 h of music, instrumental): **measured** | Syllables per beat ≤ 3.2 × 60 / T for sustained stretches (the read rate as the ceiling; vector 26's 3 a second). Typical sung density 1 to 2 syllables a beat (from the 1× and 2× tempo peaks; inference, since the music corpus is instrumental) | Patter and rap run near speech rate by design; a refrain line usually runs slower than its verse |
| S2 | **English times its stresses.** The gap from one stress to the next grows with the syllables between | Foot duration = a + b·n, a = 128 to 141 ms, b = 122 to 142 ms a syllable for full feet (Williams and Hiller 1994; 3 speakers, 2,276 syllables, read RP): **measured**. Mean foot 565 ms with 2.8 syllables (Fant): **secondhand** | The tempo at which one stressed syllable a beat sounds like speech: beat ≈ a + b·n, so about 390 ms (♩ ≈ 150) for 2-syllable feet and about 520 ms (♩ ≈ 115) for 3-syllable feet. At slower tempi the song stretches speech; stresses then need longer notes (vector 36, S rules) | Hymns stretch speech on purpose; the stretch is the solemnity |
| S3 | **Punctuation is heard as silence,** about twice as long at a full stop as at a comma | Read or prepared speech: pauses at commas 0.38 to 0.67 s, at full stops 0.81 to 1.24 s; native listeners rated a 0.6 s pause most natural (N 19 and 21) (literature table and study in Frontiers in Psychology 2022): **measured** | Rest at a comma ≈ 0.5 × T / 60 beats; at a full stop ≈ 1.0 × T / 60 beats, at least twice the comma rest. At ♩ = 100: about 1 beat and 2 beats. This is G4's starting point | Sung through when the music carries the sense across (G4 will take this up) |

## The limits of hearing and memory

| # | Mechanism | Constants and evidence | Formula | Where it bends |
|---|---|---|---|---|
| M1 | **A beat can be felt only in a window** | Synchronisation from about 100 to 125 ms (8 to 10 Hz) between onsets at the fast end to about 1,800 ms at the slow end (Repp 2006, abstract): **measured**. Spontaneous tempo reference 600 ms, measured adult values 333 to 3,160 ms (2023 systematic review): **measured**. Subjective rhythmisation limit about 1.3 to 1.8 s: **secondhand** | Beat period 125 to 1,800 ms; subdivisions per beat ≤ floor(beat period / 125 ms) (vector 37's B1 and N1 with this as the reason) | — |
| M2 | **Listeners hold about four things at once** | About 4 chunks, population range 3 to 5, individuals 2 to 6 (Cowan 2001): **measured** | At most 4 distinct motifs in a song, 3 safer; at most 4 distinct one-bar rhythm cells in a section before one returns (inference) | A trained listener chunks larger; a long song may introduce a new motif once an earlier one has become a single chunk by repetition |
| M3 | **Melody span is set by notes, not seconds** | Comparing melodies, non-musicians are near chance above about 8 notes; musicians hold up to 16 (PMC6084024): **measured**. Length in notes was the only predictor of how much of a melody people could sing back after up to 6 hearings (R² .44; Silas and Müllensiefen 2023, N 23; vector 43): **measured** | A unit of tune (cell, hook, refrain line) is at most 8 notes before something in it repeats; a refrain meant to be sung back keeps its lines short in notes, not only in seconds | Longer lines are fine when built from a repeated cell (they compress to fewer chunks) |
| M4 | **A sound's trace fades within seconds** | Auditory partial report falls to whole report within about 4 s (Darwin, via Cowan); the mismatch-negativity trace is significant up to 9 s and gone by 12 s (Sams 1993): **secondhand** | A varied repeat (an answer to a phrase, a return of the cell) is heard as a variant of its model most clearly within about 9 s of it; past 12 s it relies on learned memory, so it should be an exact or near-exact return (inference) | Long-term familiarity takes over across a song; a refrain's return after a verse works by learning, not by the trace |
| M5 | **Nearby pitches interfere with pitch memory** | With a 5 s gap, intervening tones disrupt pitch memory and spoken numbers barely do; interference peaks for tones about 2/3 of a tone (about 1.33 semitones) away (Deutsch, lab page only): **secondhand** | To keep the home note in mind across a reciting stretch, sound it or its fifth on a strong beat at least every few seconds, in the voice or the bass (inference) | — |
| M6 | **Durations are heard in a few classes** | Duration discrimination about 6 to 7% at 400 ms (Geiser and Gabrieli 2013): **measured**. Two- or three-beat subdivision (0.992) and fewer than 5 durational values (0.716) are statistical universals (Savage et al. 2015): **measured** | At most 4 note-length classes in a line, in 2:1 or 3:1 ratios; any two classes differ by far more than 7% | Expressive timing (vector 35) bends lengths by a few percent without making new classes |

## A worked example (not a target)

At 6/8 with the dotted quarter at 52, the beat is about 1,154 ms and an eighth about 385 ms:
- **M1:** the dotted quarter is inside the beat window. The eighth (385 ms) is a comfortable subdivision; a sixteenth (192 ms) is allowed, near the fast side.
- **S1:** at most about 3.7 syllables a beat, so one syllable an eighth is well inside the limit.
- **V4:** the note after an octave rise needs about 315 ms: an eighth will do, a sixteenth will not.
- **V1 and V2:** a phrase of up to about 6 to 9 s is about 5 to 8 beats. A full breath needs about 0.6 of a beat of rest, so an eighth rest or longer.
- **S3:** a comma rest of about half a beat (an eighth); a full stop of about a beat (a dotted quarter).

## Suggestions to the maintainer

- **RV44.1 Compute V1, V2, V4, S1, S3, M1 and M6 from the tempo and the notes as gates or checks,** each with its reason in the rule file, so a design can bend one by name. V1's 0.4 factor and V4's added 120 ms are ours; mark them as design numbers.
- **RV44.2 Use V3 for congregational forms:** tessitura inside G3 to B4, few and short notes above C5. Confirm Kuhn's figures from the original before fixing them.
- **RV44.3 Use M3 and M4 for the cell and its returns:** a cell of at most 8 notes; a varied return within about 9 s of its model; an exact or near-exact return after longer gaps.
- **RV44.4 Report V6's cycle dose above C5 as a reading,** not a gate, until a fatigue limit is found.
- **RV44.5 Treat S2 as the reason stresses need longer notes at slow tempi,** joining vector 36's stress rules.

## Gaps

- **Not found or not read:**
  - Titze's threshold-pressure equation and its constants.
  - Airflow figures for soft against loud singing.
  - Sundberg 1979 on pitch-change speed in singers.
  - The original Xu and Sun 2002.
  - Titze, Švec and Popolo 2003 on vocal dose.
  - Two PMC articles behind a CAPTCHA (airflow in singing; threshold pressure).
  - Huron 2001 "Tone and voice" (abstract only; one copy blocked by robots.txt).
  - London's Hearing in Time (no body text in the copy found).
  - Van Noorden's streaming boundaries (paywalled).
  - Any measured sung syllable rate or singing-against-speech comparison.
  - Primary figures for English intonation-phrase durations.
  - A measured gap threshold for group boundaries.
  - Deutsch's decay curve and N.
  - Pöppel 1997.
  - A measured link between time spent high and fatigue.
- **Disputed:** the 2 to 3 s "psychological present" is supported by poetry line lengths but rejected by White's review ("no particular duration is special"), so it is not used as a rule here.
- **Method:**
  - Every page was read through a summarising tool; check constants against the originals before any enters a rule.
  - No TheSession, Hymnary.org or McBride et al. data; Consensus not used.
  - Notes (outside the repository): `/home/claude/research_notes/Formulas from first principles/` (`voice_and_breath.md`, `speech_and_memory.md`).
