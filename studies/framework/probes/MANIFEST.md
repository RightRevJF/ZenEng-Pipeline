# Probes by principle: manifest

Rule and predictions: `PREDICTION.md` (committed before any copy). Made by `probes.py`; gzipped JSON, `json.load(gzip.open(f))`; seeds md5(song|probe|strength), so a rerun writes the same bytes. ✓ made · ✗ not made (see notes). PR03's damage is T1's k5 copies in `../degraded/<song>/`.

| song | P01_band s1 | P01_band s2 | P01_band_ctrl s1 | P01_band_ctrl2 s1 | P01_fourth s1 | P01_fourth s2 | P01_fourth_ctrl s1 | P02_plain s1 | P02_chromatic s1 | P02_ctrl_transpose s1 | P03_ctrl s1 | P04_deceptive s1 | P04_deceptive s2 | P04_ctrl s1 | P05_repeat s1 | P05_repeat s2 | P05_shuffle s1 | P05_shuffle s2 | P05_tempo_ctrl s1 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| song52 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ | ✓ | ✓ | ✗ | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| song54 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| song55 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| song70 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ | ✓ | ✓ | ✗ | ✗ | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ |
| song76 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ | ✗ | ✓ | ✓ | ✗ | ✗ | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ |
| gardener_V3 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| gardener_original | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

## Every copy

