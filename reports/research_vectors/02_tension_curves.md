# Research vector 2: tension curves from the notes

29 November 2026. Research only: no song was analysed, nothing in the engine was touched. Items are numbered RV2.k. Builds on `reports/song_shapes/shape_planner.md` (branch `song-shapes`) and vector 1 (`01_harmonic_motion.md`).

## For Jason

The most useful finding is about contrast: in a study of 545 Billboard songs, the more successful songs had more adventurous chords in their verses and then settled into plainer chords in the chorus, which is the opposite of what our still 3/4 verses do. Across whole songs the high point tends to come late, in the last third, and is often the bridge or a final section rather than the first chorus, which supports the planner's worry about putting the top note in the first chorus. The moments that give people chills tend to follow new harmony, a new voice entering or the melody widening its range, and tears tend to follow leaning notes and repeated patterns in sad songs, all things the notes can carry. No one has yet built a tension measure from the notes and checked it against listeners on pop songs, so the engine's planner would be the first, and it should check its measure on published listening data before trusting it. I have written ten tests for the maintainer, each set down before counting.

## Why this vector

The shape planner plans where a song's peaks fall but has no checked, computable tension curve to plan against, and it raises the question of rule 950 (the song's highest note placed in the first chorus). This vector asks three things: which tension measures can be computed from notes and how well they match listeners; what the arc of a whole song looks like and where climaxes and chills fall; and what measurably separates a chorus from a verse.

Labels: MEASURED, THEORY, OUR INFERENCE. Every source was read through a summarising fetch tool, several only in part or second-hand (marked); check figures against the originals before they enter a rule. Notes (outside the repository): `/home/claude/research_notes/Tension curves from the notes/` (`models.md`, `arcs_and_chills.md`, `section_contrast.md`).

## What the evidence says

### Contrast between sections, and success

