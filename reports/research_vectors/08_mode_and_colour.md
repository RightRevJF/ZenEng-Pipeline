# Research vector 8: mode and harmonic colour

29 November 2026. Research only: no song was analysed, nothing in the engine was touched. Items are numbered RV8.k. Builds on vectors 1 to 7 in this folder.

## For Jason

How much minor a style uses varies enormously, from about 1.5 percent of tunes in one hymnal to over half of Top 40 hits in the late 2000s, so the engine should take its mix of major and minor from the style it is writing in, not from one rule. The link between major and happy, minor and sad looks largely learned: in Papua New Guinea it was close to zero for listeners with little Western music and grew with hymn singing, and children only start using it at about six to eight years old, after tempo. People enjoy sad songs mainly because the songs move them: in a study of 308 listeners, feeling moved fully explained the link between sadness and liking, and what sad music most often brings is nostalgia and peace, not sadness itself. Single chords carry their own colours (minor and major-seventh chords rate highest for nostalgia, dominant sevenths for tension), and familiarity does much of the work in what sounds pleasant. In rock, the flattened seventh chord is the commonest borrowed chord, and verses and choruses use major and minor in the same proportion, so "minor verse, major chorus" is not the norm.

## Why this vector

Mode was the strongest emotion cue in vector 3, and the engine chooses a key, a mode and a chord palette for every song, sacred and secular. This vector asks how often real styles use major, minor, modes and borrowed chords, what mode and chord colour do to feeling and how universal that is, and why sad-sounding music gives pleasure.

Labels: MEASURED, THEORY, OUR INFERENCE. Every source was read through a summarising fetch tool, several only as abstracts or press releases (marked); check figures against the originals before they enter a rule. Notes (outside the repository): `/home/claude/research_notes/Mode and harmonic colour/` (`mode_corpora.md`, `mode_emotion.md`, `chord_quality.md`).

## What the evidence says

### How often styles use major, minor, modes and borrowed chords

