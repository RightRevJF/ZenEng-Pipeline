# Research vector 6: bass, texture and accompaniment

29 November 2026. Research only: no song was analysed, nothing in the engine was touched. Items are numbered RV6.k. Builds on vectors 1 to 5 in this folder.

## For Jason

In every collection searched, from hymns to pop to jazz, the bass mostly plays the root of the chord, especially at the moment the chord changes, and when pop does use an inverted chord it is mostly to make the bass move by step. Lower notes carry the beat better than higher ones, so a bass note on beat one is probably the strongest way to make a 3/4 bar feel like a bar. Many pop songs thin out about two thirds of the way through and rebuild in three steps of about four bars to a full arrival near the end, which fits the earlier finding that the peak comes late. The idea that every layer should peak at once has never been tested, and one study found that the cues for tension combine in complicated ways rather than simply adding up, so it needs testing before it becomes a rule. For choir parts, Bach keeps each voice mostly within about an octave and almost never moves the top and bottom parts in parallel fifths or octaves mid-phrase, and the published accompaniment programs simply dropped 3/4 and 6/8, so the engine cannot borrow theirs.

## Why this vector

Vector 1 asked whether a held chord can work when something else moves; vector 2 found chills follow new parts entering; the project's seed idea is "layers peaking together". The engine writes full scores, including congregational and choral settings. This vector asks what the bass does in real songs and for listeners, how texture builds across a song, and what the norms are for accompaniment in 3/4 and 6/8 and for four-part writing.

Labels: MEASURED, THEORY, OUR INFERENCE. Every source was read through a summarising fetch tool, some as abstracts or press releases (marked); check figures against the originals before they enter a rule. Notes (outside the repository): `/home/claude/research_notes/Bass texture accompaniment/` (`bass.md`, `texture_layering.md`, `accompaniment_satb.md`).

## What the evidence says

### The bass