| Finding | Measured on | N | Link | Label | Read how |
|---|---|---|---|---|---|
| Top-quartile songs have more surprising verse chords than bottom-quartile songs (5.26 vs 4.60 bits, d = 0.33); no difference in choruses or bridges; with verses removed the gap vanishes | Chord-rarity surprise, McGill Billboard | 545 songs (151 top, 150 bottom) | [Miles, Rosen & Grzywacz 2017, Front. Hum. Neurosci.](https://www.frontiersin.org/journals/human-neuroscience/articles/10.3389/fnhum.2017.00263/full) | MEASURED | Via summariser, about 94% of page |
| Larger verse-to-chorus change in surprise in top songs (absolute 1.70 vs 1.14 bits, d = 0.42), mostly drops from verse to chorus; spread of surprise across sections 1.07 vs 0.89 bits (d = 0.28) | Same | 209 / 193 transitions; 301 songs | Same | MEASURED | Via summariser; the paper's wording on sign is inconsistent, check |
| Chorus-likeness rises with roughness, timbre variety, sharpness (production) and pitch height (0.10, the one marker the notes control); harmonic variety and section length do not separate choruses | Audio features, McGill Billboard | 649 songs, 6,462 sections | [Van Balen et al. 2013, ISMIR](https://archives.ismir.net/ismir2013/paper/000180.pdf) | MEASURED | Via summariser |
| 58% of section ends are V–I; V→I probability 0.94 at section ends vs 0.47 elsewhere; 72% of long notes fall at section-final phrase ends | POP909 (sections found by repetition) | 909 | [Dai, Zhang & Dannenberg 2020](https://arxiv.org/pdf/2010.07518) | MEASURED | Via summariser |
| Faster recognition with melodic repetitiveness (0.12) and conventional melody and bass (0.07), in the notes-only subset | Hooked! game | 973 players, 99 songs, 536 segments | [Burgoyne et al. / Van Balen 2015, ISMIR](https://archives.ismir.net/ismir2015/paper/000148.pdf) | MEASURED | Via summariser |
| Earworms have more common, arch-like global contours (p = .03) | Matched tunes | 100 vs 100 | [Jakubowski et al. 2017 (accepted manuscript)](https://durham-repository.worktribe.com/OutputFile/1371487) | MEASURED | Via summariser |
| Chorus melody higher in register, denser texture, title lyric | Textbook and analyses | n/a | [Open Music Theory](https://viva.pressbooks.pub/openmusictheory/chapter/verse-chorus-form/); [Nobile 2022, MTO](https://www.mtosmt.org/ojs/index.php/mto/article/view/864/206) | THEORY | Via summariser |

OUR INFERENCE: still verses fit the profile of less successful songs. Contrast should come from a verse that wanders and a chorus that comes home, with the chorus's repetition and register doing the lifting, not an unusual chorus melody.

### The arc of a whole song

| Finding | Measured on | N | Link | Label | Read how |
|---|---|---|---|---|---|
| Section arousal (−1 to 1): verse −0.088, pre-chorus 0.107, chorus 0.215, bridge 0.270 (highest type); peak section at mean position 0.733, in the last third in 79 of 100, the final chorus in only 31 | Model-estimated from audio (PMEmo-trained), Chinese pop | 100 songs, 1,046 sections | [Lyu 2026, arXiv 2609.15675](https://arxiv.org/html/2609.15675v1) | MEASURED (model, not listeners) | Via summariser |
| Chorus above verse in 99% of songs (+0.279); first to last chorus +0.225, but no bigger than the rise across verses (p = .142): a general late build, not a chorus lift | Same | 100 | Same | MEASURED (model) | Via summariser |
| A repeated section draws nearly the same arousal curve as its first hearing (r = .83, .94) | Continuous human ratings, two orchestral dances | 67 | [Livingstone, Palmer & Schubert 2012, Emotion](https://scispace.com/pdf/emotional-response-to-musical-repetition-vrptxlu0bc.pdf) | MEASURED | Via summariser |
| Key changes in 20 to 35% of number ones a year (1960 to 1995), 60% of them a last-chorus step up; about 0% by the late 2000s | Billboard number ones | Not stated | [Dalla Riva newsletter](https://www.cantgetmuchhigher.com/p/revisiting-the-death-of-the-key-change) | MEASURED (unrefereed, method unstated) | Via summariser |
| The average moment predicted remembered feeling a week later better than the peak (R² .46 vs .24) | VR film, not music | 40 | [Strijbosch et al. 2019](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2019.01705/pdf) | MEASURED (non-music) | Via summariser |

No corpus test was found of where the highest note, loudest point or densest point falls in songs, nor of the golden section, nor of arcs in hymns, ballads or triple metre.

### Chills and tears

| Finding | Source | N | Label | Read how |
|---|---|---|---|---|
| Shivers with new or unprepared harmony and sudden dynamic or texture change; tears with melodic appoggiaturas and sequences | Sloboda 1991, via [Bannister 2020 thesis](https://etheses.dur.ac.uk/13582/1/Bannister_Thesis_2020.pdf) | Not confirmed | MEASURED | Second-hand |
| Chills with a new voice or instrument entering and loudness changes; responses vary between people and hearings | Grewe et al. 2007, via the thesis | Not confirmed | MEASURED | Second-hand |
| Chill passages: slow, solo alternating with accompaniment, loudness rise, widening pitch range | Guhn, Hamm & Zentner 2007, via the thesis | Not confirmed | MEASURED | Second-hand |
| Cutting the chill section cut chills 30 to 21 (p = .049); the same features in control passages did not work, so the context before the moment matters | [Bannister & Eerola 2018](https://www.frontiersin.org/article/10.3389/fpsyg.2018.02046/full) | 24 | MEASURED | Via summariser |
| Chill music happier, tear music sadder | Mori & Iwanaga 2017, via the thesis | Not confirmed | MEASURED | Second-hand |
| Felt tension rises steadily through an EDM build-up and falls at the drop; no audio feature predicted it | [Turrell et al. 2025](https://kar.kent.ac.uk/106400/2/Building%20the%20anticipation_Javadi_AAM.pdf) | 34 listeners, 60 clips | MEASURED | Via summariser |

OUR INFERENCE: register expansion, new harmony, appoggiaturas, sequences and written part entries are in the notes; loudness, roughness and sharpness are performance and production. Stripping back before the final chorus has no measured reward; it remains THEORY.

### Tension measures computable from notes

| Finding | Measured on | N | Link | Label | Read how |
|---|---|---|---|---|---|
| Lerdahl's chord distance correlated r = .77 (musicians) and .62 (nonmusicians) with tension; adding roughness and voice motion gave R = .84 and .90; nonmusicians leaned on soprano and bass motion | 50 three-chord sequences | 28 | Bigand, Parncutt & Lerdahl 1996 | MEASURED | Via summariser |
| Tension is heard mostly locally, cadence to cadence (cadence-only model R² .77 to .81); global structure added little | Chopin and a composed piece | 40 to 150 per experiment | Bigand & Parncutt 1999 | MEASURED | Via summariser |
| Head to head on 12 progressions: Tonal Interval Space ρ = .75, spiral array .70, Lerdahl .68 (fitted weights); per progression −.12 to .96; listeners barely agreed on global shape (κ = .205) | 12 chord progressions | 15 (+73) | Navarro-Cáceres et al. 2020 | MEASURED | Via summariser |
| Outer voices alone kept .71 to .73 of the felt-tension curve; harmony alone +.85 for Mozart but −.41 for Mendelssohn | Two piano pieces | Lehne et al. 2013 | — | MEASURED | Via summariser |
| On a whole Schubert song, harmony was the top feature (r .58), ahead of loudness (.52); melody pitch −.17 | One Lied, 3′55″ | 25 | Farbood & Upham 2013 | MEASURED | Via summariser |
| High information content (IDyOM) raised arousal and skin conductance in a live concert; rhythm surprise outweighed pitch surprise by 1.1 to 4.3 times in folk melodies; liking fell steadily as surprise rose in one 2025 study | Live flute; 32 folk melodies | 50; 40 | Egermann et al. 2013; Sauvé et al.; Korkor 2025 | MEASURED | Via summariser |
| Spiral-array "tension ribbons" and tension-steered generators (MorpheuS, tension VAE, MusIAC) have no listener correlation reported; one 2025 preprint (Tonal Interval Space) raised target fit from .16 to .50 and listeners matched 9 of 10 samples | Generator outputs | 18 listeners | Ebrahimzadeh et al. 2025 (preprint) | MEASURED | Via summariser |

Lerdahl and Krumhansl 2007 was paywalled and not read; its figures here are second-hand and unverified. No notes-only tension model has been checked against listeners on popular songs, whole songs (one exception) or triple metre.

Open code (licences from repository metadata, not legal advice): IDyOM and IDyOMpy (GPL-3.0), py2lispIDyOM (MIT wrapper around GPL), midi-miner spiral-array measures (GPL-3.0), Farbood's model (MIT, calls midi-miner), TPS-ExJ-Python (BSD-3), music21 (BSD-3, no tension module found), tonal-tension-TIS (no licence, so all rights reserved). Copying GPL code into Luthier would bring GPL terms; running it as a separate tool would not (OUR INFERENCE).

## Suggestions for the maintainer

All notes-only, each to be set down in a PREDICTION file before any count, under the project's rules. Real data: the 3/4 verse and chorus clips in `Hooktheory_Raw.json.gz`, the 341 real 3/4 songs, and for whole songs the sets the project already holds. Each comparison uses section-shuffled or order-reversed surrogates as the null.

- **RV2.1 Verse surprise and the drop into the chorus.** Chord surprise (bits, against the style's chord frequencies, repeats merged) in the verse, and verse minus chorus. Supported if kept 3/4 songs put verse surprise at or above chorus surprise and engine verses fall below the 25th centile with a drop near zero; refuted if kept 3/4 songs have plainer verses than choruses. This is the most direct test of whether the still verse is a contrast fault.
- **RV2.2 Spread of surprise across sections.** The standard deviation of section surprise within a song. Supported if kept songs exceed the engine's; refuted if equal.
- **RV2.3 Where the ceiling falls (bears on rule 950).** The highest melody note of the last chorus against the first, and of the bridge against the chorus, in songs with those sections. Supported if real songs place the top later more often than surrogates do; then rule 950 should be revisited. Refuted if they mostly peak at the first chorus; then 950 stays and the late lift is planned in texture, not pitch.
- **RV2.4 Something new at the last chorus.** Within the first bars of the last chorus entry: a new high, a chord not yet used, a key shift, or a part entering. Supported if this happens more at the last chorus than at the first and at matched control downbeats; refuted if the rates are equal.
- **RV2.5 Late build, not chorus lift.** Pitch, top note and note density across chorus 1, 2 and 3, and across verses. Supported (for a chorus-specific rule) only if choruses rise more than verses do; otherwise any escalation rule should apply to the whole song.
- **RV2.6 The chorus's own marks.** Duration-weighted mean pitch and top note, chorus minus verse; melodic repetitiveness, chorus against verse; how common the chorus's overall contour is in the corpus. Supported if kept songs show a small positive register step, more repetitive choruses and common contours.
- **RV2.7 Closing versus open endings.** Share of section ends on scale degree 1 over I with a long note, against mid-section phrase ends; and the share of off-tonic bars in a verse's second half against its first. Supported if kept songs show the POP909 pattern and verses depart more in their second half.
- **RV2.8 Chill and tear devices in context.** Melodic intensity in the bars before a register expansion or new chord, against matched other notes; density of appoggiaturas and sequences in stanza-final phrases of slow songs. Supported if devices follow a quieter run-up, and tear devices cluster at stanza ends in slow songs.
- **RV2.9 A tension curve to plan against, checked first.** A notes-only composite (chord distance in Tonal Pitch Space or Tonal Interval Space, soprano and bass motion, onset rate, rhythm and pitch surprise), read locally between cadences. Before the planner trusts it, rebuild a published stimulus set (for example the 50 sequences of Bigand et al. 1996) and require it to meet the published correlations; require any spiral-array term to add variance beyond pitch and onsets; treat surprise as a band, never a quantity to maximise; check that a harmony weight keeps its sign across pieces, and if it flips, read harmony only at cadences. Keep GPL tools as separate programs.
- **RV2.10 A withheld arrival.** A rest, held note or stop before the last chorus, against the first. Count only; its reward has not been measured, so it should not become a rule without a listener study.

## Gaps

Lerdahl and Krumhansl 2007 primary figures; Smith and Cuddy 2003; Grewe 2007, Guhn 2007, Sloboda 1991 and Mori and Iwanaga 2017 at first hand; de Fleurian and Pearce 2021; Huron on climax; Interiano 2018 and Askin and Mauskapf 2017 (believed whole-song); any corpus count of where the highest note falls; any listener test of a notes-only tension model on pop, whole songs or triple metre. A possible open symbolic corpus with verse and chorus labels for later tests: the Segmented Lakh MIDI Subset (6,134 files, [Eldeeb & Malandro 2025](https://arxiv.org/pdf/2509.16566v1)), licence not yet checked.
