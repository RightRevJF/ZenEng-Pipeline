# Research vector 15: writing for the voice

29 November 2026. Research only: no song was analysed, nothing in the engine was touched. Items are numbered RV15.k. Prompted by the new voice editions in `songs/engrave_song.py` (`--transpose N`). Builds on vectors 3, 10, 11 and 13 in this folder. Not medical advice.

## For Jason

Hit melodies are not getting much higher, whatever the headlines say: across almost 146,000 recordings from 1955 to 2010, the singer's average pitch rose only about half a semitone in all, and pop on its own showed no trend; what has changed is that melodies have narrowed, with the core of a Billboard section melody shrinking from about 7 semitones to about 5.5. The usual advice for moving a song between a man's and a woman's voice is a fifth (7 semitones), not an octave, and listeners can barely tell a song moved one semitone from the original, so voice editions have room to fine-tune. The well-known "break" points for each voice type are a teacher's tables rather than measurements; voices actually overlap their registers across a wide band, so the engine should treat the change as a zone. A sung phrase for a congregation is safest at about 8 to 10 seconds before a breath, and a held chest-voice climax above about C for women or E to F for men asks for a trained singer. Leaders tend to choose keys that suit their own voice, and in one study a quarter to two fifths of song choices fell outside the congregation's comfortable range.

## Why this vector

The songwriting window has added voice editions that transpose a whole song. Vectors 3, 10, 11 and 13 set range limits for congregations and for lifts. This vector asks what is known about melody ranges by singer and era, where voices change register and tire, and how keys are chosen for singers.

Labels: MEASURED, THEORY, OUR INFERENCE. Every source was read through a summarising fetch tool, some as abstracts or second-hand (marked); check figures against the originals before they enter a rule. Several primary papers sat behind bot checks or proxy blocks and were not read (see Gaps). Notes (outside the repository): `/home/claude/research_notes/Writing for the voice/` (`melody_ranges.md`, `registers_load.md`, `key_choice.md`).

## What the evidence says

### Melody ranges in real songs

