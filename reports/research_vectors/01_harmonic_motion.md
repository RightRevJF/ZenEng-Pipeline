# Research vector 1: harmonic motion and stasis

29 November 2026. Research only: no song was analysed, nothing in the engine was touched. Items are numbered RV1.k (never 749 numbers).

## For Jason

Where the chords change is the strongest signal the ear uses to find the start of each bar, so a 3/4 verse that sits on one chord for two bars or more blurs the beat as well as standing still. The brain studies point the same way: the pleasure in chords comes from expectations that are built and then mostly met, and a two-bar loop builds almost nothing to meet. Songwriting and classical teaching agree on two habits our 3/4 verses lack: verses change chords a little more slowly than choruses but never stop, and the chords speed up into the last two bars of a phrase. A warning came back too: one computer music system failed the other way, changing so much it never repeated, so any fix needs a ceiling as well as a floor. I have written nine tests for the maintainer to set down before counting, using the real 3/4 verses and choruses we found last week.

## Why this vector

The engine's 3/4 verses stand still: in their first 8 bars, 40 in 100 are the same two bars repeated and 63 in 100 use two chords or fewer, against 3.5 and 13 in 341 real 3/4 songs. Its choruses are fine. The chords-by-section report (branch `chords-by-section`, `reports/chords_by_section/REPORT.md`) found the data to count real verses against real choruses. This vector asks what the counting should look for: what makes harmony feel moving or still, why that matters for pleasure, and what craft says about pacing.

Labels: MEASURED (a study measured it), THEORY (a model or teacher claims it), OUR INFERENCE (our reasoning, untested). Every source below was read through a summarising fetch tool, not word for word, and several only as abstracts; check figures against the originals before they enter project documents. Notes behind this report (outside the repository): `/home/claude/research_notes/Harmonic motion and stasis/` (`perception.md`, `reward.md`, `craft_and_generators.md`).

## What the evidence says

### Hearing: chord changes mark the bar

