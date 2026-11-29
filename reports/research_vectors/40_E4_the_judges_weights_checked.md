# Research vector 40 (maintainer's E4): the judge's weights checked against their evidence

29 November 2026. Directed by the maintainer's post headed 13:35 ET on `luthier-v8-stage1`: "a check of the judge's weights: for each of S1 to S9 in `lib/luthier/design_judge.py`, the strength of the evidence, so the weights can be read against it." A desk check: no new web reading. Evidence is carried from earlier vectors with their strength. Real-tune figures come from the metre atlas already in the repository: the Open Hymnal readings (public domain), Essen sung tunes (music21, non-commercial research use) and CoCoPops (research use). No song was judged and nothing in the engine was touched. Items are numbered RV40.k.

The code read is `lib/luthier/design_judge.py` at commit 7ae434c5 (29 Nov 13:08), unchanged at the time of writing. Its rule file is `studies/production/PREDICTION_300_design_judge.md`. The weight scale is the rule file's: **3** for established or the design's own, **2** for one study or firm teaching, **1** for inference.

## For Jason

The judge has nine scores. Four of them are weighted about as their evidence deserves. Three are weighted more heavily than the research supports: the top note on a stressed syllable, the refrain's reach, and the "no line sits still" score. Each of those rests on one song's account or on a guide that English measurements do not bear out. One is lighter than it should be: a stressed syllable landing on a beat is among the best-measured rules we have, but it counts at the middle weight and only for the last stress in each line.

The strictest part of the judge is not a score but its gate, which drops any line with a leap bigger than a fifth. Real tunes have such leaps in about 2 to 4 of every 100 moves, so a gate that strict would throw out most real folk and pop songs whole. It dropped 9 of every 10 engine builds. And one of the best-measured rules is missing from the judge: after a line's top note, the next note goes down.

## Score by score

| Score | What the code does | The evidence | Strength | Weight now | Weight the evidence supports |
|---|---|---|---|---|---|
| **S1 leap recovery** | Over leaps of 5 or more semitones, either direction, the share followed by a step of 1 or 2 the other way. Mean of each line's share | That a leap is followed by a change of direction is established: 25 of 28 musicians expected reversal; a two-factor model of proximity and reversal fits 63 to 75% of variance (vector 30, R7). "By step" is teaching (Open Music Theory, Jeppesen). The measured pattern is regression to the middle: leaps landing near the middle of the range tend to continue (von Hippel and Huron 2000, vector 30, R8) | Established for direction; teaching for "by step" | 3 | 3 for any reversal; the step required only after leaps of 8 or more, or where the leap lands in the top or bottom fifth of the line's range |
| **S2 steps** | Share of moves of 2 semitones or less, repeated notes included: 1 between 0.5 and 0.8, falling to 0 at 0.2 and at 1.0 | Small intervals near-universal: unison, major second and minor third make up 73% of melodic intervals across 118 world songs (vector 21) | Established for the direction; the band's edges inference | 3 | 3 for the lower edge. The upper edge should carry no weight until set from real lines (see below) |
| **S3 no line sits still** | 1 if a line spans more than 2 semitones | Song 32's writer, edit 1c (one song). Essen phrases average a range of 8.9 semitones (SD 3.7; vector 30), so a span of 2 or less is rare in real tunes. But a chant's reciting line sits still on purpose (vector 29) | One song's account; a rare case | 3 | Better as a gate with a design exemption for a reciting line. As a score nearly every build gets 1, so its weight mostly dilutes the others |
| **S4 built climb** | In a climb or arch, 1 − (largest rising move ÷ rise to the peak) | Larger intervals early in an ascent, small near the top: Jeppesen, counterpoint teaching (vector 30, R3). The ratio form and any cut-off are ours (R4) | Teaching plus inference | 2 | 2 (firm teaching), or 1 if read as R4's inference |
| **S5 peak weight** | 0.5 if the shaped line's peak starts on a beat, plus 0.5 if it is the line's longest note (the last note left out) | A hymn-tune guide: the text's climax on the highest and longest note; peaks on strong beats or long notes in Chopin and Berg, not Haydn (vector 30, R10). Leaving out the last note is right: phrase-final notes are about 1.58 times the mean (36,313 folk phrases, vector 36) | One guide plus one count | 2 | 2. But "a beat" in the code is every beat of the metre table, while the evidence concerns strong beats |
| **S6 last stress on a beat** | 1 if a line's last stressed syllable starts on a beat | Stress on strong beats in English is among the best-measured rules: 88.8% at clitic-group ends, 97.0 to 98.9% at phrase ends (Hayes and Kaun, 670 lines); words recognised 84.7% when matched against 75.5% mismatched (27 listeners; vectors 4, 10, 36) | Established | 2 | 3, scored as the share of all main stresses on strong beats (floor 90%, 95% at line ends; vector 36), not the last stress only |
| **S7 top note not on a weak syllable** | 0 if every occurrence of the line's top pitch falls on an unstressed syllable and is not pinned | The same hymn-tune guide (R10). In English, stressed syllables on pitch peaks did not reach significance (p = .04 against α = .01; 18 songs, vector 30); English carries stress by beat and length more than by pitch (vector 36) | One guide, not borne out by the one English count | 2 | 1, or 2 on lines where the design names the peak word |
| **S8 refrain reach** | In the title's section, 1 if any other line reaches within 2 semitones of the title line's top | Song 32's writer, edit 1a (one song). Nearest research: choruses sit higher in pitch than verses (effect 0.10, 649 Billboard songs, vector 27). That is section against section, not line against line | One song's account | 2 | 1 |
| **S9 refrain line 2 open** | 1 if the title section's second line does not end on the tonic | Song 32's refrain stops on the dominant "on the chord that asks" (HOW, section 1). Interior half cadences are teaching (Caplin, vector 7). But closure research puts the tonic last: the final scale degree was the largest effect on rated completeness (Boltz 1989, F = 141.9, vector 39) | Teaching plus one song | 1 | 1. It must never apply to the song's last line (see RV40.6) |