| song | principle | probe | s | made | notes |
|---|---|---|---|---|---|
| song52 | PR01 | P01_band | 1 | yes | part 'piano': 31 events moved by octaves toward the sung pitch in 5 section(s) |
| song52 | PR01 | P01_band | 2 | yes | part 'piano': 64 events moved by octaves toward the sung pitch in 11 section(s) |
| song52 | PR01 | P01_band_ctrl | 1 | yes | part 'piano' an octave down |
| song52 | PR01 | P01_band_ctrl2 | 1 | yes | part 'piano': 244 piece(s) mirrored around the sung pitch; 188 cut(s) where the sung pitch changes; 0 left (out of range) |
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
| song54 | PR01 | P01_band | 1 | yes | part 'acoustic': 291 events moved by octaves toward the sung pitch in 6 section(s) |
| song54 | PR01 | P01_band | 2 | yes | part 'acoustic': 485 events moved by octaves toward the sung pitch in 12 section(s) |
| song54 | PR01 | P01_band_ctrl | 1 | yes | part 'acoustic' an octave down |
| song54 | PR01 | P01_band_ctrl2 | 1 | yes | part 'acoustic': 595 piece(s) mirrored around the sung pitch; 121 cut(s) where the sung pitch changes; 0 left (out of range) |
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
| song55 | PR01 | P01_band | 1 | yes | part 'acoustic': 227 events moved by octaves toward the sung pitch in 5 section(s) |
| song55 | PR01 | P01_band | 2 | yes | part 'acoustic': 375 events moved by octaves toward the sung pitch in 10 section(s) |
| song55 | PR01 | P01_band_ctrl | 1 | yes | part 'acoustic' an octave down |
| song55 | PR01 | P01_band_ctrl2 | 1 | yes | part 'acoustic': 487 piece(s) mirrored around the sung pitch; 114 cut(s) where the sung pitch changes; 0 left (out of range) |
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
| song70 | PR01 | P01_band | 1 | yes | part 'chords': 267 events moved by octaves toward the sung pitch in 6 section(s) |
| song70 | PR01 | P01_band | 2 | yes | part 'chords': 412 events moved by octaves toward the sung pitch in 13 section(s) |
| song70 | PR01 | P01_band_ctrl | 1 | yes | part 'chords' an octave down |
| song70 | PR01 | P01_band_ctrl2 | 1 | yes | part 'chords': 459 piece(s) mirrored around the sung pitch; 73 cut(s) where the sung pitch changes; 0 left (out of range) |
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
| song76 | PR01 | P01_band | 1 | yes | part 'chords': 67 events moved by octaves toward the sung pitch in 4 section(s) |
| song76 | PR01 | P01_band | 2 | yes | part 'chords': 133 events moved by octaves toward the sung pitch in 8 section(s) |
| song76 | PR01 | P01_band_ctrl | 1 | yes | part 'chords' an octave down |
| song76 | PR01 | P01_band_ctrl2 | 1 | yes | part 'chords': 355 piece(s) mirrored around the sung pitch; 210 cut(s) where the sung pitch changes; 0 left (out of range) |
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
| gardener_V3 | PR01 | P01_band | 1 | yes | part 'strings': 17 events moved by octaves toward the sung pitch in 5 section(s) |
| gardener_V3 | PR01 | P01_band | 2 | yes | part 'strings': 32 events moved by octaves toward the sung pitch in 11 section(s) |
| gardener_V3 | PR01 | P01_band_ctrl | 1 | yes | part 'strings' an octave down |
| gardener_V3 | PR01 | P01_band_ctrl2 | 1 | yes | part 'strings': 151 piece(s) mirrored around the sung pitch; 129 cut(s) where the sung pitch changes; 0 left (out of range) |
| gardener_V3 | PR01 | P01_fourth | 1 | yes | a new part of 126 notes, dotted-eighth pulses offset a sixteenth, in 5 section(s) |
| gardener_V3 | PR01 | P01_fourth | 2 | yes | a new part of 246 notes, dotted-eighth pulses offset a sixteenth, in 11 section(s) |
| gardener_V3 | PR01 | P01_fourth_ctrl | 1 | yes | an octave doubling of 'strings' |
| gardener_V3 | PR02 | P02_plain | 1 | no | bVI (Bb) is inside the key here (a minor key): no out-of-key chord by this rule |
| gardener_V3 | PR02 | P02_chromatic | 1 | no | no two bars in a row outside the key: no chromatic stretch |
| gardener_V3 | PR02 PR05 | P02_ctrl_transpose | 1 | yes | the whole song up 2 semitones (voice, harmony voices, parts, bass, chords, key); records whose key comes from outside (the Gardener) carry probe_transposed_by: 2; read them in E minor turning to E major |
| gardener_V3 | PR03 | P03_ctrl | 1 | yes | the first line of 8 section(s) up a whole tone |
| gardener_V3 | PR04 | P04_deceptive | 1 | yes | bar 78: D to Bm |
| gardener_V3 | PR04 | P04_deceptive | 2 | yes | bar 78: D to Bm |
| gardener_V3 | PR04 | P04_ctrl | 1 | yes | 14 events of three or more notes revoiced inside the octave above their lowest note |
| gardener_V3 | PR05 | P05_repeat | 1 | yes | bars 1 to 16 repeated over bars 42 to 82 (voice, harmony voices cut there, parts, bass, chords) |
| gardener_V3 | PR05 | P05_repeat | 2 | yes | bars 1 to 16 repeated over bars 17 to 82 (voice, harmony voices cut there, parts, bass, chords) |
| gardener_V3 | PR05 | P05_shuffle | 1 | yes | pitches shuffled within 33 bar(s) |
| gardener_V3 | PR05 | P05_shuffle | 2 | yes | pitches shuffled within 58 bar(s) |
| gardener_V3 | PR05 | P05_tempo_ctrl | 1 | yes | every tempo mark raised 10% |
| gardener_original | PR01 | P01_band | 1 | yes | part 'strings': 18 events moved by octaves toward the sung pitch in 5 section(s) |
| gardener_original | PR01 | P01_band | 2 | yes | part 'strings': 39 events moved by octaves toward the sung pitch in 11 section(s) |
| gardener_original | PR01 | P01_band_ctrl | 1 | yes | part 'strings' an octave down |
| gardener_original | PR01 | P01_band_ctrl2 | 1 | yes | part 'strings': 145 piece(s) mirrored around the sung pitch; 137 cut(s) where the sung pitch changes; 0 left (out of range) |
| gardener_original | PR01 | P01_fourth | 1 | yes | a new part of 126 notes, dotted-eighth pulses offset a sixteenth, in 5 section(s) |
| gardener_original | PR01 | P01_fourth | 2 | yes | a new part of 246 notes, dotted-eighth pulses offset a sixteenth, in 11 section(s) |
| gardener_original | PR01 | P01_fourth_ctrl | 1 | yes | an octave doubling of 'strings' |
| gardener_original | PR02 | P02_plain | 1 | no | bVI (Bb) is inside the key here (a minor key): no out-of-key chord by this rule |
| gardener_original | PR02 | P02_chromatic | 1 | no | no two bars in a row outside the key: no chromatic stretch |
| gardener_original | PR02 PR05 | P02_ctrl_transpose | 1 | yes | the whole song up 2 semitones (voice, harmony voices, parts, bass, chords, key); records whose key comes from outside (the Gardener) carry probe_transposed_by: 2; read them in E minor turning to E major |
| gardener_original | PR03 | P03_ctrl | 1 | yes | the first line of 8 section(s) up a whole tone |
| gardener_original | PR04 | P04_deceptive | 1 | yes | bar 78: D to Bm |
| gardener_original | PR04 | P04_deceptive | 2 | yes | bar 78: D to Bm |
| gardener_original | PR04 | P04_ctrl | 1 | yes | 14 events of three or more notes revoiced inside the octave above their lowest note |
| gardener_original | PR05 | P05_repeat | 1 | yes | bars 1 to 16 repeated over bars 42 to 82 (voice, harmony voices cut there, parts, bass, chords) |
| gardener_original | PR05 | P05_repeat | 2 | yes | bars 1 to 16 repeated over bars 17 to 82 (voice, harmony voices cut there, parts, bass, chords) |
| gardener_original | PR05 | P05_shuffle | 1 | yes | pitches shuffled within 33 bar(s) |
| gardener_original | PR05 | P05_shuffle | 2 | yes | pitches shuffled within 58 bar(s) |
| gardener_original | PR05 | P05_tempo_ctrl | 1 | yes | every tempo mark raised 10% |
