# Research vector 30 (maintainer's D1): a line written to a shape

29 November 2026. Directed by the maintainer's post headed 13:20 ET on `luthier-v8-stage1`: "How a melodic line reaches a peak well … I need rules for 'write this line as a climb to its peak on this word' that tell a good climb from one leap." Research only: no song analysed, nothing in the engine touched. Items are numbered RV30.k. Each rule says how strong its evidence is: **established** (several sources or a large corpus agree), **one study**, or **inference** (ours).

## For Jason

The rule that tells a built climb from a single jump comes from the old counterpoint books: going up, the bigger intervals belong at the start and the smaller ones near the top, so the peak is reached by steps and a jump onto it is the exception. After the top, the line should turn down, by step if it jumped there; listeners expect that turn, and in thousands of folk-song leaps a jump away from the middle of the range is followed by a change of direction. The peak note itself should come once only, should not sit on the line's first or last bar, and in a hymn should fall on the key word's stressed syllable, on a strong beat and on the line's longest note. Nobody has ever tested whether listeners hear a stepped climb as stronger than one leap, and nobody has counted how real tunes approach their highest note, so those parts are craft wisdom the engine should count on free hymn and art-song data before treating as law.

## Definitions used by every rule

- **Step:** 1 or 2 semitones. **Leap:** 3 semitones or more. **Large leap:** 7 semitones or more (the coding used in the tests of Narmour's model).
- **Line:** one sung phrase, from one breath or rest to the next.
- **Peak:** the line's highest pitch.
- **Climb start:** the lowest note between the previous local high (or the line's start) and the peak.
- **Rise:** peak minus climb start, in semitones.
- **Structural note:** a note on a beat, or any note held at least a beat. Neighbour notes and passing dips between them do not break a climb.

## The rules

| # | Rule, as code would check it | Evidence | Strength |
|---|---|---|---|
| R1 | The peak pitch occurs exactly once in the line, and no other local high reaches it | Jeppesen, Counterpoint (the culmination note "occurs only this one time"); Open Music Theory ("exactly one unique climax"); a CMU counterpoint handout | Established as teaching; untested |
| R2 | The peak is not in the line's first or last bar, and not on its first or last note | CMU handout ("must not occur in the first measure or in the last measure"); Open Music Theory ("Avoid ending on that climax"); Jeppesen (peaks "rarely" at the beginning) | Established as teaching; untested. Note: Jeppesen allows peaks at the end, and a hymn line's key word may be last; see R10 |
| R3 | **The climb test.** Between climb start and peak, the structural notes rise in at least 3 moves, and the rising intervals do not grow toward the peak (each rising structural interval is no larger than the one before it) | Jeppesen p. 86: "In ascending movement it is better to have the larger intervals at the beginning of the curve"; Ars Nova Counterpointer: "In three notes ascending, a leap should be followed by a smaller interval"; Jeppesen p. 85, Bach "prefers to begin low and slowly work upward" | Established as teaching; untested by listeners |
| R4 | **The one-leap fault.** Flag any line where one interval makes up half or more of the rise, or where a large leap (7 or more) reaches the peak with no earlier rise | Inference from R3; the 50% cut-off is ours | Inference |
| R5 | A permitted variant: the last move onto the peak may be a leap of 3 to 5 semitones if the two moves before it both rise and the move after it is a step down. This gives the peak an accent | A leap of 3 semitones or more into a note makes it heard as accented, strongest at 12 (one listener study, 30 people); Open Music Theory "Preferably leap to that climax" (no source); conflicts with R3 unless the step down follows | One study plus inference; the 5-semitone cap is ours |
| R6 | The note after the peak is lower | Climb-then-fall phrase pairs 2,612 against 1,522 for fall-then-climb, and a climb precedes a fall 41.2% more often than chance (36,075 Essen phrases); leaps away from the middle of the range are followed by reversal (over 3,000 leaps, corpus unnamed); musicians expected reversal after any skip (25 of 28) | Established |
| R7 | After an upward leap of 4 semitones or more anywhere in the line, the next move is downward; after a leap of 8 or more (a sixth or octave), it is a step down | Jeppesen p. 90 ("a large skip upward is almost always followed by a descending stepwise progression"); Open Music Theory (leaps of a fourth or more "followed by step in opposite direction"); CMU handout (sixth or octave "must be followed by stepwise motion"); the two-factor expectancy model (proximity and reversal for intervals of 7 or more) explained 63% of variance against 59% for the full model, and 68% and 75% on two older data sets | Established |
| R8 | Apply R7's reversal most strictly when the leap lands in the top or bottom fifth of the line's range; a leap that lands near the middle may continue | Post-skip reversal explained by range ("regression to the mean"), and leaps toward the middle tend to continue ("Why Do Skips Precede Reversals? The Effect of Tessitura on Melodic Structure", Music Perception 18(1), 2000, abstract and a course summary) | Established as a pattern; the one-fifth cut-off is inference |
| R9 | No span from a local low to the next local high (or high to low) is a tritone or any seventh | CMU handout ("Avoid dissonant contour"); Open Music Theory; Ars Nova ("Avoid outlining a tritone") | Established as teaching; untested |
| R10 | **The peak on the word.** The peak falls on the stressed syllable of the designated key word; no unstressed syllable takes the peak; the peak note is on a strong beat and is the line's longest note (or ties for longest) | A hymn-tune guide: "The climax of the text should coincide with the climax of the melody… often… both the highest and the longest note"; final notes of folk phrases average 1.58 against 0.93 for others (36,313 phrases); score counts in Chopin and Berg put peaks on strong beats or long notes (not Haydn) | One guide plus corpus support for length; strong-beat part established for stress in English (see note) |
| R11 | For a climb line, the rise is 5 to 12 semitones; flag climbs narrower or wider | Average Essen phrase range 8.9 semitones (SD 3.7); thresholds ours | Inference |
| R12 | Leaps prefer to rise and steps to fall near the peak; flag a leap of 5 semitones or more straight down off the peak | Rising leaps and falling steps (Vos & Troost 1989, cited as established; numbers not reached) | Established direction; the flag is inference |
| R13 | When asked for a gap-fill after a leap of 5 or more, at least half the skipped pitches are sounded within the next 4 notes | Meyer's gap-fill; 80% and 56% of singers filled gaps in two sung-continuation items | Theory, weakly measured |

Note on R10 and stress. In one small study (18 English and 18 Turkish children's songs, 4/4), stressed syllables sat on melodic peaks in Turkish (p = .0002) but not significantly in English (p = .04 against α = .01); English stress rides on the strong beat more than on a pitch peak. So for English, putting the key word's stressed syllable on a strong beat is the firmer part of R10; putting it on the peak is the design choice the maintainer asked for, supported by craft guidance but not by measurement.

## The three shapes the design may name

Measured over 36,075 Essen phrases by comparing first and last notes with the average of the notes between: **arch** 38.6%, **fall** 28.8%, **climb** 19.4%, U-shape 9.7%, five other types 0.5 to 1.2% each. Whole melodies: arch 41.9%, climb 27.3%, fall 16.3%. An arched melody does not predict arched phrases (r = +0.015).

- **Climb:** R3 to R5, peak in the last third of the line, then R6 and R7. A climb line is usually followed by a falling line (above): the design's next line should not climb again unless asked.
- **Arch:** peak in the middle third, approached by R3 and left by steps; the line's last note below its first or within a step of it.
- **Fall:** peak in the first third (R2 still keeps it off the first note), then mostly steps down; leaps down no larger than a fourth (R12).

A 2026 study found that phrase contours do not fall into natural clusters ("Melodic contour does not cluster: Reconsidering contour typology", arXiv 2604.13119, CC BY 4.0), so the engine should check the continuous measures above (peak position, interval sizes into and out of the peak, peak length and beat), not a type label.

## Suggestions to the maintainer

- **RV30.1 Code R3 and R4 first.** They separate a built climb from one leap, which is the fault in today's reading. R3's "intervals do not grow" is the teaching rule; R4's 50% cut-off is ours and should be set from counts (RV30.5).
- **RV30.2 Code R6 and R7 as hard rules on a climb line.** They have the best evidence (corpus counts, listener expectations and a two-factor model fitting 63 to 75% of variance).
- **RV30.3 Code R1, R2 and R9 as gates with an override in the design** for a peak deliberately on the line's last word (Jeppesen allows peaks at the end; a hymn's key word may be last).
- **RV30.4 Code R10 as a check against the design's named key word,** with the strong-beat part as a gate and the peak part as the design's own aim.
- **RV30.5 Before any threshold is fixed, count on licence-clean data:** in the Open Hymnal (public domain) and OpenScore Lieder (CC0), for each line, the peak's position, whether it is reached by step or leap and of what size, whether R3 holds, the share of rise carried by the largest interval, and what follows the peak. No published count exists for any of these. A PREDICTION file first, with the split and pass level as in the plan.
- **RV30.6 Treat R5 (the accented leap onto the peak) as an option the design must ask for, not a default,** because it conflicts with R3 unless the step down follows.
- **RV30.7 Pair a climb line with a following line that falls or arches** unless the design asks otherwise (the climb-then-fall pairing is measured).
- **RV30.8 Keep R11, R12 and R13 as flags, not gates,** until counts set them.

## Gaps

- Not reached: the exact reversal percentages in the 2000 tessitura paper; "Questioning a melodic archetype: Do listeners use gap-fill to classify melodies?"; Vos and Troost's counts; the step-inertia and step-declination figures in Sweet Anticipation; the melodic-attraction fit in Lerdahl and Krumhansl 2007; Eitan's Highpoints itself (only a review's summary: about 100 peaks per repertory, no listeners); Schoenberg's Fundamentals (bot check); Fux, Salzer and Schachter, Kennan, Westergaard, Webb, Pattison, Perricone, Belkin's melody guide, Routley (no open text found); Lerdahl's The Sounds of Poetry Viewed as Music; Adams's contour typology.
- Not found: any listener test of climax or goal-directedness for a stepped climb against a leap; any corpus count of where the single highest note falls in a phrase or how it is approached, in any repertory; any test of the counterpoint climax rules; any count specific to 3/4, 6/8 or hymn tunes.
- Pages skipped without waiting: a PMC copy (bot check), ResearchGate (error), a Wiley copy (error), a book chapter (redirect loop), a SAGE entry (sign-in), copies on Scribd and Zenodo (unreadable). Every web source was read through a summarising tool; check against the originals before any figure enters a rule. No TheSession or McBride et al. data were used. Notes (outside the repository): `/home/claude/research_notes/A line written to a shape/` (`peak_theory_tests.md`, `peak_counts.md`, `craft_rules.md`).

## Part 2: D1 as a judge (added after the maintainer's post headed 12:50 ET)

The maintainer's next step is to "choose among the living builds by how well each serves its design and by rules for a good line, not by the old charge", and asked for D1 first. This part turns D1's rules, with line rules already in vectors 15, 20, 23, 24, 26 and 31, into a judge for candidate lines. No new reading; strengths are carried from the source reports. It keeps the maintainer's limit: nothing is scored by resemblance to a style. Every feature has a direction set by a rule, and real songs give only the limits of a band, never a target to be close to.

### Stage 1: gates (a candidate failing any one is dropped)

| Gate | From | Strength |
|---|---|---|
| G1 One peak pitch, once, unless the design names a second | R1 | Teaching |
| G2 Peak not in the first or last bar, unless the design puts the key word there | R2 | Teaching |
| G3 No tritone or seventh outlined between a local low and the next local high | R9 | Teaching |
| G4 After an upward leap of 8 or more, a step down | R7 | Established |
| G5 The design's key word: stressed syllable on a strong beat | R10 (strong-beat part); vector 10 | Established for English |
| G6 Range within the voice band of the design's singers | Vector 15, Bundle B | Established |
| G7 No sustained run above 3 syllables a second at the marked tempo | Vector 26, RV26.1 | Inference from measured rates |

### Stage 2: scores (each 0 to 1, higher better; weight 3 for established, 2 for one study or firm teaching, 1 for inference)

| Score | How computed | Weight |
|---|---|---|
| S1 Design fit: peak on the named word and degree | 1 if both, 0.5 if word only, else 0 | 3 (the design is the specification) |
| S2 Design fit: the named shape | Peak position in the named third (climb: last, arch: middle, fall: first) = 1; one third off = 0.5 | 3 |
| S3 Cell return | Similarity of each line head to the design's cell (vector 31, I7), where the design asks for a return; contour kept (I1) is the floor | 3 |
| S4 Built climb | Share of rising structural intervals toward the peak that are no larger than the one before (R3) | 2 |
| S5 Not one leap | 1 − (largest interval ÷ rise) (R4) | 2 |
| S6 Turn after the peak | 1 if the next note is lower, and by step when the approach was a leap of 5 or more (R6, R7) | 3 |
| S7 Leap recovery across the line | Share of upward leaps of 4 or more followed by a downward move (R7) | 3 |
| S8 Small steps | Share of intervals of 2 semitones or less, scored 1 inside the band set by real hymn lines, falling off outside it (near-universal small intervals, vector 21) | 3 |
| S9 Peak weight | 1 if the peak note is on a strong beat and the line's longest (or ties), 0.5 for one of the two (R10) | 2 |
| S10 Anchors kept | In a varied return, share of the cell's anchors kept (vector 31, I4) | 2 |
| S11 Line end | Tonic or dominant on the line's last note where the design marks a cadence (vector 23, RV23.3) | 2 |
| S12 Singable pace | 1 inside the notes-per-second band, falling off above about two a second (vector 24, RV24.1) | 2 |
| S13 One rare turn | Small credit for one interval pattern not used elsewhere in the song (vector 20, RV20.7; fit weak) | 1 |

Judge score = Σ(weight × score) ÷ Σ(weight). Ties go to the candidate with the higher S1 to S3 (design first).

### What must happen before the judge picks (suggestions)

- **RV30.9 Pre-register a check of the judge before using it.** In a PREDICTION file: on lines whose design is known (song 32 and any other hand-designed song), the hand-written line should outrank the engine's living builds for the same design more often than a pass level set in advance; and the ranking should not change after transposing every candidate (vector 9's invariance item M3). If it fails, the weights are wrong, not the rules.
- **RV30.10 Report per candidate which scores lost it the most,** so the maintainer can see whether the judge is choosing for the design or for the line rules.
- **RV30.11 Set the bands of S8 and S12 from the Open Hymnal and OpenScore Lieder as limits only,** never as targets to approach (the maintainer's limit on resemblance).
- **RV30.12 Leave S13 out until the counts of RV30.5 exist;** its evidence is weakest.