### What the real tunes in the repository say about S2's band

The atlas reports, per tune, the share of moves by step (1 or 2 semitones) and of repeated notes. S2 counts both. Summing the two medians as a rough guide: Open Hymnal 4/4 about 0.74 (197 hymns), Open Hymnal 3/4 about 0.74 (46). Pooled over every interval, again counting 0 to 2 semitones: Essen 3/4 sung 0.68 (1,190 tunes), 4/4 sung 0.72 (1,199), 6/8 sung 0.71 (907), 3/2 and 4/2 sung 0.77, CoCoPops pop 0.71 (160 songs).

S2's band of 0.5 to 0.8 holds the middle of real tunes. But its upper edge sits close to the plain hymn's median: the upper quartiles of the hymns' step share (0.67) and repeated-note share (0.23) together reach past 0.8. So S2 will mark down many plain hymn lines for being too stepwise. We found no evidence that a line can be too stepwise, beyond the "line sits still" case that S3 already covers.

## The gate

The code drops a build if any line, outside pinned notes, has a leap of 6 semitones or of more than 7.

- **The tritone half is well founded.** The tritone is 0.2% of melodic intervals across 118 world songs (vector 21). Strength: established.
- **The "more than a fifth" half is stricter than its evidence.** Counterpoint teaching allows sixths and octaves when followed by a step down (vector 30, R7; that is gate G4 in vector 30 part 2). The rule file's own second gate says the same. Upward minor sixths and octaves are sung flat by amateurs (Mauch, Frieler and Dixon 2014, vector 10), which is a cost but not a ban. In the atlas's pooled intervals, 6 or more than 7 semitones make up 2.4% (Essen 4/4 sung), 3.6% (Essen 3/4 sung), 3.0% (Essen 6/8 sung) and 3.1% (CoCoPops pop). In singing chains that wore melodies down to their most singable, intervals over 7 semitones still made up 11.9% at the end (vector 5).
- **What that means (our inference).** At a 3% rate a 10-move line passes the gate about 74% of the time, and a 15-line song of about 120 moves passes whole only about 3% of the time. Pooled counts include jumps between phrases, which the gate does not test, so these are upper bounds on the failure rate. Even so, the gate as written would drop most real folk and pop songs. It dropped 901 of 1,000 builds (RESULT_300).

