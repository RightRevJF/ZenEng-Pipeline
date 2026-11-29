# Research vector 10: words and melody beyond stress

29 November 2026. Research only: no song was analysed, nothing in the engine was touched. Items are numbered RV10.k. Builds on vectors 1 to 9 in this folder and on vector 4's stress findings.

## For Jason

The music carries most of a song's feeling, and the words mostly strengthen sad and solemn readings rather than happy ones; when words and music disagree, listeners mostly feel what the music says. In languages where pitch changes a word's meaning, composers mostly follow one rule, "don't move against the word": in Cantonese pop only about 5 percent of steps go the opposite way to the spoken tone. No one has measured the same thing for English, so it is an open question the engine could be the first to count. Sung words are misheard about a quarter of the time, against under 4 percent when spoken, and the risks are known: several notes on one syllable, a stressed syllable off the beat, unfamiliar or old-fashioned words, and very high notes. The vowel blurring singers worry about starts around the B above middle C's octave, above a congregation's comfortable top, so it matters for descants and solos more than for the people in the pews. A tune gives the best help to remembering words when the same simple melody returns for every verse, which is what hymns already do.

## Why this vector

The engine writes melodies to Jason's lyrics and runs mouth tests before writing music. Vector 4 covered stress on beats. This vector looks at the rest of the fit between words and notes: whether melody follows the pitch shape of speech, which syllables and vowels suit high and long notes, how well sung words are understood, how lyric and music feeling combine, and whether melody helps words stick.

Labels: MEASURED, THEORY, OUR INFERENCE. Every source was read through a summarising fetch tool, several only as abstracts or second-hand (marked); check figures against the originals before they enter a rule. Notes (outside the repository): `/home/claude/research_notes/Words and melody/` (`intonation_intelligibility.md`, `vowels_singability.md`, `lyric_music_fit.md`).

## What the evidence says

### Melody and the pitch of speech