| Finding | Measured on | N | Link | Label | Read how |
|---|---|---|---|---|---|
| Major share of Top 40 hits fell from 85.0% (1965 to 69) to 42.5% (2005 to 09); major hits slowed 6.3 bpm a decade, minor 3.7 | Billboard year-end Top 40, mode hand-coded | 1,010 | [Schellenberg & von Scheve 2012](https://sites.utm.utoronto.ca/sites/sites.utm.utoronto.ca.glenn_website/files/download/SchellenbergVonScheve2012.pdf) | MEASURED | Via summariser |
| Automatic key data showed only a very slight major decline, 1960 to 2013 | Echo Nest | About 18 million | [furia.com blog](https://furia.com/log/388) | MEASURED (blog; chart only) | Via summariser |
| User-labelled keys: major 50.9%, minor 36.8%, Mixolydian 5.5%, Dorian 4.4%, Phrygian 1.4%, Lydian 0.8% | Hooktheory TheoryTab | 81,418 entries | [Hooktheory key popularity](https://hooktheory.com/cheat-sheet/key-popularity) | MEASURED | Via summariser |
| Classical 1750 to 1900: 71% major, 25% minor | Random sections | 750 | [Horn & Huron 2015, MTO](https://mtosmt.org/issues/mto.15.21.1/mto.15.21.1.horn_huron.html) | MEASURED | Via summariser |
| 5 of 340 hymns in minor (about 1.5%); G the commonest key (22.4%) | LDS 1985 hymnal | 340 | [hymnstats](https://hymnstats.joeystanley.com/posts/key_signatures) | MEASURED (one hymnal) | Via summariser |
| Rock chord roots: I .328, IV .226, V .163, bVII .081, vi .072, bVI .040, II .036, bIII .026; bVII in 37 of 99 songs; flat-side chords almost absent in the 1950s; all chords 75.8% major, 23.4% minor | RS 5x20 | 99 songs | [de Clercq & Temperley 2011](https://rockcorpus.midside.com/2011_paper/declercq_temperley_2011.pdf) | MEASURED | Via summariser |
| Major and minor chord shares do not differ between verse and chorus (about 80/20 in both) | RS 200 | 135 and 108 | [de Clercq 2017](https://www.midside.com/publications/declercq_2017_jmt.pdf) | MEASURED | Via summariser |
| In Sacred Harp minor tunes the dominant role falls to III, v and VII, never a major V; singers raise the printed sixth | Shape-note hymnody | Tunes not stated | [Kelley](https://robertkelleyphd.com/home/ShapeNoteMusic/ACorpusBasedModelOfHarmonicFunctionInShapeNoteHymnodyPaper.pdf); [shapenote.net](https://shapenote.net/dorian-aeolian.htm) | MEASURED (model); THEORY | Via summariser |
| Dominant-seventh harmony fell about 75% from 1960 to 2009; minor-seventh harmony more than doubled 1967 to 1977 | Billboard Hot 100, chord topics from audio | 17,094 songs | [Mauch et al. 2015, Royal Society Open Science](https://pmc.ncbi.nlm.nih.gov/articles/PMC4453253) | MEASURED | Via summariser |
| English folk about two thirds major, one third Mixolydian, Dorian and Aeolian | Sharp's collection | No count | [Sharp 1907](https://www.morrissey.unibe.ch/arcpod/Lecture_SSF_SS19/04_Sharpe_1907_English_Folk_Scales.pdf) | THEORY (estimate) | Via summariser |

### What mode does to feeling, and how universal it is

| Finding | Measured on | N | Link | Label | Read how |
|---|---|---|---|---|---|
| Choosing the major cadence as happier: about zero for listeners with little Western exposure, about 1 for hymn-singing groups (whose hymnals are 86 to 92% major chords), 3.5 for Sydney non-musicians, 9.0 for musicians (logits) | Papua New Guinea and Sydney | 170 + 79 | Smit et al. 2022, PLOS ONE, "Emotional responses in Papua New Guinea show negligible evidence for a universal effect of major versus minor music" | MEASURED | Via summariser |
| Mode changed valence for UK listeners but not for Kho or Kalash listeners | Harmonised melodies, Pakistan and UK | 101; 34; 34 | Athanasopoulos et al. 2021, PLOS ONE | MEASURED | Via summariser |
| Mafa listeners recognised happy, sad and scary above chance, but the mode effect was much weaker than for Westerners and tempo did more | Western excerpts | 21 | Fritz et al. 2009, Current Biology | MEASURED | Press release and supplement |
| Children use tempo before mode; mode from about 6 to 8 years | Developmental studies | — | Dalla Bella et al. 2001; Gerardi & Gerken 1995 | MEASURED | Abstracts |
| Tempo outweighed mode on happy and sad (ηp² .83 against .62); mode alone did not change liking; conflicting cues (fast minor, slow major) raised mixed happy-sad feelings | Manipulated excerpts | 49; 80 | Hunter, Schellenberg & Schimmack 2008, 2010 | MEASURED | Via summariser |
| Mode brightness ran roughly Ionian, Lydian and Mixolydian, Dorian, Aeolian and Locrian; Phrygian less dark than Aeolian | Mode and tempo manipulated | 24 to 30 per group (paper inconsistent) | Ramos, Bueno & Bigand 2011 | MEASURED | Via summariser |
| Seven origins of major-minor meaning weighed, none favoured; subdued speech uses more small pitch steps (75% under 200 cents) than excited speech | Review; speech corpus | — | Parncutt 2014; Bowling et al. 2012 | THEORY; MEASURED | Via summariser |

### Why sad music pleases

| Finding | Measured on | N | Link | Label | Read how |
|---|---|---|---|---|---|
| Being moved fully mediated the link from sadness to liking (indirect 0.30, direct −0.04); liking correlated .69 with being moved, .22 with sadness | Sad music excerpts | 308 | Vuoskoski & Eerola 2017, Frontiers | MEASURED | Via summariser |
| Sad music most often brings nostalgia (76%), peacefulness (57.5%), tenderness (51.6%); sadness itself 44.9% | Survey | 772 | Taruffi & Koelsch 2014, PLOS ONE | MEASURED | Via summariser |
| Liking sad music went with Openness, Fantasy and Empathic Concern (r .21 to .28) | Survey | 148 | Vuoskoski et al. 2012 | MEASURED | Via summariser |
| The prolactin account of sad-music pleasure failed its one direct test | Hormone assay | 39 | Ladinig et al. 2021 | MEASURED (against Huron 2011, THEORY) | Abstract |

No controlled study of minor-key hymns or lament was found, and no experiment on borrowed chords (such as the minor iv in a major key) and bittersweet or nostalgic feeling.

### Chord colour and consonance

| Finding | Measured on | N | Link | Label | Read how |
|---|---|---|---|---|---|
| Isolated chords carry distinct emotions; nostalgia highest for minor, minor-seventh and major-seventh chords; dominant sevenths most tension; listener background mattered little | 14 chords | 269 | [Lahdelma & Eerola 2016](https://dro.dur.ac.uk/13638) | MEASURED | Abstract and authors' restatement |
| Chord type strongly affected consonance, pleasantness, stability and relaxation; musicians rated major-seventh chords less stable and separated consonance from pleasantness | 12 chord types, including a suspended triad | 33 | [Arthurs, Beeston & Timmers 2018](https://eprints.whiterose.ac.uk/118147/1/Arthurs-et-al-2017.pdf) | MEASURED | Via summariser |
| Pleasantness tracked consonance (r .87 to .96) and familiarity (r .66); tension tracked consonance whatever the listener's training or familiarity | Intervals and chords | 407; 392 | [Lahdelma & Eerola 2020, Sci. Rep.](https://www.nature.com/articles/s41598-020-65615-8) | MEASURED | Via summariser |
| Tsimane' listeners showed no consonance preference; preference grew with Western exposure and training; dislike of roughness held in every group | Pleasantness ratings | Over 100 Tsimane' | [MIT press release](https://news.mit.edu/2016/music-tastes-cultural-not-hardwired-brain-0713); [McPherson et al. 2025](https://mcdermottlab.mit.edu/papers/McPherson_etal_2025_global_integration.pdf) | MEASURED | Press release; lab PDF |
| Musical sophistication raised liking for jazz-style chords (r .51) | 80 chords from real repertoire | 30 | [Popescu et al. 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6355932/) | MEASURED | Via summariser |

## Suggestions for the maintainer

All notes-only, each to be set down in a PREDICTION file before any count. Real data: the Hooktheory clips (user-labelled keys and modes), the RS200 and McGill Billboard sets, the Open Hymnal, and the Nottingham and Essen tunes.

- **RV8.1 Mode mix by style.** Share of the engine's songs in major, minor and each mode, against the target style's real share. Supported if real styles differ widely (hymn about 95% or more major, pop and rock about half to two thirds major with a few percent Mixolydian and Dorian) and the engine matches its style; refuted if one mix fits all.
- **RV8.2 Flat-side chords by style.** Share of chords on bVII, bVI and bIII. Supported if rock-style real songs sit near 8, 4 and 3% and 1950s or hymn styles near zero; set the engine's palette per style.
- **RV8.3 No minor-verse rule.** Major and minor chord share by section. Supported (for not adding such a rule) if real songs show no section difference, as RS200 does; the section differences to reproduce are tonic share, chord length and chorus openings off I (vectors 1 and 7).
- **RV8.4 Minor dominants by style.** In minor tunes, v, VII and III against major V before i. Supported if folk and shape-note styles avoid the raised leading tone while hymn and classical minor keep it.
- **RV8.5 Major IV before a section-final I.** Major IV against minor iv in rock-style plagal closes. Supported if minor iv is rare there.
- **RV8.6 Key does not change scores.** Transpose each song to all twelve keys and rescore. Any score that changes beyond range and singability points to a fault in the scoring.
- **RV8.7 Colour-chord budget.** Share of time on non-triad chords (sevenths, added notes, suspensions) per song and style. Supported if real styles sit in distinct bands (hymn mostly triads and V7, contemporary worship and jazz far more); set the engine's band per style.
- **RV8.8 Familiarity as part of pleasantness.** A chord-type familiarity score from the style's own corpus, alongside a consonance score. Report them apart; the engine's style models already carry the first.
- **RV8.9 Mode against tempo, no fixed link.** Real songs show only a weak, era-dependent link between minor and slow; a "minor means slow" rule would not be supported.
- **RV8.10 Lament and mixed feeling, counted first.** Lowered-degree share (flat 3, 6, 7), small-step share, and mode-tempo conflict, as descriptive measures by style and section. The listener evidence links sad material to liking through being moved, but no study tests these from the notes, so they should stay as descriptions, not targets.

## Gaps

Folk mode counts (Bronson, Essen, Sharp's Appalachian tunes); Hooktheory borrowed-chord shares; a minor-hymn count for a Presbyterian hymnal (Glory to God); absolute-key emotion; any experiment on borrowed chords and bittersweet feeling; any controlled study of minor-key sacred song or lament; the Eerola et al. 2018 integrative review; Huron 2011; Burgoyne's thesis tables of chord-quality shares; any measured study of the suspended-fourth resolution.
