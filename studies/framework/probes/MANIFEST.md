# Probes by principle: manifest

Rule and predictions: `PREDICTION.md` (committed before any copy). Made by `probes.py`; gzipped JSON, `json.load(gzip.open(f))`; seeds md5(song|probe|strength), so a rerun writes the same bytes. ✓ made · ✗ not made (see notes). PR03's damage is T1's k5 copies in `../degraded/<song>/`.

| song | P01_band s1 | P01_band s2 | P01_band_ctrl s1 | P01_band_ctrl2 s1 | P01_fourth s1 | P01_fourth s2 | P01_fourth_ctrl s1 | P02_plain s1 | P02_chromatic s1 | P02_ctrl_transpose s1 | P03_ctrl s1 | P04_deceptive s1 | P04_deceptive s2 | P04_ctrl s1 | P05_repeat s1 | P05_repeat s2 | P05_shuffle s1 | P05_shuffle s2 | P05_tempo_ctrl s1 | P01b_N1 s1 | P01b_N2_up s1 | P01b_N2_down s1 | P06_refrain_low s1 | P07_line_late s1 | P07_synco_ctrl s1 | P08_leap_continued s1 | P08_step_ctrl s1 | P09_groups_fused s1 | P09_ctrl s1 | P10_double s1 | P10_slow_ctrl s1 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| song52 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ | ✓ | ✓ | ✗ | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| song54 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ | ✓ | ✗ | ✓ | ✓ | ✓ | ✓ |
| song55 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| song70 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ | ✓ | ✓ | ✗ | ✗ | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| song76 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ | ✗ | ✓ | ✓ | ✗ | ✗ | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ | ✓ | ✓ | ✓ | ✗ | ✓ | ✓ | ✓ | ✓ |
| gardener_V3 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ | ✓ | ✗ | ✓ | ✓ | ✓ | ✓ |
| gardener_original | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

## Every copy

