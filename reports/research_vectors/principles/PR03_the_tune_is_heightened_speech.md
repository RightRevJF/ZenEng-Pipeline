**Mantra: engine checked (Window 25 the stress template; Window 69 setting beyond the beat; Window 124 the line in time; 27.22 the key-word landing, fix 109; 27.99 fix 844 and 27.106 fix 899, Window 182, line ends); goal (a text-setting law derived from how speech marks prominence, so a setting can be known to work from the notes and words); mathematics first (this page; prediction below, before any song is read).**

# PR03. The tune is heightened speech: musical prominence follows spoken prominence

## The principle
A listener decodes sung words with the same machinery as speech, which marks the important syllable by length, pitch and position in the rhythm, lengthens the end of a phrase, and lets pitch drift down across a phrase before resetting. A setting works when the music's prominence on each syllable rises and falls with the prominence the words would have if spoken, and the line's end is lengthened as speech lengthens it.

## Formula (per line)
From the words alone:
- **s(i)** = spoken prominence of syllable i: 0 unstressed; 1 lexical stress in a function word; 2 lexical stress in a content word; 3 the **nuclear accent** (by default the last content word's stressed syllable in the intonational phrase; the design's focus word when it names one).

From the notes:
- **m(i) = z(metric weight) + z(log duration) + z(pitch, against the line's median)**, z within the line; metric weight from the metre's hierarchy (downbeat 3, mid-bar beat 2, other beats 1, off-beats 0).

Readings:
- **PROSODY_FIT = Spearman ρ(s, m)** over the line's syllables; the song's value is the mean over lines.
- **FINAL_LENGTH** = duration of the line's last stressed syllable (to its end) ÷ the median duration of the line's other stressed syllables.
- **NUCLEUS_PEAK** = 1 if the nuclear syllable carries the line's highest m.
- **DECLINE** = slope of a least-squares line through the pitches of the line's stressed syllables (semitones a syllable).

## Constants, from the listener (speech)
- Phrase-final lengthening in English: final syllables are longer by roughly a third to a half (Klatt 1976; Wightman et al. 1992). **The pass mark for FINAL_LENGTH is set from these papers' ratio, to be read before the bench runs.**
- Stressed syllables longer and higher than unstressed (Fry 1955's cues; the ratio to be read).
- Declination: pitch falls across an intonational phrase and resets at the next ('t Hart, Collier and Cohen 1990; Pierrehumbert 1979). **Only its sign is used:** DECLINE ≤ 0 in a statement line.
- Nuclear accent placement from the Nuclear Stress Rule and focus (phonology, not song corpora).

## What it forbids
1. The nuclear syllable on a weak metric position with the line's shortest duration.
2. A line's last stressed syllable shorter than the line's median stressed syllable (an end rushed past).
3. The line's prominence peak on a function word or an unstressed syllable.
4. A statement line whose stressed syllables climb to its end without a reset (a question or continuation exempt, as in speech).

## What the paper already holds, and what is new
Window 25 places stressed syllables in strong slots; 27.22 lands the key word; fixes 844 and 899 hold line ends; Window 124 found intervals shrink toward a phrase's end in German speech-like phrases (Shanahan and Huron 2011). **New:** (a) one correspondence over all three cues at once (rhythm, length, pitch) instead of separate rules built from cases; (b) prominence **levels** from phonology, including the nuclear accent, so the most important syllable is identified from the words, not from the writer's list; (c) the end-lengthening ratio and the declination sign as listener constants.

## Prediction (written now)
- **B1, P1's places:** where the writer named a word or line, the set-aside side has the lower PROSODY_FIT or fails a forbid at that line. Predicted: right on 8 or more of the readable pairs.
- **B2, probes:** T1's stress-damage copies (k5) read lower PROSODY_FIT at both strengths. **Control:** transpose a line by a whole tone (contour kept): PROSODY_FIT unchanged (pitch enters only as z within the line).
- **B3, CoCoPops (syllables and stress from CMUdict):** arousal at the nuclear syllable's bar is higher where NUCLEUS_PEAK = 1. A weak test; said now.

## Cheapest check
B2 on T1's k5 copies (already made), then B1.
