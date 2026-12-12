**Mantra: engine checked (TRIED.md §4: the arena's one locked pass is acoustic, `concentrated_spectrum` +0.248 on whole recordings, +0.135 with era, tempo, genre and peak held; the written arrangement fell short, `low_register_weight` +0.075, p .047, `spare_arrangement` +0.038; the producer withdrew his synthesised-spectrum idea for untrustworthy velocities and programs; Window 38's sequencer caution); goal (join the only locked pass to the notes the engine writes, so an arrangement's sound can be known from its page and written toward); mathematics first (this derivation, the code `code/t1_arrangement_spectrum.py`, the predictions and the kill rule, all fixed before any matched or locked row is read).**

# T1. From the page to the sound: the spectrum an arrangement's notes would radiate

## The claim
Much of what the arena's sound measures saw is decided by the notes before anyone records them: which registers sound, on which instruments, how long, how loud, and how many events a second. If so, the same measures read on a spectrum **computed from the written arrangement** should (a) agree with the measured recording's, and (b) carry part of its relation to lasting love. If (a) fails, the sound that passed the lock lives in the production, not the page, and the engine cannot write toward it.

## The derivation (all in the code; every constant from acoustics or hearing)
1. **Each note radiates a harmonic series.** Partial n of a note at f₀ sits at n·f₀ with level s·log₂(n) dB below the fundamental, s the family's spectral slope (bowed strings and organ about −6 dB an octave, plucked about −9, reeds −8, flute −12, clarinet's even partials 20 dB down; brass and piano brighten with force, s = −12 + 6·v). Slopes after Fletcher and Rossing (1998) and Meyer (2009), **to be checked line by line against them before the run of record**.
2. **Level from the page:** velocity and channel volume by the General MIDI curve, 40·log₁₀(v/127) dB. **A velocity-free variant**, every note at one level, is declared now as the secondary reading, because fan-made MIDI velocities are not trustworthy (the producer's warning).
3. **Time:** sustained families hold to the note's end; struck and plucked families decay (piano T60 = 15·(f/55)^−0.6 s; guitar 3 s; plucked bass 4 s; mallets 1.5 s). Drums are band-limited noise by kind (kick 40 to 120 Hz, snare body 150 to 250 Hz plus noise 1 to 8 kHz, hats 6 to 14 kHz, cymbals 3 to 16 kHz), each with its decay.
4. **The measurement chain, as Essentia's:** frames of 2048 samples at 44.1 kHz, hop 1024; 27 Bark bands on Zwicker's edges; 40 triangular mel bands; central moments over the band index; the spectral centroid on power weighted by the equal-loudness contour (Essentia filters for loudness before its centroid; A-weighting's closed form stands in, stated). Partials stop at 16 kHz for whole recordings and at 11.025 kHz for the 22 kHz previews.
5. **The arena's own reading, unchanged:** `concentrated_spectrum` is the rank-normal mean of six columns (+mel flatness dB, +Bark kurtosis, +Bark skewness, +mel crest, −mel spread, −spectral centroid), re-ranked within a set (`conc_scores`, copied from `studies/arena/candidates/sound.py`). Beside it: the low band's share (20 to 150 Hz), and **events a second** (onsets of every part merged within 30 ms).

**Check on two made-up arrangements** (no song read): a sparse low ballad (bass, two-note piano, voice, a kick a bar) against a dense bright one (four-note piano in eighths, hats in eighths, backbeat, strings, a fast synth lead). The sparse one reads more concentrated on five of the six columns (Bark kurtosis 10.5 against 0.8, skewness 1.50 against 1.08, mel crest 21.3 against 5.6, spread 3.8 against 41.9, centroid 513 against 1,706 Hz); mel flatness goes the other way (−22.8 against −9.5 dB), as the arena's sign for it asks. Low share 0.130 against 0.011; events 1.7 against 6.7 a second.

## Predictions, written now
**(a) Agreement, on matched rows** (the same record as MIDI and as Essentia numbers; whole recordings primary, previews secondary):
- **Kill: Spearman between computed and measured `concentrated_spectrum` below 0.3 on whole recordings.**
- Predicted about 0.4. By column, predicted strongest for the centroid and the low band (about 0.5), middling for Bark skewness and kurtosis (about 0.3), weakest for flatness and crest (0.1 to 0.2). Events a second against Essentia's onset rate: about 0.4. The velocity-free variant: about the same or better (velocities carry noise).
- On previews the agreement is predicted lower, since a preview is 30 to 60 s from an unknown place in the song.

**(b) Only if (a) passes: the locked half, once.** Computed `concentrated_spectrum` on the locked half's Lakh arrangements against the arena's yardstick G, with the arena's controls for tunes (year and note count):
- **Kill: inside the label-shuffle null** (95th percentile), or the wrong sign.
- Predicted **+0.05 to +0.10**, smaller than the recordings' +0.25, because only part of a record's sound is on its page.
- **Read beside the arena's `low_register_weight` (+0.075 on the same half).** If computed CONC does not exceed it, the physics adds nothing beyond register, and is said so.

## What it would give the engine, if it holds
A target the engine can write toward and read on every build: energy gathered in a few low and low-middle bands, the upper bands left open, fewer events a second. It would be a print first (fix 132), then a gate only if a kept song obeys it.

## What it cannot do
It does not model mixing, effects, recording space or the singer's timbre; the same-song test (−0.09) says lasting love follows the record and the performer, and this measures only what the page decides of the record. Lakh MIDI files are fans' transcriptions; their program choices and velocities are guesses at the record.

## For judging research
Code: `python3 -I code/t1_arrangement_spectrum.py song.mid [--preview] [--flat]` gives one row; `conc_scores(rows)` ranks a set. Needs pretty_midi, numpy, scipy. About a second a song.