## Two things in how the scores combine

- **A missing score changes the denominator.** A score is counted only where its case arises: S1 only if some line has a leap of 5 or more, S4 only on climbs and arches, S6 only where stresses are marked. A build with no leaps is judged without S1's weight of 3, so it never pays for a poor recovery. Treating an absent S1 as 1 (nothing to recover) would compare every build on the same rules. Inference.
- **Line means, then a song mean.** Each score is averaged within a line, then across lines. One leap in a short line counts as much as five in a long one, and a single unrecovered leap can set a whole line's S1 to 0. Pooling the events across the song (all leaps, all moves) would weigh each event once. Inference.

## What the judge leaves out that the evidence holds strongly

- **The turn after the peak.** The note after a line's top note is lower. Climb-then-fall phrase pairs outnumber fall-then-climb 2,612 to 1,522 in 36,075 Essen phrases (vector 30, R6). This was S6 at weight 3 in vector 30 part 2, and has no counterpart in the code. Established.
- **The share of stresses on strong beats** (vector 36), of which S6 tests only the last one.
- **Singable pace** (vector 24, RV24.1) and **line-end degree at a marked cadence** (vector 23, RV23.3), both weight 2 in vector 30 part 2.

## Suggestions to the maintainer

- **RV40.1 Narrow the gate to a tritone and leaps over an octave.** Let leaps of 8 to 12 through when the next move is a step down, as the rule file's second gate already says. Optionally cap them at one per section (inference) and record them.
- **RV40.2 Reweight by evidence:** S1 3 (as reversal), S2 3 (lower edge only), S4 2, S5 2, S6 3 (as a share of all stresses), S7 1, S8 1, S9 1. Make S3 a gate with a reciting-line exemption.
- **RV40.3 Read "on a beat" as a strong beat in S5 and S6:** the bar's first beat; in 4/4 also beat 3; in 6/8 beats 1 and 4. The evidence is about strong positions. In 3/4 every quarter is in `beats`, so nearly every note now passes.
- **RV40.4 Add the turn after the peak at weight 3.** It is the best-measured line rule the judge does not yet use.
- **RV40.5 Set S2's upper edge, if kept, from the Open Hymnal by line:** the 90th percentile of the per-line share of moves of 2 semitones or less, as a limit only. Until then give the upper side no weight.
- **RV40.6 Guard S9 so it never scores the song's last line,** which closure research says should end on the tonic.
- **RV40.7 Pre-register the reweighting before using it,** as RV30.9 asked. Mark 1 (song 32's lines above the 75th percentile of the pool) is rerun under the new weights, and the share of the 1,000 builds passing the narrower gate is written down before the pick. Also record the rank correlation of the 99 survivors' scores between the old and new weights. If song 32 falls below the mark, report it as a miss before changing anything.
- **RV40.8 Treat an absent S1 as 1 and pool S1 and S2 over the song's events,** so every build is judged on the same scores and each leap counts once.

## Gaps

- **Per-line counts.** Every real-tune figure here is pooled or per tune, not per line. The atlas stores no lines, and the corpora are outside the repository. The per-line rates the gate and S2 need should be counted on the Open Hymnal first (RV40.5).
- **Unchecked definitions.** The atlas's "moves by step" and "moves by leap" do not sum to 1 with repeated notes. This report used only the step, repeated-note and raw interval counts.
- **Untested weights.** No study has tested any weighting of line rules against listeners. The weights stay ordinal: established above teaching above inference.
- **Method.** Strengths are carried from vectors 4, 5, 10, 21, 23, 24, 27, 29, 30 and 36. Check figures there against their sources before any enters a rule.
