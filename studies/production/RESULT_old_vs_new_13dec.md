# Old route against the design route, the same five lyrics (13 Dec 2026)

Asked by the writer at 15:14. build_checks.py (fix 978, unchanged) read on each song's default-route record (`lyricNN.run.song.json`) and its delivered design-route record. Songs 65 and 67 have no default-route record in the repository and are not in the table. The checks tell a sound song from a damaged one; none ranks two sound songs.

| Song | PROSODY_FIT old → new | STRESS_BEAT old → new | PART_MOTION old → new | FELT_LIFT by chorus, old | new |
|---|---|---|---|---|---|
| 69 | 0.284 → 0.380 | 0.666 → 0.713 | 0.321 → 0.534 | −1.0, −0.8, −2.8 | +8.5, +8.1, +1.6 |
| 70 | 0.502 → 0.518 | 0.688 → 0.805 | 0.366 → 0.495 | −2.1, −1.8, −4.2, −2.5 | +5.8, +4.9, +5.0, +5.6 |
| 72 | 0.498 → 0.566 | 0.679 → 0.857 | 0.368 → 0.446 | +3.1, +6.6, +5.7 | +8.6, +6.9, +2.1 |
| 73 | 0.286 → 0.511 | 0.609 → 0.730 | 0.387 → 0.459 | no chorus | no chorus |
| 74 | 0.493 → 0.610 | 0.744 → 0.854 | 0.448 → 0.514 | −0.0, −0.1, +0.1 | +5.5, +4.7, +3.0 |

Also read: LINE_END_HOLD 0.383/0.536/0.660/0.659/0.784 old, 0.468/0.429/0.617/0.488/0.432 new (a net, higher is not better); SUPPORT 1.000 in both but song 70 (0.883 → 0.866); RETURN_KEPT 1.000/0.526/0.273/1.000/0.273 old, 0.000/0.789/0.727/1.000/0.727 new (song 69's design gives each chorus its own words, so the check has nothing to read).

Every one of the three fit checks rose on every song. Three of the four old songs with choruses had choruses at or below the song's level; all four new ones sit above it.

## Correction, 15 Dec 2026: the lift column re-read
Test songs' check (studies/math_checks_test_songs/FELT_LIFT_CHECK.md, A) found that FELT_LIFT as first written took a section's height as the median of its stressed notes and the level before it as the mean of all notes, so it read where a song's stresses sit as lift. The table's FELT_LIFT columns above carry that. Re-read with both taken on all sung notes (LIFT_SAME):

| Song | old | new |
|---|---|---|
| 69 | −1.0, −0.9, −1.5 | +7.9, +7.9, +2.7 |
| 70 | −1.5, −0.5, −3.1, −1.2 | +4.6, +3.8, +3.7, +4.3 |
| 72 | +4.0, +4.8, +3.9 | +8.0, +6.3, +1.9 |
| 74 | −0.1, +1.1, +1.3 | +5.3, +4.4, +1.6 |

The reading stands in kind: two of the four old songs set their choruses below the level and a third barely above; all four new ones set them above. The figures move by up to 1.4 semitones. LIFT_SAME has not been through the probes; it is a print.

## Second correction, 15 Dec 2026: the fit column re-read without its pitch term
Test songs' check (PROSODY_FIT_CHECK.md, A): PROSODY_FIT's pitch term pays a syllable for sitting high in its line, so it prefers a climbing statement line, which its own forbid 4 marks. FIT_NO_PITCH reads metre and length only. On a made-up line the two shapes (stresses falling; stresses climbing) read 0.766 and 0.935 by the first form and 0.845 each by the second.

| Song | old | new |
|---|---|---|
| 69 | 0.310 | 0.433 |
| 70 | 0.555 | 0.561 |
| 72 | 0.498 | 0.655 |
| 73 | 0.319 | 0.540 |
| 74 | 0.569 | 0.625 |

FIT_NO_PITCH has not been through the probes; it is a print. B (phrase-final lengthening is read on a stressed syllable only) is a limit of both forms: PR03 reads length as a cue of stress, and the lengthening of an unstressed last syllable is outside it.