| Finding | Measured on | N | Link | Label | Read how |
|---|---|---|---|---|---|
| Vocal mean pitch rose about 0.96 cents a year 1955 to 2010 (about half a semitone in all); pop alone no significant trend; country +3.99 cents a year, R&B −3.80, rap −6.65; not split by singer sex | Separated vocals, pitch-tracked | 145,912 tracks | [Georgieva, Ripollés & McFee 2024, ISMIR](https://zenodo.org/record/14877317/files/000022.pdf) | MEASURED | Full text |
| The band holding two thirds of a section melody's pitches shrank from about 7 semitones (1950 to 74) to 6 (1975 to 99) to 5.5 (2000 to 22); average interval about 2.3 to 2.0 semitones | Billboard top-5 section melodies | 1,131 melodies, about 366 songs | [BiMMuDa analysis](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11224395/) | MEASURED | Via summariser |
| Pitch spread per section averages 2.99 semitones (SD 1.14); verse and chorus equal | Same dataset | 1,133 melodies | [BiMMuDa, TISMIR](https://transactions.ismir.net/articles/10.5334/tismir.168) | MEASURED | Via summariser |
| Choruses sit slightly higher than verses (direction only) | Billboard mix pitch centre | 649 songs | [Van Balen et al. 2013](https://archives.ismir.net/ismir2013/paper/000180.pdf) | MEASURED | Via summariser |
| Male-lead register "peaked in 1988" | Pandora 1 to 10 score, undisclosed method | 80 songs | [The Pudding 2019](https://pudding.cool/2019/08/register/) | MEASURED (unvalidated) | Via summariser |
| Sung Dutch folk melodies span 12.5 semitones against 15.6 for instrumental ones; Mexican folk vocal lines average 14.3 (8 to 27) | Folk corpora | Corpus-level; 11 | [arXiv 2408.12635](https://www.arxiv.org/pdf/2408.12635) (TheSession screening caution applies, vector 5); [arXiv 2503.24243](https://arxiv.org/html/2503.24243v1) | MEASURED | Via summariser |

The judging-research window has already counted chorus against verse pitch on the Hooktheory clips (`coord/judging_research.md`, 749.284), which gives the size the literature lacks.

### Registers, breath and load

| Finding | Measured on | N | Link | Label | Read how |
|---|---|---|---|---|---|
| Standard passaggio tables (for example soprano E♭4 and F♯5, baritone B♭3 to B3 and E♭4 to E4) are teaching convention | Miller's books | — | [via Wikipedia](https://en.wikipedia.org/wiki/Passaggio) | THEORY | Secondary |
| Chest and falsetto overlap from about A3 to D4 up to F4 to B4 in trained men; overlap 1.5 to 2 octaves in trained singers; only 30% of trained women could swell and fade in chest voice above C5 | Trained singers | 7; 21 | [Henrich Bernardoni, Smith & Wolfe 2014](https://www.phys.unsw.edu.au/jw/reprints/m1m2.pdf); [Lamesch et al. 2012](https://www.lam.jussieu.fr/Membres/Castellengo/publications/2012a-SL-BD-MC-JoV.pdf) | MEASURED | Via summariser |
| In 67 Verdi roles the share of notes above the upper passaggio ran 15 to 35% for tenors, 9 to 26% sopranos, 2 to 11% baritones | Opera scores | 67 roles | [Pizzorni et al.](https://air.unimi.it/retrieve/dfa8b99b-d161-748b-e053-3a05fe0a3a96/manuscript%20VSP%20in%20verdi%27s%20characters.pdf) | MEASURED | Via summariser |
| Tessitura can be measured as pitch weighted by time, with a time and cycle dose per pitch | Method | 1 singer | [Titze 2008](https://www.vocology.utah.edu/_resources/documents/quantifying_tessitura_titze.pdf) | THEORY (+ N = 1) | Via summariser |
| Higher pitch needs more breath pressure; loud high notes are harder late in a phrase; trained singers start phrases at 70 to 80% of lung capacity and end at 30 to 50% | Voice science | 10 trained women | [Sundberg 1992](https://www.speech.kth.se/qpsr/1992/1992_33_1_049-064.pdf); NATS handout | MEASURED (some quoted) | Via summariser |
| Fifteen minutes of choir singing improved a voice-quality index like a warm-up, while self-rated fatigue rose | Choir singers against talkers | 30 | [Meerschman et al. 2022](https://repository.up.ac.za/bitstream/handle/2263/89369/Meerschman_Voice_2022.pdf?sequence=1) | MEASURED | Via summariser |
| Highest comfortable belt about D5 in female music-theatre singers; belt about 112 to 125 dB | Sustained notes | 6 | [Bourne & Garnier 2010](https://core.ac.uk/download/357399072.pdf) | MEASURED | Via summariser |

### Choosing keys for singers

| Finding | Measured on | N | Link | Label | Read how |
|---|---|---|---|---|---|
| Singing familiar pop songs from memory, 81% came within 2 semitones of the recorded key on at least one of two tries; no effect of sex or training | Students | 46 | [Levitin 1994](https://web-archive.southampton.ac.uk/cogprints.org/643/1/pitch.HTM) | MEASURED | Via summariser |
| Listeners picked the original over a copy one semitone off 58% of the time, two semitones off 70% (chance 50%) | TV-theme clips | 48 | [Schellenberg & Trehub 2003](https://sites.utm.utoronto.ca/sites/sites.utm.utoronto.ca.glenn_website/files/download/S%26T2003PsychSci.pdf) | MEASURED | Via summariser |
| Leaders choose songs that fit their own range: a quarter fell outside older adults' range, two fifths outside younger adults' | Song choices (Cevasco 2008) | Not given | [Reformed Worship](https://reformedworship.org/resource/highs-and-lows-singing) | MEASURED | Second-hand |
| A woman leader's key is the man's plus a fifth; man's top held E4, brief G4; woman's held A4, brief C5 | Worship advice | — | [Austin Stone](https://www.austinstone.org/articles/3-points-to-consider-when-choosing-the-key-for-a-worship-song) | THEORY | Via summariser |
| Karaoke advice for opposite-sex songs nets about 8 semitones (four up and an octave down) | Japanese karaoke advice | — | [Utaten](https://utaten.com/karaoke/karaoke-key/) | THEORY | Via summariser |
| Hooktheory's commonest keys C, D, G, A, E; Spotify's G then C; keys that suit guitar and piano together come first (hypothesis) | User transcriptions; algorithmic keys | About 83,000; over 30 million | [Hooktheory](https://hooktheory.com/cheat-sheet/key-popularity); [Hypebot](https://www.hypebot.com/hypebot/2015/05/the-most-popular-keys-of-all-music-on-spotify.html) | MEASURED; THEORY | Via summariser |

No measured data were found on how often or how far karaoke users change key, on key intervals in opposite-sex covers, or on congregational singing by key.

## Suggestions for the maintainer

All computed from the notes and the edition's settings, each to be set down in a PREDICTION file before any count. Where a measure mentions singers' reports, it means live singers, not rendered audio.

- **RV15.1 Editions only move pitch.** Every voice edition keeps the original's span, intervals, section spreads and rhythm; any difference means the transposer changed notes (for example, an octave-displaced phrase) and should be named.
- **RV15.2 Print the compass.** Each edition shows its lowest note, highest note and time-weighted centre by note name, since singers often misjudge their own voice type.
- **RV15.3 Opposite-sex editions by a fifth.** Default male-to-female up 7 and female-to-male down 7 semitones, then fine-tune by one semitone either way to fit the ceiling (one-semitone moves are barely noticed). Check against published multi-key charts of the same songs before fixing 7 against 8.
- **RV15.4 Ceilings per edition.** Male soloist: held notes up to about E4, brief to G4; female: held to about A4, brief to C5; congregation: as RV11.1 and RV13.2. Flag held female notes above D5 in an edition labelled comfortable, and any note above F5.
- **RV15.5 Time in the passaggio zone.** Time-weighted share of the melody between the edition voice type's primo and secondo passaggio, and above the secondo, with rising passes counted apart from falling ones. Report it; congregational editions should sit far below the opera figures.
- **RV15.6 Section spread.** Duration-weighted pitch spread per section; flag sections above about 5.3 semitones (the Billboard mean plus two SDs), and melodies whose whole span exceeds about 17 semitones, since no transposition can fix span.
- **RV15.7 Breath points.** Seconds between breath points at the marked tempo; flag congregational phrases over about 8 to 10 seconds, and climaxes placed late in a long breath.
- **RV15.8 Chest-voice climaxes.** In songs marked for chest or belt delivery, flag sustained female notes above C5 to D5 and male notes above about E4 to F4 as needing a trained singer.
- **RV15.9 Set-level load.** For services or sets, sum the time each edition spends above the comfortable middle across the songs; tiredness builds over a set, not one song.
- **RV15.10 Congregation over leader.** For congregational editions, choose the key from the congregation's window first and the leader's comfort second, since leaders' own-range choices put a quarter to two fifths of songs out of reach.

## Gaps

The J-pop melody-pitch study (IPSJ, proxy refused); Roubeau, Henrich and Castellengo 2009 and Henrich 2006 on registers by sex; Sundberg, Thalén and Popeil 2012 and Bourne and Garnier 2012 on belting; Lamarche's voice range profiles; a measured male belt ceiling; measured lead-vocal pitch by singer sex in hits; country and Sacred Harp tenor-line ranges; Hooktheory or POP909 range statistics; karaoke key-change data (CiNii and J-STAGE not searched).
