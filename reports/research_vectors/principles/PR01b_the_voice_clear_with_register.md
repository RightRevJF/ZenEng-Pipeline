**Mantra: engine checked (Module 9.14; 27.42, 27.43; PR01's page; judging research's run, 11 Dec 02:28: the band probe seen 14 of 14, the octave-down control moved on 5 of 7, OVER moved on the doubling control on 54 and 55; test songs' P01_band_ctrl2, the mirror); goal (a part-writing law from hearing, with register inside it, so the accompaniment can be known to leave the voice audible); mathematics first (this page, before PR01b is read on any copy).**

# PR01b. The voice kept clear, with register in the formula

## What was wrong
PR01 treated a part above the voice and a part below it alike, and named an octave move as its neutral control. Hearing does not treat them alike, and an octave move is not neutral: a part an octave above the voice moved down an octave lands on the voice.

## Register enters three ways, all from psychoacoustics
1. **The band's width depends on absolute register** (as before): ERB-rate z(f) = 21.4 · log10(4.37 f/1000 + 1), one unit per critical band (Glasberg and Moore 1990).
2. **Masking spreads upward.** A lower sound masks higher ones over a wider range than a higher sound masks lower ones. The masking pattern falls about **27 dB per band** toward lower frequencies, and toward higher frequencies by **24 + 0.23/f(kHz) − 0.2·L dB per band**, shallower as the masker is louder (Terhardt 1979, from Zwicker's masking data).
3. **Level matters.** A soft part masks less far upward. L comes from the part's velocity: **L = 40 + 40 · vel/127 dB** (a stated mapping; the record has no calibrated level).

## Formula
For each sung note n (frequency f_v) and each accompanying note a overlapping it (frequency f_a, level L_a):
- d = z(f_v) − z(f_a) in bands (positive: the part is below the voice).
- **Reach**: the part covers the voice if it is **above** the voice and −d < 1 band (the steep side: one critical band, as PR01), or **below** the voice and d < R(L_a), with **R(L) = 27 / (24 + 0.23/f_a(kHz) − 0.2 L)** bands (the shallow side; at middle C and L = 60 dB, R ≈ 2.1 bands, about 6 to 7 semitones).
- **Fusion** as PR01: unison, octave or fifth with the voice (mod 12: 0, 7), onsets within 30 ms, parallel motion.
- **CLEAR = 1 − (sung time with any covering or fusing note) ÷ (all sung time).**

**OVER, mended:** streams = connected parts, two parts linked when 80% or more of either's onsets fall within 30 ms of the other's, **pitch distance ignored** (a doubling at any octave fuses with its source). A doubling links only to its source, so it cannot join two streams that were apart. OVER = the share of sung time with more than three streams.

## The neutral controls under this form
- **N1, exact: re-pitch any accompaniment note that sounds only while the voice is silent** (an octave up or down). CLEAR reads only sung time, so it cannot move. Use it to check the code.
- **N2, the main control: transpose the whole song, voice and band together, by one semitone up and one down.** Every signed distance in semitones is kept; distances in bands change by under about 3%, so a note's status flips only within 3% of an edge. **Predicted |ΔCLEAR| ≤ 0.02** on every song.
- **Not neutral, and so a probe with a direction: test songs' mirror (ctrl2).** It keeps every distance but turns parts below the voice into parts above it, and the reverse. **Predicted:** where the colour part sits mostly below the voice, CLEAR **rises** under the mirror; where mostly above, it **falls**. The share below the voice is to be read from the original before the mirror is scored, and the direction written then.
- **Not neutral: the octave move** (it changes distance and can make unisons).

## What it forbids
A part within the reach of the sung pitch during sung notes (farther below the voice than above, more so when loud); undeclared parallel perfects with the voice; a fourth stream.

## Prediction (written now)
- **B2:** P01_band (a colour part moved into the band) lowers CLEAR on 7 of 7 at both strengths; N1 unchanged on 7 of 7; N2 within ±0.02 on 7 of 7; the mirror moves in the written direction on 6 or more of 7.
- **B4 is not a test of this law:** fuller arrangements cover more, and the rated songs differ in production. Said before reading.