| song | principle | probe | s | made | notes |
|---|---|---|---|---|---|
| song52 | PR01 | P01_band | 1 | yes | part 'piano': 31 events moved by octaves toward the sung pitch in 5 section(s) |
| song52 | PR01 | P01_band | 2 | yes | part 'piano': 64 events moved by octaves toward the sung pitch in 11 section(s) |
| song52 | PR01 | P01_band_ctrl | 1 | yes | part 'piano' an octave down |
| song52 | PR01 | P01_band_ctrl2 | 1 | yes | part 'piano': 244 piece(s) mirrored around the sung pitch; 188 cut(s) where the sung pitch changes; 0 left (out of range); PR01b direction, written from the original before scoring: share of 'piano' below the voice 0.95: CLEAR rises |
| song52 | PR01 | P01_fourth | 1 | yes | a new part of 120 notes, dotted-eighth pulses offset a sixteenth, in 5 section(s) |
| song52 | PR01 | P01_fourth | 2 | yes | a new part of 252 notes, dotted-eighth pulses offset a sixteenth, in 11 section(s) |
| song52 | PR01 | P01_fourth_ctrl | 1 | yes | an octave doubling of 'piano' |
| song52 | PR02 | P02_plain | 1 | yes | bar 62: Gmaj7 replaced by Bb (bVI), 9 accompaniment notes moved |
| song52 | PR02 | P02_chromatic | 1 | no | no two bars in a row outside the key: no chromatic stretch |
| song52 | PR02 PR05 | P02_ctrl_transpose | 1 | yes | the whole song up 2 semitones (voice, harmony voices, parts, bass, chords, key); records whose key comes from outside (the Gardener) carry probe_transposed_by: 2; read them in E minor turning to E major |
| song52 | PR03 | P03_ctrl | 1 | yes | the first line of 8 section(s) up a whole tone |
| song52 | PR04 | P04_deceptive | 1 | no | no section ends V to I |
| song52 | PR04 | P04_deceptive | 2 | no | no section ends V to I |
| song52 | PR04 | P04_ctrl | 1 | yes | 1 events of three or more notes revoiced inside the octave above their lowest note |
| song52 | PR05 | P05_repeat | 1 | yes | bars 1 to 16 repeated over bars 43 to 84 (voice, harmony voices cut there, parts, bass, chords) |
| song52 | PR05 | P05_repeat | 2 | yes | bars 1 to 16 repeated over bars 17 to 84 (voice, harmony voices cut there, parts, bass, chords) |
| song52 | PR05 | P05_shuffle | 1 | yes | pitches shuffled within 36 bar(s) |
| song52 | PR05 | P05_shuffle | 2 | yes | pitches shuffled within 72 bar(s) |
| song52 | PR05 | P05_tempo_ctrl | 1 | yes | qbpm raised 10% |
| song52 | PR01b | P01b_N1 | 1 | yes | 114 accompaniment events heard only in the voice's silences re-pitched an octave |
| song52 | PR01b | P01b_N2_up | 1 | yes | the whole song up 1 semitone (voice, harmony voices, parts, bass, chords, key) |
| song52 | PR01b | P01b_N2_down | 1 | yes | the whole song down 1 semitone (voice, harmony voices, parts, bass, chords, key) |
| song52 | PR06 | P06_refrain_low | 1 | yes | Chorus 2 (refrain 2 of 3): 57 sung notes down 3 semitones |
| song52 | PR07 | P07_line_late | 1 | yes | the first line of the first refrain: Chorus 1, line 0 (11 notes, from tick 429); every onset 3 ticks late |
| song52 | PR07 | P07_synco_ctrl | 1 | no | the first line of the first refrain: Chorus 1, line 0 (11 notes, from tick 426); 0 stressed on-beat notes anticipated an eighth; 3 skipped (no room) |
| song52 | PR08 | P08_leap_continued | 1 | yes | Verse 1, line 2 (13 notes, from tick 282): 1 note(s) after a leap turned to continue it |
| song52 | PR08 | P08_step_ctrl | 1 | yes | Verse 1, line 2 (13 notes, from tick 282): the step after note 2 reversed |
| song52 | PR09 | P09_groups_fused | 1 | yes | the first line of 6 notes with a rest inside: Chorus 1, line 4 (6 notes, from tick 726); rests removed, lengths evened |
| song52 | PR09 | P09_ctrl | 1 | yes | the first line of 6 notes with a rest inside: Chorus 1, line 4 (6 notes, from tick 726) up a whole tone |
| song52 | PR10 | P10_double | 1 | yes | the first line of the first refrain: Chorus 1, line 0 (11 notes, from tick 426) at twice the speed |
| song52 | PR10 | P10_slow_ctrl | 1 | yes | the first line of the first refrain: Chorus 1, line 0 (11 notes, from tick 426) 10% slower |
| song54 | PR01 | P01_band | 1 | yes | part 'acoustic': 291 events moved by octaves toward the sung pitch in 6 section(s) |
| song54 | PR01 | P01_band | 2 | yes | part 'acoustic': 485 events moved by octaves toward the sung pitch in 12 section(s) |
| song54 | PR01 | P01_band_ctrl | 1 | yes | part 'acoustic' an octave down |
| song54 | PR01 | P01_band_ctrl2 | 1 | yes | part 'acoustic': 595 piece(s) mirrored around the sung pitch; 121 cut(s) where the sung pitch changes; 0 left (out of range); PR01b direction, written from the original before scoring: share of 'acoustic' below the voice 0.393: CLEAR falls |
| song54 | PR01 | P01_fourth | 1 | yes | a new part of 330 notes, dotted-eighth pulses offset a sixteenth, in 6 section(s) |
| song54 | PR01 | P01_fourth | 2 | yes | a new part of 630 notes, dotted-eighth pulses offset a sixteenth, in 12 section(s) |
| song54 | PR01 | P01_fourth_ctrl | 1 | yes | an octave doubling of 'acoustic' |
| song54 | PR02 | P02_plain | 1 | yes | bar 5: G replaced by Eb (bVI), 10 accompaniment notes moved |
| song54 | PR02 | P02_chromatic | 1 | no | no two bars in a row outside the key: no chromatic stretch |
| song54 | PR02 PR05 | P02_ctrl_transpose | 1 | yes | the whole song up 2 semitones (voice, harmony voices, parts, bass, chords, key); records whose key comes from outside (the Gardener) carry probe_transposed_by: 2; read them in E minor turning to E major |
| song54 | PR03 | P03_ctrl | 1 | yes | the first line of 9 section(s) up a whole tone |
| song54 | PR04 | P04_deceptive | 1 | yes | bar 4: G to Em |
| song54 | PR04 | P04_deceptive | 2 | yes | bar 4: G to Em |
| song54 | PR04 | P04_ctrl | 1 | yes | 203 events of three or more notes revoiced inside the octave above their lowest note |
| song54 | PR05 | P05_repeat | 1 | yes | bars 1 to 16 repeated over bars 64 to 126 (voice, harmony voices cut there, parts, bass, chords) |
| song54 | PR05 | P05_repeat | 2 | yes | bars 1 to 16 repeated over bars 17 to 126 (voice, harmony voices cut there, parts, bass, chords) |
| song54 | PR05 | P05_shuffle | 1 | yes | pitches shuffled within 54 bar(s) |
| song54 | PR05 | P05_shuffle | 2 | yes | pitches shuffled within 88 bar(s) |
| song54 | PR05 | P05_tempo_ctrl | 1 | yes | qbpm raised 10% |
| song54 | PR01b | P01b_N1 | 1 | yes | 846 accompaniment events heard only in the voice's silences re-pitched an octave |
| song54 | PR01b | P01b_N2_up | 1 | yes | the whole song up 1 semitone (voice, harmony voices, parts, bass, chords, key) |
| song54 | PR01b | P01b_N2_down | 1 | yes | the whole song down 1 semitone (voice, harmony voices, parts, bass, chords, key) |
| song54 | PR06 | P06_refrain_low | 1 | yes | Chorus 3 (refrain 3 of 4): 75 sung notes down 3 semitones |
| song54 | PR07 | P07_line_late | 1 | yes | the first line of the first refrain: Chorus 1, line 0 (4 notes, from tick 981); every onset 3 ticks late |
| song54 | PR07 | P07_synco_ctrl | 1 | no | the first line of the first refrain: Chorus 1, line 0 (4 notes, from tick 978); 0 stressed on-beat notes anticipated an eighth; 1 skipped (no room) |
| song54 | PR08 | P08_leap_continued | 1 | yes | Verse 4, line 4 (10 notes, from tick 4794): 1 note(s) after a leap turned to continue it |
| song54 | PR08 | P08_step_ctrl | 1 | no | Verse 4, line 4 (10 notes, from tick 4794): no step after a step away from a leap |
| song54 | PR09 | P09_groups_fused | 1 | yes | the first line of 6 notes (none has a rest inside): Verse 1, line 0 (9 notes, from tick 210); rests removed, lengths evened |
| song54 | PR09 | P09_ctrl | 1 | yes | the first line of 6 notes (none has a rest inside): Verse 1, line 0 (9 notes, from tick 210) up a whole tone |
| song54 | PR10 | P10_double | 1 | yes | the first line of the first refrain: Chorus 1, line 0 (4 notes, from tick 978) at twice the speed |
| song54 | PR10 | P10_slow_ctrl | 1 | yes | the first line of the first refrain: Chorus 1, line 0 (4 notes, from tick 978) 10% slower |
| song55 | PR01 | P01_band | 1 | yes | part 'acoustic': 227 events moved by octaves toward the sung pitch in 5 section(s) |
| song55 | PR01 | P01_band | 2 | yes | part 'acoustic': 375 events moved by octaves toward the sung pitch in 10 section(s) |
| song55 | PR01 | P01_band_ctrl | 1 | yes | part 'acoustic' an octave down |
| song55 | PR01 | P01_band_ctrl2 | 1 | yes | part 'acoustic': 487 piece(s) mirrored around the sung pitch; 114 cut(s) where the sung pitch changes; 0 left (out of range); PR01b direction, written from the original before scoring: share of 'acoustic' below the voice 0.329: CLEAR falls |
| song55 | PR01 | P01_fourth | 1 | yes | a new part of 260 notes, dotted-eighth pulses offset a sixteenth, in 5 section(s) |
| song55 | PR01 | P01_fourth | 2 | yes | a new part of 510 notes, dotted-eighth pulses offset a sixteenth, in 10 section(s) |
| song55 | PR01 | P01_fourth_ctrl | 1 | yes | an octave doubling of 'acoustic' |
| song55 | PR02 | P02_plain | 1 | yes | bar 5: A replaced by F (bVI), 11 accompaniment notes moved |
| song55 | PR02 | P02_chromatic | 1 | no | no two bars in a row outside the key: no chromatic stretch |
| song55 | PR02 PR05 | P02_ctrl_transpose | 1 | yes | the whole song up 2 semitones (voice, harmony voices, parts, bass, chords, key); records whose key comes from outside (the Gardener) carry probe_transposed_by: 2; read them in E minor turning to E major |
| song55 | PR03 | P03_ctrl | 1 | yes | the first line of 7 section(s) up a whole tone |
| song55 | PR04 | P04_deceptive | 1 | yes | bar 4: A to Gbm |
| song55 | PR04 | P04_deceptive | 2 | yes | bar 4: A to Gbm |
| song55 | PR04 | P04_ctrl | 1 | yes | 210 events of three or more notes revoiced inside the octave above their lowest note |
| song55 | PR05 | P05_repeat | 1 | yes | bars 1 to 16 repeated over bars 52 to 102 (voice, harmony voices cut there, parts, bass, chords) |
| song55 | PR05 | P05_repeat | 2 | yes | bars 1 to 16 repeated over bars 17 to 102 (voice, harmony voices cut there, parts, bass, chords) |
| song55 | PR05 | P05_shuffle | 1 | yes | pitches shuffled within 41 bar(s) |
| song55 | PR05 | P05_shuffle | 2 | yes | pitches shuffled within 70 bar(s) |
| song55 | PR05 | P05_tempo_ctrl | 1 | yes | qbpm raised 10% |
| song55 | PR01b | P01b_N1 | 1 | yes | 590 accompaniment events heard only in the voice's silences re-pitched an octave |
| song55 | PR01b | P01b_N2_up | 1 | yes | the whole song up 1 semitone (voice, harmony voices, parts, bass, chords, key) |
| song55 | PR01b | P01b_N2_down | 1 | yes | the whole song down 1 semitone (voice, harmony voices, parts, bass, chords, key) |
| song55 | PR06 | P06_refrain_low | 1 | yes | Chorus 2 (refrain 2 of 3): 69 sung notes down 3 semitones |
| song55 | PR07 | P07_line_late | 1 | yes | the first line of the first refrain: Chorus 1, line 0 (4 notes, from tick 975); every onset 3 ticks late |
| song55 | PR07 | P07_synco_ctrl | 1 | yes | the first line of the first refrain: Chorus 1, line 0 (4 notes, from tick 972); 1 stressed on-beat notes anticipated an eighth; 1 skipped (no room) |
| song55 | PR08 | P08_leap_continued | 1 | yes | Verse 1, line 7 (9 notes, from tick 855): 1 note(s) after a leap turned to continue it |
| song55 | PR08 | P08_step_ctrl | 1 | yes | Verse 1, line 7 (9 notes, from tick 855): the step after note 2 reversed |
| song55 | PR09 | P09_groups_fused | 1 | yes | the first line of 6 notes (none has a rest inside): Verse 1, line 0 (8 notes, from tick 192); rests removed, lengths evened |
| song55 | PR09 | P09_ctrl | 1 | yes | the first line of 6 notes (none has a rest inside): Verse 1, line 0 (8 notes, from tick 192) up a whole tone |
| song55 | PR10 | P10_double | 1 | yes | the first line of the first refrain: Chorus 1, line 0 (4 notes, from tick 972) at twice the speed |
| song55 | PR10 | P10_slow_ctrl | 1 | yes | the first line of the first refrain: Chorus 1, line 0 (4 notes, from tick 972) 10% slower |
| song70 | PR01 | P01_band | 1 | yes | part 'chords': 267 events moved by octaves toward the sung pitch in 6 section(s) |
| song70 | PR01 | P01_band | 2 | yes | part 'chords': 412 events moved by octaves toward the sung pitch in 13 section(s) |
| song70 | PR01 | P01_band_ctrl | 1 | yes | part 'chords' an octave down |
| song70 | PR01 | P01_band_ctrl2 | 1 | yes | part 'chords': 459 piece(s) mirrored around the sung pitch; 73 cut(s) where the sung pitch changes; 0 left (out of range); PR01b direction, written from the original before scoring: share of 'chords' below the voice 1.0: CLEAR rises |
| song70 | PR01 | P01_fourth | 1 | yes | a new part of 306 notes, dotted-eighth pulses offset a sixteenth, in 6 section(s) |
| song70 | PR01 | P01_fourth | 2 | yes | a new part of 504 notes, dotted-eighth pulses offset a sixteenth, in 13 section(s) |
| song70 | PR01 | P01_fourth_ctrl | 1 | yes | an octave doubling of 'chords' |
| song70 | PR02 | P02_plain | 1 | yes | bar 16: G replaced by Ab (bVI), 9 accompaniment notes moved |
| song70 | PR02 | P02_chromatic | 1 | no | no two bars in a row outside the key: no chromatic stretch |
| song70 | PR02 PR05 | P02_ctrl_transpose | 1 | yes | the whole song up 2 semitones (voice, harmony voices, parts, bass, chords, key); records whose key comes from outside (the Gardener) carry probe_transposed_by: 2; read them in E minor turning to E major |
| song70 | PR03 | P03_ctrl | 1 | yes | the first line of 9 section(s) up a whole tone |
| song70 | PR04 | P04_deceptive | 1 | no | no section ends V to I |
| song70 | PR04 | P04_deceptive | 2 | no | no section ends V to I |
| song70 | PR04 | P04_ctrl | 1 | no | 0 events of three or more notes revoiced inside the octave above their lowest note |
| song70 | PR05 | P05_repeat | 1 | yes | bars 1 to 16 repeated over bars 85 to 168 (voice, harmony voices cut there, parts, bass, chords) |
| song70 | PR05 | P05_repeat | 2 | yes | bars 1 to 16 repeated over bars 17 to 168 (voice, harmony voices cut there, parts, bass, chords) |
| song70 | PR05 | P05_shuffle | 1 | yes | pitches shuffled within 68 bar(s) |
| song70 | PR05 | P05_shuffle | 2 | yes | pitches shuffled within 116 bar(s) |
| song70 | PR05 | P05_tempo_ctrl | 1 | yes | bpm raised 10% |
| song70 | PR01b | P01b_N1 | 1 | yes | 537 accompaniment events heard only in the voice's silences re-pitched an octave |
| song70 | PR01b | P01b_N2_up | 1 | yes | the whole song up 1 semitone (voice, harmony voices, parts, bass, chords, key) |
| song70 | PR01b | P01b_N2_down | 1 | yes | the whole song down 1 semitone (voice, harmony voices, parts, bass, chords, key) |
| song70 | PR06 | P06_refrain_low | 1 | yes | Chorus 3 (refrain 3 of 4): 53 sung notes down 3 semitones |
| song70 | PR07 | P07_line_late | 1 | yes | the first line of the first refrain: Chorus 1, line 0 (10 notes, from tick 1287); every onset 3 ticks late |
| song70 | PR07 | P07_synco_ctrl | 1 | yes | the first line of the first refrain: Chorus 1, line 0 (10 notes, from tick 1284); 2 stressed on-beat notes anticipated an eighth; 1 skipped (no room) |
| song70 | PR08 | P08_leap_continued | 1 | yes | Verse 1, line 4 (7 notes, from tick 720): 1 note(s) after a leap turned to continue it |
| song70 | PR08 | P08_step_ctrl | 1 | yes | Verse 1, line 4 (7 notes, from tick 720): the step after note 2 reversed |
| song70 | PR09 | P09_groups_fused | 1 | yes | the first line of 6 notes (none has a rest inside): Verse 1, line 0 (7 notes, from tick 432); rests removed, lengths evened |
| song70 | PR09 | P09_ctrl | 1 | yes | the first line of 6 notes (none has a rest inside): Verse 1, line 0 (7 notes, from tick 432) up a whole tone |
| song70 | PR10 | P10_double | 1 | yes | the first line of the first refrain: Chorus 1, line 0 (10 notes, from tick 1284) at twice the speed |
| song70 | PR10 | P10_slow_ctrl | 1 | yes | the first line of the first refrain: Chorus 1, line 0 (10 notes, from tick 1284) 10% slower |
| song76 | PR01 | P01_band | 1 | yes | part 'chords': 67 events moved by octaves toward the sung pitch in 4 section(s) |
| song76 | PR01 | P01_band | 2 | yes | part 'chords': 133 events moved by octaves toward the sung pitch in 8 section(s) |
| song76 | PR01 | P01_band_ctrl | 1 | yes | part 'chords' an octave down |
| song76 | PR01 | P01_band_ctrl2 | 1 | yes | part 'chords': 355 piece(s) mirrored around the sung pitch; 210 cut(s) where the sung pitch changes; 0 left (out of range); PR01b direction, written from the original before scoring: share of 'chords' below the voice 0.954: CLEAR rises |
| song76 | PR01 | P01_fourth | 1 | yes | a new part of 168 notes, dotted-eighth pulses offset a sixteenth, in 4 section(s) |
| song76 | PR01 | P01_fourth | 2 | yes | a new part of 330 notes, dotted-eighth pulses offset a sixteenth, in 8 section(s) |
| song76 | PR01 | P01_fourth_ctrl | 1 | yes | an octave doubling of 'chords' |
| song76 | PR02 | P02_plain | 1 | no | no plain V to I cadence |
| song76 | PR02 | P02_chromatic | 1 | no | no two bars in a row outside the key: no chromatic stretch |
| song76 | PR02 PR05 | P02_ctrl_transpose | 1 | yes | the whole song up 2 semitones (voice, harmony voices, parts, bass, chords, key); records whose key comes from outside (the Gardener) carry probe_transposed_by: 2; read them in E minor turning to E major |
| song76 | PR03 | P03_ctrl | 1 | yes | the first line of 6 section(s) up a whole tone |
| song76 | PR04 | P04_deceptive | 1 | no | no section ends V to I |
| song76 | PR04 | P04_deceptive | 2 | no | no section ends V to I |
| song76 | PR04 | P04_ctrl | 1 | no | 0 events of three or more notes revoiced inside the octave above their lowest note |
| song76 | PR05 | P05_repeat | 1 | yes | bars 1 to 16 repeated over bars 56 to 110 (voice, harmony voices cut there, parts, bass, chords) |
| song76 | PR05 | P05_repeat | 2 | yes | bars 1 to 16 repeated over bars 17 to 110 (voice, harmony voices cut there, parts, bass, chords) |
| song76 | PR05 | P05_shuffle | 1 | yes | pitches shuffled within 42 bar(s) |
| song76 | PR05 | P05_shuffle | 2 | yes | pitches shuffled within 90 bar(s) |
| song76 | PR05 | P05_tempo_ctrl | 1 | yes | bpm raised 10% |
| song76 | PR01b | P01b_N1 | 1 | yes | 83 accompaniment events heard only in the voice's silences re-pitched an octave |
| song76 | PR01b | P01b_N2_up | 1 | yes | the whole song up 1 semitone (voice, harmony voices, parts, bass, chords, key) |
| song76 | PR01b | P01b_N2_down | 1 | yes | the whole song down 1 semitone (voice, harmony voices, parts, bass, chords, key) |
| song76 | PR06 | P06_refrain_low | 1 | no | 0 refrain(s): no middle refrain |
| song76 | PR07 | P07_line_late | 1 | yes | the first sung line (no refrain): Verse 1, line 0 (7 notes, from tick 219); every onset 3 ticks late |
| song76 | PR07 | P07_synco_ctrl | 1 | yes | the first sung line (no refrain): Verse 1, line 0 (7 notes, from tick 210); 1 stressed on-beat notes anticipated an eighth; 2 skipped (no room) |
| song76 | PR08 | P08_leap_continued | 1 | yes | Verse 1, line 7 (7 notes, from tick 720): 2 note(s) after a leap turned to continue it |
| song76 | PR08 | P08_step_ctrl | 1 | no | Verse 1, line 7 (7 notes, from tick 720): no step after a step away from a leap |
| song76 | PR09 | P09_groups_fused | 1 | yes | the first line of 6 notes (none has a rest inside): Verse 1, line 0 (7 notes, from tick 216); rests removed, lengths evened |
| song76 | PR09 | P09_ctrl | 1 | yes | the first line of 6 notes (none has a rest inside): Verse 1, line 0 (7 notes, from tick 216) up a whole tone |
| song76 | PR10 | P10_double | 1 | yes | the first sung line (no refrain): Verse 1, line 0 (7 notes, from tick 216) at twice the speed |
| song76 | PR10 | P10_slow_ctrl | 1 | yes | the first sung line (no refrain): Verse 1, line 0 (7 notes, from tick 216) 10% slower |
| gardener_V3 | PR01 | P01_band | 1 | yes | part 'strings': 17 events moved by octaves toward the sung pitch in 5 section(s) |
| gardener_V3 | PR01 | P01_band | 2 | yes | part 'strings': 32 events moved by octaves toward the sung pitch in 11 section(s) |
| gardener_V3 | PR01 | P01_band_ctrl | 1 | yes | part 'strings' an octave down |
| gardener_V3 | PR01 | P01_band_ctrl2 | 1 | yes | part 'strings': 151 piece(s) mirrored around the sung pitch; 129 cut(s) where the sung pitch changes; 0 left (out of range); PR01b direction, written from the original before scoring: share of 'strings' below the voice 0.948: CLEAR rises |
| gardener_V3 | PR01 | P01_fourth | 1 | yes | a new part of 126 notes, dotted-eighth pulses offset a sixteenth, in 5 section(s) |
| gardener_V3 | PR01 | P01_fourth | 2 | yes | a new part of 246 notes, dotted-eighth pulses offset a sixteenth, in 11 section(s) |
| gardener_V3 | PR01 | P01_fourth_ctrl | 1 | yes | an octave doubling of 'strings' |
| gardener_V3 | PR02 | P02_plain | 1 | no | bVI (Bb) is inside the key here (a minor key): no out-of-key chord by this rule |
| gardener_V3 | PR02 | P02_chromatic | 1 | no | no two bars in a row outside the key: no chromatic stretch |
| gardener_V3 | PR02 PR05 | P02_ctrl_transpose | 1 | yes | the whole song up 2 semitones (voice, harmony voices, parts, bass, chords, key); the Gardener's key comes from outside the record: read the copy with its tonic moved by probe_transposed_by; records whose key comes from outside (the Gardener) carry probe_transposed_by: 2; read them in E minor turning to E major |
| gardener_V3 | PR03 | P03_ctrl | 1 | yes | the first line of 8 section(s) up a whole tone |
| gardener_V3 | PR04 | P04_deceptive | 1 | yes | bar 78: D to Bm |
| gardener_V3 | PR04 | P04_deceptive | 2 | yes | bar 78: D to Bm |
| gardener_V3 | PR04 | P04_ctrl | 1 | yes | 14 events of three or more notes revoiced inside the octave above their lowest note |
| gardener_V3 | PR05 | P05_repeat | 1 | yes | bars 1 to 16 repeated over bars 42 to 82 (voice, harmony voices cut there, parts, bass, chords) |
| gardener_V3 | PR05 | P05_repeat | 2 | yes | bars 1 to 16 repeated over bars 17 to 82 (voice, harmony voices cut there, parts, bass, chords) |
| gardener_V3 | PR05 | P05_shuffle | 1 | yes | pitches shuffled within 33 bar(s) |
| gardener_V3 | PR05 | P05_shuffle | 2 | yes | pitches shuffled within 58 bar(s) |
| gardener_V3 | PR05 | P05_tempo_ctrl | 1 | yes | every tempo mark raised 10% |
| gardener_V3 | PR01b | P01b_N1 | 1 | yes | 128 accompaniment events heard only in the voice's silences re-pitched an octave |
| gardener_V3 | PR01b | P01b_N2_up | 1 | yes | the whole song up 1 semitone (voice, harmony voices, parts, bass, chords, key); the Gardener's key comes from outside the record: read the copy with its tonic moved by probe_transposed_by |
| gardener_V3 | PR01b | P01b_N2_down | 1 | yes | the whole song down 1 semitone (voice, harmony voices, parts, bass, chords, key); the Gardener's key comes from outside the record: read the copy with its tonic moved by probe_transposed_by |
| gardener_V3 | PR06 | P06_refrain_low | 1 | yes | Refrain 2 (refrain 2 of 3): 28 sung notes down 3 semitones |
| gardener_V3 | PR07 | P07_line_late | 1 | yes | the first line of the first refrain: Refrain 1, line 0 (8 notes, from tick 429); every onset 3 ticks late |
| gardener_V3 | PR07 | P07_synco_ctrl | 1 | no | the first line of the first refrain: Refrain 1, line 0 (8 notes, from tick 426); 0 stressed on-beat notes anticipated an eighth; 2 skipped (no room) |
| gardener_V3 | PR08 | P08_leap_continued | 1 | yes | Verse 4, line 1 (8 notes, from tick 2160): 1 note(s) after a leap turned to continue it |
| gardener_V3 | PR08 | P08_step_ctrl | 1 | no | Verse 4, line 1 (8 notes, from tick 2160): no step after a step away from a leap |
| gardener_V3 | PR09 | P09_groups_fused | 1 | yes | the first line of 6 notes with a rest inside: Verse 1, line 0 (9 notes, from tick 132); rests removed, lengths evened |
| gardener_V3 | PR09 | P09_ctrl | 1 | yes | the first line of 6 notes with a rest inside: Verse 1, line 0 (9 notes, from tick 132) up a whole tone |
| gardener_V3 | PR10 | P10_double | 1 | yes | the first line of the first refrain: Refrain 1, line 0 (8 notes, from tick 426) at twice the speed |
| gardener_V3 | PR10 | P10_slow_ctrl | 1 | yes | the first line of the first refrain: Refrain 1, line 0 (8 notes, from tick 426) 10% slower |
| gardener_original | PR01 | P01_band | 1 | yes | part 'strings': 18 events moved by octaves toward the sung pitch in 5 section(s) |
| gardener_original | PR01 | P01_band | 2 | yes | part 'strings': 39 events moved by octaves toward the sung pitch in 11 section(s) |
| gardener_original | PR01 | P01_band_ctrl | 1 | yes | part 'strings' an octave down |
| gardener_original | PR01 | P01_band_ctrl2 | 1 | yes | part 'strings': 145 piece(s) mirrored around the sung pitch; 137 cut(s) where the sung pitch changes; 0 left (out of range); PR01b direction, written from the original before scoring: share of 'strings' below the voice 0.967: CLEAR rises |
| gardener_original | PR01 | P01_fourth | 1 | yes | a new part of 126 notes, dotted-eighth pulses offset a sixteenth, in 5 section(s) |
| gardener_original | PR01 | P01_fourth | 2 | yes | a new part of 246 notes, dotted-eighth pulses offset a sixteenth, in 11 section(s) |
| gardener_original | PR01 | P01_fourth_ctrl | 1 | yes | an octave doubling of 'strings' |
| gardener_original | PR02 | P02_plain | 1 | no | bVI (Bb) is inside the key here (a minor key): no out-of-key chord by this rule |
| gardener_original | PR02 | P02_chromatic | 1 | no | no two bars in a row outside the key: no chromatic stretch |
| gardener_original | PR02 PR05 | P02_ctrl_transpose | 1 | yes | the whole song up 2 semitones (voice, harmony voices, parts, bass, chords, key); the Gardener's key comes from outside the record: read the copy with its tonic moved by probe_transposed_by; records whose key comes from outside (the Gardener) carry probe_transposed_by: 2; read them in E minor turning to E major |
| gardener_original | PR03 | P03_ctrl | 1 | yes | the first line of 8 section(s) up a whole tone |
| gardener_original | PR04 | P04_deceptive | 1 | yes | bar 78: D to Bm |
| gardener_original | PR04 | P04_deceptive | 2 | yes | bar 78: D to Bm |
| gardener_original | PR04 | P04_ctrl | 1 | yes | 14 events of three or more notes revoiced inside the octave above their lowest note |
| gardener_original | PR05 | P05_repeat | 1 | yes | bars 1 to 16 repeated over bars 42 to 82 (voice, harmony voices cut there, parts, bass, chords) |
| gardener_original | PR05 | P05_repeat | 2 | yes | bars 1 to 16 repeated over bars 17 to 82 (voice, harmony voices cut there, parts, bass, chords) |
| gardener_original | PR05 | P05_shuffle | 1 | yes | pitches shuffled within 33 bar(s) |
| gardener_original | PR05 | P05_shuffle | 2 | yes | pitches shuffled within 58 bar(s) |
| gardener_original | PR05 | P05_tempo_ctrl | 1 | yes | every tempo mark raised 10% |
| gardener_original | PR01b | P01b_N1 | 1 | yes | 139 accompaniment events heard only in the voice's silences re-pitched an octave |
| gardener_original | PR01b | P01b_N2_up | 1 | yes | the whole song up 1 semitone (voice, harmony voices, parts, bass, chords, key); the Gardener's key comes from outside the record: read the copy with its tonic moved by probe_transposed_by |
| gardener_original | PR01b | P01b_N2_down | 1 | yes | the whole song down 1 semitone (voice, harmony voices, parts, bass, chords, key); the Gardener's key comes from outside the record: read the copy with its tonic moved by probe_transposed_by |
| gardener_original | PR06 | P06_refrain_low | 1 | yes | Refrain 2 (refrain 2 of 3): 28 sung notes down 3 semitones |
| gardener_original | PR07 | P07_line_late | 1 | yes | the first line of the first refrain: Refrain 1, line 0 (8 notes, from tick 429); every onset 3 ticks late |
| gardener_original | PR07 | P07_synco_ctrl | 1 | no | the first line of the first refrain: Refrain 1, line 0 (8 notes, from tick 426); 0 stressed on-beat notes anticipated an eighth; 2 skipped (no room) |
| gardener_original | PR08 | P08_leap_continued | 1 | yes | Verse 1, line 2 (8 notes, from tick 282): 1 note(s) after a leap turned to continue it |
| gardener_original | PR08 | P08_step_ctrl | 1 | yes | Verse 1, line 2 (8 notes, from tick 282): the step after note 7 reversed |
| gardener_original | PR09 | P09_groups_fused | 1 | yes | the first line of 6 notes with a rest inside: Verse 1, line 0 (9 notes, from tick 132); rests removed, lengths evened |
| gardener_original | PR09 | P09_ctrl | 1 | yes | the first line of 6 notes with a rest inside: Verse 1, line 0 (9 notes, from tick 132) up a whole tone |
| gardener_original | PR10 | P10_double | 1 | yes | the first line of the first refrain: Refrain 1, line 0 (8 notes, from tick 426) at twice the speed |
| gardener_original | PR10 | P10_slow_ctrl | 1 | yes | the first line of the first refrain: Refrain 1, line 0 (8 notes, from tick 426) 10% slower |