| Finding | Measured on | N | Link | Label | Read how |
|---|---|---|---|---|---|
| Cantonese pop: 77% of melody steps move the same way as the spoken tone, 5% the opposite way; Mandarin pop on the same melodies: 38% and 25% | 8 songs | About 1,720 and 1,644 transitions | [Kirby 2023](https://www.phonetik.uni-muenchen.de/~jkirby/docs/kirby2023comparative.pdf) | MEASURED | Via summariser |
| Opposite-direction settings are rare across tone languages (Cantonese 3.3%, Thai 4.3%, Dinka 7.7%, Tommo So about 4%), while same-direction settings vary more (47 to 83%); "avoid contrary" is the core constraint | Pop and traditional songs | 3 to 30 songs per language | [Ladd & Kirby 2018](https://www.phonetik.uni-muenchen.de/~jkirby/docs/ladd2018tone.pdf); [McPherson 2019](https://par.nsf.gov/servlets/purl/10166947) | MEASURED (some % our arithmetic); THEORY | Via summariser |
| Matching is stricter inside words and near line ends; contrary settings cluster at phrase boundaries | Tommo So; Cantonese | — | Same | MEASURED | Via summariser; Cantonese second-hand |
| English speech varies its pitch steps more than French; English instrumental themes show the same direction, much more weakly | 40 sentences; 316 themes | — | [Patel, Iversen & Rosenberg 2006, JASA](https://static1.squarespace.com/static/61509123dbba3159acb3709f/t/6150933a0580ec088002145b/1358331474237/Patel2006-LanguageMelodyUKFrance.pdf) | MEASURED | Via summariser |
| Arch and falling phrase shapes are commonest in folk song; final notes about 1.7 times as long as others | Essen folk phrases | 52,899; 36,313 | [Tierney, Russo & Patel 2011, PNAS](https://pmc.ncbi.nlm.nih.gov/articles/PMC3174665) | MEASURED | Via summariser |
| Melodic contours may not cluster into neat types; earlier type counts may reflect a parameter choice | Several corpora | — | [Cornelissen et al., arXiv 2604.13119](https://arxiv.org/html/2604.13119v1) | MEASURED (preprint) | Via summariser |

No study was found that measures how often English song melody follows the spoken contour of its words, or whether following it helps listeners.

### Understanding sung words, and singability

| Finding | Measured on | N | Link | Label | Read how |
|---|---|---|---|---|---|
| Sung words misheard 26.3% of the time against 3.6% spoken; melisma raised errors to 31.4%; vowels drift toward neutral | Words in carrier phrases | 20 listeners, 2,539 trials | [Collister & Huron 2008, EMR](https://d-scholarship.pitt.edu/19444/1/EMR000050a%2DCollister%2DHuron.pdf) | MEASURED | Via summariser |
| Recognition: familiar words 81% against archaic 41%; stress on the beat 85% against 75%; one note per syllable 84% against 77% melisma; a word rhyming with the previous one 65% against 74% | Sung phrases | 27 listeners | [Johnson, Huron & Collister 2014, EMR](https://core.ac.uk/download/20329824.pdf) | MEASURED | Via summariser |
| At 880 Hz /i a u/ were identified 81 to 87% of the time, /e ø o/ 18 to 30%, falling to chance by 988 Hz; measured vowel loss begins around 500 to 550 Hz | Trained talkers | 3 talkers, 21 listeners | [Friedrichs et al. 2017, JASA](https://discovery-pp.ucl.ac.uk/1571133/1/Friedrichs2017JASA_AcceptedManuscript.pdf); Deme | MEASURED | Via summariser |
| Occasional singers' intervals are off by about 0.6 semitone (professionals 0.3); faster tempo lowers accuracy; at a slow tempo most improved | Untrained adults | 62 | Dalla Bella et al. 2007, via [Berkowska & Dalla Bella 2009](https://pmc.ncbi.nlm.nih.gov/articles/PMC2865000) | MEASURED | Second-hand |
| About 13% of people are poor-pitch singers; untrained singers shrink intervals; singing with words is less accurate than on a syllable | Untrained adults | 79; about 50 | Pfordresher & Brown 2007; [Berkowska & Dalla Bella 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3799299) | MEASURED | Second-hand; via summariser |
| Upward minor sixths and octaves are sung flat; phrase starts about 21 cents flat | Amateur singers | 24 singers, 4,789 notes | [Mauch, Frieler & Dixon 2014, JASA](https://webspace.eecs.qmul.ac.uk/s.e.dixon/pub/2014/JASA_136_1_401_1.pdf) | MEASURED | Via summariser |
| The text's climax should coincide with the melody's (highest or longest note); mostly stepwise | Hymn-tune writing guide | — | [Hopp, Reformed Worship](https://reformedworship.org/resource/writing-hymn-tunes) | THEORY | Via summariser |
| Naturally longer syllables land in heavier metrical positions | English pop | 2,371 songs | Ryan 2022 | MEASURED | Abstract only |

OUR INFERENCE: measured vowel loss starts around B4 to C♯5, above Kuhn's congregational comfortable top (G4), so vowel choice on top notes is a comfort question for congregations (unmeasured) and an intelligibility question for descants, solos and choir sopranos. The craft rules about open vowels on high or long notes could not be confirmed from a primary text.

### Lyric and music feeling, and memory

| Finding | Measured on | N | Link | Label | Read how |
|---|---|---|---|---|---|
| Lyrics strengthened sad and angry readings and weakened happy and calm ones; melody had the stronger effect | Matched and mismatched pairings | Not found | Ali & Peynircioğlu 2006, Psychology of Music | MEASURED | Abstract only |
| Happy music felt happier without lyrics; sad music with lyrics engaged emotion areas more | Self-chosen excerpts, fMRI | 15 | [Brattico et al. 2011](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2011.00308/full) | MEASURED (different pieces in the two conditions) | Via summariser |
| Sad lyrics on happy music: felt happiness the same as the music alone | 2 songs | 53 | Mori & Iwanaga, via [BPS digest](https://bps.org.uk/research-digest/when-you-set-sad-lyrics-against-happy-music-music-wins) | MEASURED | Digest only |
| Lyrics raised sadness and nostalgia for fado listeners, not for Swedish listeners; lyrics on screen worked as well as sung; lyrics were 4% of emotion causes in one Swedish sample and 91% in a fado study | Fado and Swedish folk song | 50 | [Barradas & Sakka 2022](https://digituma.uma.pt/bitstreams/ec892256-fb0f-47be-88c3-7e232fbefc8a/download) | MEASURED (two figures second-hand) | Via summariser |
| Negative words fall on weaker beats and shorter notes; pitch effects under a semitone fail correction for 1,020 tests | 1,895 lead sheets, 205,724 words | Corpus | Sun & Cuthbert, EMR; [Hansen 2018 critique](https://core.ac.uk/download/201023771.pdf) | MEASURED | Via summariser |
| The same melody on every verse gave the best text recall; a different melody per verse was worse than speech | 4 experiments | Not seen | Wallace 1994, via [Ludke et al. 2014](https://ferreiralab.faculty.ucdavis.edu/wp-content/uploads/sites/222/2015/05/Ludke-et-al.-2014_SingingForeignLanguage_Mem-Cog.pdf) | MEASURED | Second-hand |
| The sung-recall advantage vanished when sung and spoken rates were equal; singing an unfamiliar song back cost word recall | Lyrics | 78; 36 | Kilgour et al. 2000; Racette & Peretz 2007 | MEASURED | Abstracts |
| Singing beat speaking for producing and recalling foreign phrases (d 0.75, 0.95) | Hungarian phrases | 60 | Ludke et al. 2014 | MEASURED | Via summariser |

No measured study was found of word painting (rising on "heaven", falling on "grave") improving liking or recall, nor any empirical study of hymn text-tune fit.

## Suggestions for the maintainer

All notes plus the lyric, each to be set down in a PREDICTION file before any count. Real data: the Open Hymnal (public-domain words and tunes, strophic, so every verse puts different words on the same notes), the Hooktheory clips with lyrics where present, and any lyric-aligned set the project holds.

- **RV10.1 A contrary-contour count for English.** For each syllable pair, compare melody direction with the direction of a spoken pitch contour of the line (from a speech-synthesis or rule-based reading), split into within-word and across-phrase. Supported if real songs and hymns set contrary motion well below a shuffled-melody baseline, most strictly inside words and near line ends; refuted if at chance. No one has published this for English.
- **RV10.2 A within-word contrary flag.** Any word of two or more syllables whose melody runs opposite its spoken shape. Supported if rarer than chance in real songs; then it belongs in the mouth tests.
- **RV10.3 Statement lines end down and long.** A falling final move with the longest note last. Supported if real lines do so above chance (folk final notes about 1.7 times as long). Question lines should be recorded but not given a rising rule, since no preference was found.
- **RV10.4 The key word on the peak.** The line's main accented or key word on or rising to the local melodic peak, and the text's climax at the melody's highest or longest note. Supported if real songs and hymns align above chance.
- **RV10.5 A word-intelligibility risk score.** Penalties for melisma, stressed syllables off the beat, archaic or rare words, back-to-back rhyming key words, and key words above about C♯5. Report it per line; the published costs (about 7 points for melisma, 10 for stress mismatch, 40 for archaic words) give the weights to test.
- **RV10.6 Vowels on peak notes, by voice part.** Open, mid or closed vowel on each line's peak note, in every stanza of strophic hymns. Supported (as a craft rule) if well-used tunes carry open vowels on peaks more often than the texts' overall rate; for descant and soprano lines at or above about C5, flag pure "ay" and "oh" vowels on held notes.
- **RV10.7 Hard intervals for amateurs.** Upward leaps of a minor sixth or more, especially onto stressed or long syllables, and high or leaping phrase openings after a rest. Supported if congregational tunes in the Open Hymnal avoid them more than art songs do; then the congregational forms should limit them.
- **RV10.8 Syllable rate.** Syllables per second at the marked tempo, by form. Report against real congregational tunes; amateur accuracy falls as rate rises.
- **RV10.9 Same tune across verses.** For strophic forms, keep the tune identical across verses, since that gives the best recall of words; record variation between verses as a deliberate choice.
- **RV10.10 Lyric and music feeling, as a flag only.** Mark lines where the lyric's feeling opposes the music's cues (mode, tempo, register). Felt emotion follows the music, and lyrics add most to sad and solemn readings; the flag should tell the writer, not change the music.

## Gaps

Any measured contour-following rate for English song; Wong and Diehl 2002 and Schellenberg's tone-tune dissertation at first hand; Yoruba and Zulu figures; any measured study of vowel choice and untrained singers' ease on high notes; Pattison, Wren and choral diction manuals (paywalled books); any study of word painting's effect; any empirical study of hymn text-tune fit; the share of syllabic against melismatic setting in hymnals and pop.