| Finding | Measured on | N | Link | Label | Read how |
|---|---|---|---|---|---|
| Hymn triads about 78.9% root position, 10.8% first inversion, 10.3% second; bass doubled in 91% of root-position triads | Cyber Hymnal four-part MIDI | 63,496 triads | [Kelley](https://robertkelleyphd.com/home/ACorpusBasedModelOfVoiceLeadingInTonalMusic.pdf) | MEASURED counts; shares OUR INFERENCE | Via summariser |
| 94.1% root position around eleventh chords; the actual bass note predicts the next chord better than the root (76 vs 73%) | McGill Billboard | 2,033 chords | [Fink 2026, MTO](https://mtosmt.org/issues/mto.26.32.2/mto.26.32.2.fink.php) | MEASURED | Via summariser |
| I6 and V6 are the commonest pop inversions; after V6 the next chord is vi 61% of the time (29% after V) | Hooktheory | About 1,300 sections | [Hooktheory blog](https://www.hooktheory.com/blog/statistical-study-inversions-slash-chords-popular-music/) | MEASURED | Via summariser |
| Jazz walking bass: roots 32.7% of all notes but 67.9% at chord changes; 47.5% of intervals are steps; about 47.7% of moves into a new chord are by semitone | FiloBass | 53,646 notes | [arXiv 2311.02023](https://arxiv.org/pdf/2311.02023) | MEASURED | Via summariser |
| The brain reacts more to timing slips in the low voice; taps adjust more after an early low tone | EEG; tapping | 17; 18 | [Hove et al. 2014, PNAS (author PDF)](https://trainorlab.mcmaster.ca/publications/pdfs/PNAS_2014_Low_pitch_timing.pdf) | MEASURED | Via summariser |
| A low tone boosted neural tracking of the beat more than a high one; the metre-level boost appeared only for syncopated rhythm | EEG | 14 | [Lenc et al. 2018, PNAS](https://pmc.ncbi.nlm.nih.gov/articles/PMC6094140) | MEASURED | Via summariser |
| Groove ratings tracked energy change below 100 Hz (r = .29); inaudible very-low bass raised dancing 11.8% at a concert | Drum clips; live concert | 80 clips; not obtained | [Stupacher et al.](https://escholarship.org/content/qt2sw3r2dw/qt2sw3r2dw.pdf?t=nzi8vc); [McMaster press release](https://news.mcmaster.ca/want-to-fire-up-the-dance-floor-play-low-frequency-bass/) | MEASURED | Via summariser; press release only for the second |
| Descending bass lines were not linked to sad lyrics (Bach p = .58; Billboard p = .27); sadness tracked articulation and slowness | Cantatas, Billboard; ratings | 356 movements, about 760 songs; 23 | [Shea, EMR](https://core.ac.uk/download/327205882.pdf) | MEASURED (null; reporting errors in the paper) | Via summariser |
| Only 3 of 51 listeners named chord inversions better than chance | Online study | 51 | [Denison poster](https://personal.denison.edu/~matthewsn/ChordInversionsPosterSummer2024.pdf) | MEASURED (not refereed) | Via summariser |
| Waltz bass onsets fall mainly on the downbeat | Ballroom audio models | 697 excerpts | [Krebs et al. 2013, ISMIR](https://archives.ismir.net/ismir2013/paper/000051.pdf) | MEASURED (qualitative) | Via summariser |

No count was found anywhere of pedal points, root-fifth alternation, oom-pah-pah, or bass on beats 1 and 4 in 6/8. OUR INFERENCE: a bass note on beat one is the strongest notes-level marker of the 3/4 bar (Hove, Lenc, Krebs), which bears directly on vector 1's finding that held chords blur the bar.

### Texture across a song

| Finding | Measured on | N | Link | Label | Read how |
|---|---|---|---|---|---|
| In songs with a "rebuild", the thinnest point falls at a median 62.6% of the song and the full arrival at 79.9%, about 33 s later; most rebuilds take 3 stages of about 4 bars; 78% are terraced, 22% continuous; breakdowns are sudden and usually drop the drums; the material used has shifted toward chorus and new material | Hand-coded songs, 1959 to 2024 (chosen, not random) | 118 | [Carter 2025, Intégral 38](https://theory.esm.rochester.edu/integral/?p=9827) | MEASURED; "one song in eight" is the author's estimate | Via summariser |
| Textural cues just before section changes (acceleration, withholding, soar or swoop, upbeat) became far commoner after 1992 (t(198) = 7.75) | Random Billboard sample | 200 | [Schwitzgebel 2025, MTO](https://mtosmt.org/issues/mto.25.31.1/mto.25.31.1.schwitzgebel.pdf) | MEASURED | Via summariser; per-era means only in a figure |
| Tension cues interact rather than add; rising loudness and low register were strongest | Short melodic sequences | 132 | [Granot & Eitan 2011, Music Perception](https://cris.huji.ac.il/en/publications/musical-tension-and-the-interaction-of-dynamic-auditory-parameter/) | MEASURED | Abstract only |
| Notes-only texture controls: rhythm density (share of time steps with an onset) and voice number (mean notes sounding at once) | Accompaniment generator | 72 listeners | [Zhao & Xia 2021, AccoMontage](https://ar5iv.labs.arxiv.org/html/2108.11213) | MEASURED | Via summariser |

No corpus study was found that counts active parts or density by section, nor any count or listener test of whether peaks in melody height, density, harmony and number of parts coincide. The Segmented Lakh MIDI Subset (6,134 files with verse and chorus labels, [Eldeeb & Malandro 2025](https://arxiv.org/html/2509.16566v1); licence not yet checked) would let these be counted.

### Accompaniment in 3/4 and 6/8, and four-part writing

| Rule or finding | Source | N | Label | Read how |
|---|---|---|---|---|
| 3/4: bass on 1, chords on 2 and 3, bass alternating root and fifth, walk-ups between chords | [Acoustic Guitar](https://acousticguitar.com/how-to-boomchuck/) | — | THEORY | Via summariser |
| 6/8: weight on eighth positions 1 and 4 | [SongNotes](https://songnotes.net/lessons/558/) | — | THEORY | Via summariser |
| 12/8: right-hand triplet chords over a repeating bass | [PianoGroove](https://pianogroove.com/blues-piano-lessons/12-8-grooves-rhythmic-feel/) | — | THEORY | Via summariser |
| Jazz waltz comping is syncopated, not every beat | [Soundbrenner](https://www.soundbrenner.com/blogs/articles/rhythm-library-jazz-waltz) | — | THEORY | Via summariser |
| AccoMontage kept only 2/4 and 4/4 songs (857 of 909); its successor lists triple metre as future work | [Zhao & Xia 2021](https://ar5iv.labs.arxiv.org/html/2108.11213); [AccoMontage2](https://arxiv.org/pdf/2209.00353) | 857 | MEASURED | Via summariser |
| Bach's parts keep 95% of notes within about an octave (soprano about E4 to E5, alto A3 to A4, tenor F3 to F4, bass F2 to B♭3); root doubling favoured; leading tone and chromatic notes rarely doubled; widest gap between bass and tenor | [Aarden & von Hippel 2004, MTO](https://www.mtosmt.org/issues/mto.04.10.2/mto.04.10.2.aarden_hippel.php) | 2,643 triads | MEASURED | Via summariser; soprano bound inconsistent, check |
| 54 consecutive fifths and octaves in over 400 chorales (about 5,600 bars), 25 mid-phrase, none mid-phrase between soprano and bass | [bach-chorales.com](https://www.bach-chorales.com/ConsecutivesInChorales.htm) | Over 400 chorales | MEASURED (not refereed; tallies conflict) | Via summariser |
| Amateur sopranos sing high in their range, other parts low in theirs | [Herbst et al. 2012, IJRCS](https://acda-publications.s3.us-east-2.amazonaws.com/IJRCS/volumefour/ijrcs4_1_herbstetal.pdf) | 21 | MEASURED | Via summariser |
| A grader gives Bach a median 4.91 against a Transformer's 8.94 (lower is closer); it spotted real Bach 92.6% of the time | [Bach or Mock? 2020](https://arxiv.org/pdf/2006.13329) | 351 chorales | MEASURED | Via summariser |

## Suggestions for the maintainer

All notes-only, each to be set down in a PREDICTION file before any count. Real data: the Hooktheory clips (bass is implied by chord inversions there), the Open Hymnal and the Bach chorales in music21 for four-part writing, the Nottingham tunes, and the Segmented Lakh MIDI Subset for texture by section once its licence is checked. Listener tests, where mentioned, would need real performances, not engine renderings.

- **RV6.1 Bass on beat one in 3/4 (and on 1 and 4 in 6/8).** Share of bars with a bass onset on the strong beats. Supported if real waltz-style accompaniments score near the top and the engine's 3/4 verses do not; this is the bass half of vector 1's still-verse problem.
- **RV6.2 Bass activity under held chords.** Bass onsets and distinct bass notes per bar under chords held two bars or more. Supported if real songs move the bass (root-fifth alternation, walk-ups) under held chords and the engine does not; this is RV1.6 made specific.
- **RV6.3 Root at the chord change.** Share of chord changes with the bass on the root, by style. Supported if real songs in each style sit in a band (published figures about 68 to 94%); set the engine's band per style.
- **RV6.4 Inversions that buy a stepwise bass.** Share of inversions whose bass is a step from the bass on both sides. Supported if most real inversions do; then the engine should use inversions for bass line, not for colour. Since few listeners can name an inversion, the rule is about line, not about hearing the inversion.
- **RV6.5 Active-part curve.** Parts sounding per bar, summarised by section. Supported if real songs have more parts in choruses than verses and the last chorus at least as full as earlier ones.
- **RV6.6 Rhythm density and voice number per section.** AccoMontage's two measures. Supported if they separate verse from chorus in real songs; set the engine's ranges from them.
- **RV6.7 A rebuild, counted.** The thinnest bar after the halfway point followed by terraced additions about four bars apart. Supported if real songs place it near 60% and the arrival near 80%; count how often it occurs before treating it as a template.
- **RV6.8 Layer convergence, tested before used.** For each section, the highest melody note, onset density, number of parts and a harmonic-tension proxy; count how often they peak in the same section against shuffled section orders. Supported if real songs converge more than chance. Because tension cues interact, "layers peaking together" should not become a rule until this count supports it.
- **RV6.9 Four-part norms for choral settings.** Share of each part inside Bach's 95% ranges; mid-phrase parallel fifths and octaves between soprano and bass (target zero) and elsewhere (about one per 200 bars or fewer); bass-to-tenor as the widest gap; doubled leading tones near zero. Supported if hymnal settings meet them; set the engine's gates from the Bach and hymnal counts.
- **RV6.10 Congregational parts.** For congregational and choir forms, melody at or below D5 (C5 for unison only) and inner parts in the low half of their ranges, following the amateur-choir finding.

## Gaps

Huron 2001 "Tone and voice" (abstract only); bass statistics for POP909, Lakh or the rock corpus; any count of pedal points, root-fifth alternation or 6/8 bass patterns; Goodchild, Wild and McAdams 2019 on orchestral gestures (blocked); Spicer, Attas, Butler, Moore and Huron on climax and accumulation (theory only); Cameron 2022 primary paper (blocked); hymnal editorial prefaces on keys and ranges; any listener test of aligned against staggered peaks.
