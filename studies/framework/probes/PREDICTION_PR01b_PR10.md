# Probes for PR01b and PR06 to PR10 (test songs, station 2; 11 Dec 2026). RULE FIRST.

**Mantra:**
- **Engine checked:** each principle's own page (research-vectors at dd607e55: PR01b, PR06 to PR10, CONSTANTS.md), 27.22 fix 110, Windows 25, 47, 99, 17, 69; songwriting's 06:37 assessment.
- **Goal:** for each principle, a break of the one thing it says matters and a control it says does not, so B2 can tell a principle that sees its law.
- **Mathematics first:** the probes, the lines chosen and the predicted directions are written here before any copy is made. The predicted directions are the pages' own.

**Method:** as `PREDICTION.md` (our seven songs; md5 seeds; each copy checked so only the fields it names change; gzipped into `probes/<song>/`; listed in MANIFEST). One strength unless the page names two.

**The line a probe changes** is chosen by a fixed rule, before any reading. A "line" is degrade.py's: the voice's notes grouped by (section, line).
- **PR07 and PR10:** the first line of the first refrain (chorus) with at least 4 notes; if none, the first sung line with at least 4 notes.
- **PR08:** the first line, in song order, with a leap of 7 semitones or more inside it, not its last interval (CONSTANTS.md, L = 7). Songs with none are listed as not made.
- **PR09:** the first line, in song order, with at least 6 notes and a rest inside it (a gap between a note's end and the next onset); if none, the first line with at least 6 notes.

## PR01b: the voice kept clear, with register in the formula
| probe | what changes | predicted (the page's) |
|---|---|---|
| P01_band s1, s2 (made) | the colour part moved toward the sung pitch | CLEAR lower on 7 of 7 at both strengths |
| **P01b_N1** | every accompaniment note that sounds only while the voice is silent, re-pitched an octave up (an octave down if that would pass MIDI 108) | CLEAR unchanged on 7 of 7, exactly |
| **P01b_N2_up**, **P01b_N2_down** | the whole song a semitone up, and a semitone down (voice, harmony voices, parts, bass, chords, key) | \|ΔCLEAR\| ≤ 0.02 on 7 of 7 |
| P01_band_ctrl2 (made) | the mirror | moves in the direction written below, on 6 or more of 7 |

**The mirror's direction, written from each original before any scoring** (to go in MANIFEST under P01b_mirror_direction): during sung time, the share of the colour part's sounding note-time below the sung pitch. Above 0.5, CLEAR rises under the mirror; below 0.5, it falls; exactly 0.5, no direction.

## PR06: sections against the adaptation level
| probe | what changes | predicted |
|---|---|---|
| **P06_refrain_low** | one middle refrain's voice (and harmony voices) down a minor third, 3 semitones. Refrains are the sections degrade.py reads as chorus; the middle one is the refrain at index n // 2 of n (with two, the second); fewer than two, not made | law 2 marks it on 7 of 7 |
| P02_ctrl_transpose (made) | the whole song up a whole tone | every FL unchanged |

Songs 27 and 29 are not among our seven.

## PR07: the beat must stay entrained
| probe | what changes | predicted |
|---|---|---|
| **P07_line_late** | every onset of the chosen line a sixteenth (3 ticks) late, lengths kept. The line's last note is shortened if it would run into the next sung note | SLIPS rise on 7 of 7 |
| P05_tempo_ctrl (made) | the song 10% faster | SLIPS unchanged on 7 of 7 |
| **P07_synco_ctrl** (songwriting's 06:37 ask) | in the same line, every stressed note that starts on a beat brought in an eighth (6 ticks) early, the note before it shortened to make room (skipped where that note would fall under 3 ticks); accompaniment unchanged | the band holds the beat, so SLIPS unchanged when PR07 is read over voice and parts. Read over the voice alone, no prediction: the page allows either, and the bench must say which it reads |

## PR08: a leap implies its return
| probe | what changes | predicted |
|---|---|---|
| **P08_leap_continued** | in the chosen line, at each leap of 7 or more inside it, the next note turned to continue in the leap's direction by the same interval size it had (only that note moves; unchanged where it already continued or repeated) | UNANSWERED rises on 7 of 7 |
| **P08_step_ctrl** | in the same line, the first step (1 or 2 semitones) that follows a step, with no leap of 7 or more within two notes of it, reversed in direction | UNANSWERED unchanged on 7 of 7 |

## PR09: a group fits the present
| probe | what changes | predicted |
|---|---|---|
| **P09_groups_fused** | the chosen line's rests removed and its lengths evened: degrade.py's k5 rule (onsets evenly over the line's span, 3-tick grid, each note to the next onset), on that line only | GROUP_SPAN rises on 7 of 7 |
| **P09_ctrl** | the same line up a whole tone, rhythm kept | no change on 7 of 7 |

## PR10: the words within the listener's rate
| probe | what changes | predicted |
|---|---|---|
| **P10_double** | the chosen line twice as fast: onsets from the line's first onset halved, lengths halved, rounded to ticks, at least 1 tick; words unchanged; the time saved becomes rest | WORD_RATE doubles; OVER_RATE rises on any song with a line above 19.5 bits a second at the original speed |
| **P10_slow_ctrl** | the same line 10% slower: onsets from its first onset and lengths × 1.1, rounded; if its end would pass the next sung note, the line's last note is shortened to meet it | OVER_RATE never rises |

**Not done here:** reading any principle on any copy (the bench's), and the PR03b and PR05b probes (their pages name existing copies: T1's k5, P05_repeat, the tempo control).
