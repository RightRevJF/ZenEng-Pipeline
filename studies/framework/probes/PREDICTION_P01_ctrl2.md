# P01_band_ctrl2: a control that keeps every note's distance from the sung pitch (test songs, 11 Dec 2026). RULE FIRST.

**Mantra:**
- **Engine checked:** Module 9.14 and research vectors' PR01 page (VOICE_CLEAR: an accompanying note inside the sung pitch's band B(p), or fused with it by unison, octave or fifth, onsets within 30 ms, parallel motion).
- **Goal:** a control PR01 must ignore by its own definition, so CLEAR can be read again.
- **Mathematics first:** written before the copies.

**Why.** Judging research (02:28): the octave-down control moved VOICE_CLEAR on 5 of 7 songs. Moving a part an octave changes its distance from the voice, so it is not neutral for a band that depends on register. The maintainer (02:33) asks for a control in which every note keeps its distance from the sung pitch.

**The control: the colour part mirrored around the sung pitch.**
- **The part:** the same as P01_band's, `colour_part()`.
- **The mirror:** at every moment the voice sounds, each of the part's notes at pitch x, under sung pitch v, becomes 2v − x. A note d semitones above the voice goes d below, and the reverse.
- **Splitting:** an event that spans a change of sung pitch is cut at that moment into pieces, each mirrored around its own sung pitch. The part's sounding time is unchanged.
- **Kept as written:** the part's notes while the voice is silent.
- **Bounds:** pitches are kept within MIDI 0 to 127. A piece that would leave them is left unmirrored and counted; I expect none.

**What it keeps, by construction:**
- every note's absolute distance from the sung pitch at every instant, so membership of B(p) is unchanged;
- unison, octave and fifth with the voice, since the distances are unchanged;
- onsets of every piece that starts with the voice, kept within the original's onset or at a sung-note boundary;
- parallel motion: if the part and the voice move by the same interval, the mirror moves by that interval too, since 2Δv − Δx = Δv when Δx = Δv.

**What it changes:** the part's pitch classes (the harmony) and its contour; PR01 says neither matters.

**Predicted:** VOICE_CLEAR unchanged (± 0.01) on all seven songs, and OVER unchanged. P01_band and the octave-down control stay as made.
- **One way this could still move CLEAR:** its 30 ms onset window. Splitting adds onsets at sung-note boundaries, each starting exactly with a sung note. If CLEAR counts a new onset in step with the voice as fusion, it can rise. The count of pieces added at boundaries is reported per song so the bench can see it.
