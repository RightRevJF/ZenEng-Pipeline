# The listener's constants for PR01 to PR10, read from their sources (11 Dec 2026)

**Mantra: engine checked (each principle's page); goal (every constant from listeners, none from songs); mathematics first (these values are fixed before any principle is read on a copy or a song).** Notes with quotes and URLs: `/home/claude/research_notes/Listener constants for principles/constants.md`. "Primary" = read in the source itself; "secondary" = read through another paper.

| Constant | Value now fixed | Source | Status | Used in |
|---|---|---|---|---|
| Onsets heard as one | **30 ms** | Rasch 1978 (Acustica), as reported: 10 ms begins to separate two tones, 30 ms "clearly distinct"; his ensemble asynchronies 30 to 49 ms (primary, Dutch report) | secondary for the threshold | PR01b fusion, OVER |
| Masking slopes | lower side **27 dB a band**; upper side **24 + 0.23/f(kHz) − 0.2·L dB a band** (shallower as the masker is louder) | Terhardt 1979; ITU-R BS.1387 | secondary; **the level term's sign is quoted both ways** depending on whether the slope is written as negative; the physics (upward spread grows with level) is not in doubt; primary to be read | PR01b reach |
| Precision's decline with entropy | **not yet set** | Quiroga-Martinez 2019, 2020: smaller prediction-error responses in high-entropy contexts (N 24; 26 + 24); entropies and amplitudes printed only in figures | **gap** | PR02 β |
| Phrase-final lengthening | **about 1.7** (final nucleus 240 ms against 140 ms mid-utterance) | Oller 1973, through a thesis; Klatt 1976: 40 to 100 ms longer at a boundary; Wightman 1992: confined to the last rhyme | secondary | PR03 FINAL_LENGTH reference |
| Stressed against unstressed duration | **not yet set** | none readable | **gap** | PR03 |
| Declination allowed by listeners | a later peak sounds equal when **about 1.1 semitones lower** (9.2 Hz under a 151 Hz first peak; no change over 0.56 to 1.24 s of separation) | Pierrehumbert 1979 (primary, OCR text) | primary | PR03b baseline |
| Phase correction α | **0.85** (0.84 to 0.87 for IOIs of 400 to 700 ms) | Hove, Balasubramaniam and Keller 2014 (primary); reviews: 0.2 to 0.8 | primary | PR07 |
| Period correction β | **0.1, stated, not read** | none readable | **gap** | PR07 |
| The tactus band | **500 to 1500 ms**, most salient near **600 ms**; subdivisions over 100 ms | London 2011 (primary) | primary | PR07 TACTUS |
| A large leap | **7 semitones or more** (5 or less small; the tritone ambiguous); reversal coded −1, 0, 1, 1.5, 2.5 | Schellenberg et al. 2002 (same two-factor model); 1997's fit 72.5% of variance (secondary) | primary coding; weights **gap** | PR08 L |
| The heard present | **2 to 3 s; 3 s used** | Pöppel 1997 through Wittmann 2009 | secondary | PR09 P |
| Working memory | **4 chunks** (3 to 5) | Cowan 2001 (primary) | primary | PR09 C |
| Memory decay (short tier) | buffer 15 events, 1.0 inside, 0.6 after, half-life 3.5 s | Harrison et al. 2020 (primary): fitted by hand to 23 listeners' reaction times in pure-tone sequences, not music; the floor w∞ = 0 was **fixed, not fitted** | primary | PR05b |
| Memory for melody over minutes | recognition after 5 minutes of other music **.76** (chance .50; Dowling and Bartlett 1981, N 48); an opening phrase recognised **without decay over 30 s** of the same piece (.66, .72, .72; Dowling, Tillmann and Ayers 2001, N 52) | primary | supports a high floor | PR05b w∞ |
| Language's information rate | **about 39 bits a second** | Coupé et al. 2019 (primary) | primary | PR10 R |

## What follows for the pages

- **PR01b:** unchanged, with the masking sign marked as to be confirmed in a primary source.
- **PR02:** β cannot be set from listeners until the figures' values are read. **The principle is held, not run,** until then; it is not run on corpus anchors.
- **PR03:** FINAL_LENGTH is reported against speech's 1.7, with the forbid unchanged (shorter than the line's median stressed syllable). **PR03b's baseline:** where a line has fewer than two pre-nuclear stresses, the baseline falls 1.1 semitones per stressed syllable (Pierrehumbert) instead of lying flat.
- **PR05b:** Dowling's results say melodic memory within a piece does not fall to zero and does not fade over 30 s, so the 3.5 s half-life (from pure tones) is too short for song phrases. The two w∞ values stay as fixed (0.1, 0.3) and both are reported; **the higher one is the one these results favour**, said before any reading. The prediction does not change.
- **PR07:** α = 0.85; β stays 0.1, stated; the tactus band 500 to 1500 ms.
- **PR08:** the forbid needs only the leap size (7 semitones) and the reversal's definition; the weights, unread, are not used.
- **PR09:** P 3 s, C 4.