| Finding | Measured on | N | Link | Label | Read how |
|---|---|---|---|---|---|
| Where chords change was the main cue to where listeners heard the bar begin, over temporal accents | Chord sequences with harmonic and temporal accents set against each other | Musicians and nonmusicians; N not in abstract | [Dawe, Platt & Racine 1993, Perception & Psychophysics 54](https://experts.mcmaster.ca/display/publication235905) | MEASURED | Abstract, via summariser |
| Matching implied-chord rhythm to metre gave no detection advantage; 4/4 was consistently easier than 3/4 | 13-note melodies in 3/4 and 4/4 | Not in abstract | [Smith & Cuddy 1989, JEP:HPP 15](https://pesquisa.bvsalud.org/bvsespana/resource/es/mdl-2527955) | MEASURED | Abstract, via summariser |
| Raters agreed more on harmonic accents (0.49) than metrical (0.27) or melodic (0.37) | 239 sonorities | 16 musicians | [Bisesi, Friberg & Parncutt 2019, Front. Psychol. 10:317](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2019.00317/full) | MEASURED | Full text, via summariser |
| Tension fell with lower note-onset rate or tempo; harmony acted through tonal tension; harmonic rhythm was not a tested feature | 207 stimuli | 2,661 web + 33 lab | [Farbood 2012, Music Perception](https://bpb-us-e1.wpmucdn.com/wp.nyu.edu/dist/f/11865/files/2020/08/Farbood_2012_Musical_Tension.pdf) | MEASURED | Full text, via summariser |
| Beats run about 500 to 1500 ms; tempo judgments follow surface note rate | 4/4 tests | 24, 12, 19 | [London 2011, EMR 6](https://cdn.carleton.edu/uploads/sites/721/2021/12/London-2011-Tactus-vs-Tempo.pdf) | MEASURED and THEORY | Full text, via summariser |
| Typical chord lasts about 2 seconds whatever the tempo (4/4 only) | 974 songs | 974 | de Clercq 2022/23, in the chords-by-section report | MEASURED | Via summariser |

OUR INFERENCE: seconds, not bars, is probably the right unit. A slow 3/4 bar at 100 bpm lasts 1.8 s, so two bars on one chord is 3.6 s and four bars about 7 s. A fast waltz felt one beat to the bar can hold a chord for two bars at about 2 s. A bars-only rule would misjudge slow 3/4.

No experiment was found that varies harmonic rhythm alone and measures liking, tension or boredom, or that tests 3/4 hypermetre, harmonic stasis, or acceleration toward a cadence perceptually.

### Reward: moderate uncertainty, mostly met

| Finding | Measured on | N | Link | Label | Read how |
|---|---|---|---|---|---|
| Pleasure peaked at low uncertainty with high surprise, and at high uncertainty with low surprise; amygdala, hippocampus and auditory cortex tracked the interaction | Chord progressions modelled on about 80,000 chords from 745 Billboard songs, melody and lyrics removed | fMRI N not obtained | [Cheung et al. 2019, Current Biology (Cambridge page)](https://cms.mus.cam.ac.uk/publications/cheung-uncertainty-surprise/); [MPI CBS press page](https://www.cbs.mpg.de/music-pleasure-in-pop-songs) | MEASURED | Abstract and press page only; main text and supplement blocked |
| Standardised effects on pleasantness: surprise −0.31, uncertainty −0.14, interaction −0.10 to −0.12, sensory dissimilarity +0.19; stimuli one chord every 2.4 s | Reanalysis of the 2019 ratings, 30 progressions | 39 | [Cheung et al. 2024 (MPG PDF)](https://pure.mpg.de/pubman/item/item_3558121_1/component/file_3558256/Cheung_2023.pdf) | MEASURED | Full text, via summariser; not an independent replication |
| Liking against surprise is an inverted U; seven back-to-back repeats lower liking (boredom) | 55 melodies; 12 melodies | 43; 27 | [Gold et al. 2019, J Neurosci](https://pmc.ncbi.nlm.nih.gov/articles/PMC6867811) | MEASURED | Full text, via summariser |
| The saddle replicated in liking; the most surprising events were disliked even at low uncertainty | 50 melodies, fMRI | 24 | [Gold et al. 2023, Front. Neurosci.](https://frontiersin.org/journals/neuroscience/articles/10.3389/fnins.2023.1209398/pdf) | MEASURED | Full text, via summariser |
| Standard chord-sequence models remove exact chord repeats before modelling | 1,022 classical, 739 Billboard, 1,186 jazz pieces | Corpora | [Harrison & Pearce 2018, arXiv 1807.00790](https://export.arxiv.org/pdf/1807.00790) | MEASURED | Full text, via summariser |

OUR INFERENCE: a two-bar verse loop drives the within-song model to the low-surprise, low-uncertainty corner, which the saddle does not reward and the repetition data link to boredom. A model that merges repeated chords cannot see a chord held still, so the engine needs a second, bar-by-bar stream that keeps repeats. No published "good" entropy profile for a verse or a chorus exists, so targets should come from our own real 3/4 songs.

### Craft and generators: slower verses, faster cadences, a ceiling

| Rule or finding | Source | Label | Read how |
|---|---|---|---|
| Keep a progression but change chords more or less often than in the section before (example: one chord per bar in a verse, two in its chorus) | [Stolpe, Berklee Online](https://online.berklee.edu/takenote/8-tools-to-richer-chord-progressions/) | THEORY | Via summariser |
| The pre-chorus speeds up the harmony away from tonic | [Open Music Theory, verse-chorus form](https://viva.pressbooks.pub/openmusictheory/chapter/verse-chorus-form/) | THEORY | Via summariser |
| The sentence: an opening that prolongs tonic, then a continuation that speeds the harmony toward the cadence (example: one chord per bar for six bars, then two per bar) | [Open Music Theory, the sentence](https://hybrid-pedagogy.github.io/openmusictheory/sentence.html); [UC Irvine handout](https://music.arts.uci.edu/abauer/5.3/downloads/Theme_Form.pdf) | THEORY | Via summariser |
| Changing chord on every beat throughout tends to sound hymn-like | [Hoadley teaching page](https://www.rhoadley.myzen.co.uk/courses/seminars/sem/sem_harm_rhythm.html) | THEORY | Via summariser |
| A melody harmonizer overused three chords until chord-function prediction and rarer-chord weighting brought chord entropy to the human level (1.29 vs 1.28) | [Yeh et al., arXiv 2001.02360](https://arxiv.org/pdf/2001.02360) | MEASURED | Via summariser |
| The opposite failure: a jazz generator's unique chord trigrams ran 72.6 to 81.2% against 40.4% in real jazz | [Wu & Yang 2020, Jazz Transformer](https://ar5iv.labs.arxiv.org/html/2008.01307) | MEASURED | Via summariser |
| No published generator evaluation measures harmonic rhythm or works in 3/4, 6/8 or 12/8 | Search of ISMIR and arXiv generator papers | Gap | — |

Most craft books (Pattison, Webb, Perricone, Citron, Davis, Murphy, Hooktheory I/II, Piston, Aldwell and Schachter, Caplin) were behind paywalls and not read; copies that looked pirated were left unopened. Nothing citable turned up on Viennese, country, Irish, gospel 12/8 or musical-theatre waltz habits.

## Suggestions for the maintainer

These are notes-only measures to set down in a PREDICTION file before any count is joined, by the project's rules (split halves by hash, power stated first, pass level .05/K, marks never rewritten). Real data: the 3/4 verse and chorus clips in `Hooktheory_Raw.json.gz` (283 verse and 235 chorus-family clips, 111 songs with both; research use only), plus the 341 real 3/4 songs already used. The DCML Choro valsas and Distant Listening 3/4 movements (A/B/C parts) can stand in for long-section tests. All thresholds below are for the data to set, not for us to guess.

The suggested order: first a diagnostic count comparing real 3/4 verses with the engine's 3/4 verses (no engine change), then, only for measures that separate them, an engine form behind a switch, judged by the existing clean and whole-engine reading.

- **RV1.1 Beat-one change share.** The share of bars in a verse's first 8 whose beat 1 brings a new chord. Supported if real 3/4 verses score well above the engine's; refuted if they score as low.
- **RV1.2 Seconds per chord.** Mean and longest chord length in seconds, using the clip's tempo, split into slow and fast 3/4. Supported if real verses keep chords near a stable span in seconds across tempi; refuted if they keep a fixed number of bars per chord whatever the tempo. If supported, any engine rule should be written in seconds.
- **RV1.3 Longest still span.** The longest run of bars without a chord change, with an opening tonic counted separately. Supported if real verses show a clear upper bound the engine's verses exceed; refuted if 4-bar holds are common in real verses.
- **RV1.4 Cadential speed-up.** Chord changes in bars 7 and 8 against bars 1 and 2, paired within each verse. Supported if real verses are faster at the end and the engine's are not; refuted if real pop verses show no speed-up (then it is a classical habit, not a pop one).
- **RV1.5 Early break.** When bars 1 and 2 return as bars 3 and 4, how often bars 5 and 6 differ. Supported if real verses almost always break by bar 5; refuted if all four two-bar units often repeat.
- **RV1.6 Compensating motion.** Bass pitch changes and note onsets per beat while a chord is held two bars or more, against where chords change. Supported if real songs move the bass or get busier under held chords and the engine does not; refuted if there is no difference. This tells us whether a held chord is allowed when something else moves.
- **RV1.7 Two predictability streams.** Under a chord model trained on held-out real 3/4 songs: entropy and surprise per section with repeated chords merged, and the surprise of each bar-by-bar repeat with repeats kept. Supported if engine verses fall below the 10th percentile of real verses while engine choruses sit inside the middle half; refuted if engine verses sit inside the real range, which would make the fault one of timing, not predictability.
- **RV1.8 Boundary surprise.** Surprise of the first chord of a new section against that section's mean. Supported if real songs spike at boundaries and the engine does not; refuted if real songs show no spike.
- **RV1.9 A ceiling as well as a floor.** Distinct chords and unique two-bar units in the first 8 bars, with an upper bound taken from real verses, and a check that chords do not change on every beat across most of a section outside hymn style. This guards against fixing stillness by making verses restless.

OUR INFERENCE on sizes: with 275 real 3/4 verse clips of 8 bars or more, the real side of each comparison has power to spare; the limit is the number of engine verses the maintainer can generate fresh, which the PREDICTION file should state.

## Gaps

The Cheung 2019 main text and supplement (fMRI N, whether repeats were merged); Dawe et al. 1994 and 1995; London's *Hearing in Time* on 3/4 against 6/8; Lerdahl and Krumhansl 2007; Caplin and Rothstein on acceleration toward cadence; Chmiel and Schubert 2017; any experiment that varies chord-change rate or progression repetition and measures liking. Nothing was found anywhere on harmonic rhythm in 3/4, 6/8 or 12/8, or on verse against chorus pacing in perception.
