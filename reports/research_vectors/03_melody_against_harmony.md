# Research vector 3: melody against harmony

29 November 2026. Research only: no song was analysed, nothing in the engine was touched. Items are numbered RV3.k. Builds on vectors 1 and 2 in this folder.

## For Jason

In real songs only about two thirds to three quarters of the melody sits on notes of the chord underneath, and computer melodies that sit on chord notes more than that are reported as bland or mechanical, so the aim is the human range, not the most fit. A careful 2026 study found that dissonant moments of the ordinary kind (sevenths, suspensions, leaning notes) made music feel more powerful and awe-filled at a small cost in plain pleasantness, and harsh clusters lost both, though nobody has yet tested this by adding or removing those notes from the same song. The claim that leaning notes make people cry still rests on one 1991 survey. How far listeners expect a melody to go next is predicted well by two simple ideas, small steps and turning back after a big leap toward the middle of the tune, plus what they have learned from the music they know. For congregational singing, nearly all untrained adults sing comfortably from the B-flat below middle C up to the G above it, and church writers advise keeping a tune at or below the C above that, with a D for a climax.

## Why this vector

Vectors 1 and 2 looked at chords and at whole-song shape. The engine also writes the melody that sits on those chords, and the moments listeners describe as moving (leaning notes, suspensions, a melody that strains against its chord) live in that relation. This vector asks how melody and harmony relate in real songs, what those relations do to emotion and expectation, and how melody-to-chord fit is measured, with the human baselines.

Labels: MEASURED, THEORY, OUR INFERENCE. Every source was read through a summarising fetch tool, some only as abstracts or second-hand (marked); check figures against the originals before they enter a rule. Notes (outside the repository): `/home/claude/research_notes/Melody against harmony/` (`corpora.md`, `emotion_expectancy.md`, `metrics_and_craft.md`).

## What the evidence says

### How much of a real melody fits its chord

| Finding | Measured on | N | Link | Label | Read how |
|---|---|---|---|---|---|
| Human CTnCTR 0.74, PCS 1.42, MCTD 1.03; every automatic system but one was more consonant (CTnCTR 0.82 to 0.91); the least consonant (a genetic algorithm) was rated the most interesting automatic system | Hooktheory-derived triad lead sheets | 923 test pieces; 202 listeners | [Yeh et al. 2021, JNMR (arXiv 2001.02360)](https://arxiv.org/pdf/2001.02360v3) | MEASURED | Via summariser |
| Human CTnCTR 0.726; all models 0.80 to 0.89, which the authors put down to human sevenths and ninths counting as non-chord tones under a triad scheme | HLSD | 500 test pieces | [Sun et al. 2021](https://arxiv.org/pdf/2010.13468) | MEASURED | Via summariser |
| Ground truth CTnCTR 0.848 | Wikifonia | 515 | [Wu et al., AutoHarmonizer](https://arxiv.org/html/2112.11122v3) | MEASURED | Via summariser |
| Share of melody notes in the chord: human 62.1%; note-in-chord share of time 70.9% (Hooktheory) | Lead-sheet generators | Test sets | [TeleMelody](https://ar5iv.labs.arxiv.org/html/2109.09617); [ReaLchords](https://arxiv.org/pdf/2506.14723) | MEASURED | Via summariser |
| A harmonicity knob tracked fit (r = .90); ratings fell above a setting of 0.6 as output turned bland | Choir generator | — | [DeepChoir](https://arxiv.org/pdf/2202.08423) | MEASURED | Via summariser |
| About one fifth of melody notes are "inflections" (non-chord notes moving by step to a chord note), similar across ten composers | MPB Corpus, Brazilian popular song | 500 songs, 23,447 notes | [arXiv 2608.13842](https://arxiv.org/pdf/2608.13842) | MEASURED | Via summariser |
| 144 of 194 rock songs agree on major or minor between melody and harmony; most of the rest are minor melodies over major harmony; b7 commoner than natural 7 in melodies | RS200 | 194 | [Temperley & de Clercq 2013](https://www.midside.com/publications/temperley_declercq_2013.pdf) | MEASURED | Via summariser |
| "Melodic-harmonic divorce": non-chord tones that do not resolve by step, frequent in rock, mostly in pentatonic verses; choruses tend to lock back on | Rock, analysis | — | [Temperley 2007, Popular Music](https://core-prod.cambridgecore.org/core/journals/popular-music/article/melodicharmonic-divorce-in-rock/33D93CFAE1EDBC800B86318078D35F7C) | THEORY | Abstract only |

Cautions (OUR INFERENCE): CTnCTR counts chord tones plus non-chord tones resolved by a whole step, so it is a ceiling on the plain chord-tone share, and half-step resolutions do not count. PCS scales differ between papers and cannot be compared. Nothing published splits chord-tone share by strong and weak beats, by verse and chorus, or by metre; all datasets are mostly 4/4.

### What melody-chord relations do to feeling

| Finding | Measured on | N | Link | Label | Read how |
|---|---|---|---|---|---|
| Dissonant against consonant excerpts: pleasure 5.74 vs 6.40 (d .55), feeling powerfully moved 6.79 vs 5.79 (d .87), awe 4.68 vs 3.97 (d .62); pleasure flat until cluster-level dissonance; power rose through the level that includes sevenths, ninths, suspensions and appoggiaturas, then fell | 20 existing recordings coded by dissonance level (nothing added or removed) | 50 | [Wilson, Braaten & Coluzzi 2026, Front. Psychol.](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2026.1767623/pdf) | MEASURED | Via summariser; one validation statistic looks implausible, check |
| Feeling moved tracked loudness and roughness, only in joyful excerpts; no note-level features tested | 7 excerpts, continuous ratings | 415 | [Vuoskoski et al. 2022, PLOS ONE](https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0261151) | MEASURED | Via summariser |
| The "appoggiaturas cause tears" claim rests on Sloboda's 1991 survey; two of its tear examples had none; never tested by adding or removing them | Critique | — | [NewMusicBox](https://newmusicusa.org/?p=275769) | THEORY (popular claim) | Secondary |
| Pitch proximity plus reversal (Schellenberg's two factors) explained 68% and 75% of expectancy ratings; a learned statistical model 72% and 83%; combined 84% | Two classic expectancy sets | 24; 20 | [Pearce & Wiggins 2006](https://research.gold.ac.uk/1001/2/COM_2006-Pearce-Wiggins.pdf) | MEASURED | Via summariser |
| Gestalt rules and learned statistics each predicted sung continuations independently (learned stronger, 0.61 vs 0.44); both under-predict a return to the tonic after a cadence-like opening | 45 melody openings | 50 + 50 | [Morgan, Fogel, Nair & Patel 2019, Cognition](https://escholarship.org/content/qt0zd498dt/qt0zd498dt.pdf?t=pufkb7) | MEASURED | Via summariser |
| Leaps away from the melody's middle tend to reverse; leaps toward it tend to continue: regression to the mean, not "reverse after every leap" | Over 3,000 leaps (von Hippel & Huron 2000) | — | [course summary](https://shanahdt.github.io/mus-345-445/emp_methods_workshop/regression_in_music.html) | MEASURED | Second-hand |
| Mode, then tempo, then register; cues add with little interaction and explain 77 to 89% of emotion ratings | 200 factorial versions of 4 pieces | Not in abstract | [Eerola, Friberg & Bresin 2013](https://www.frontiersin.org/articles/10.3389/fpsyg.2013.00487/text) | MEASURED | Abstract only |
| Tempo outweighs mode for happy and sad in simple melodies | Manipulated melodies | Not in abstract | Gagnon & Peretz 2003 | MEASURED (direction only) | Abstract only |
| Learned and sensory expectation each predict chord surprise and pleasantness; learned explains more than twice the surprise variance | Over 1,000 chords, 739 Billboard songs | Not stated | [Cheung et al. 2024](https://cms.mus.cam.ac.uk/publications/cheung-expectations/) | MEASURED | Abstract only |
| Expectancy as stability × proximity × mobility, with three kinds of tension; parameters set by intuition, never tested on listeners | Model | — | Margulis 2005 | THEORY | Via summariser, truncated |

### Craft and singing range

| Rule or finding | Source | Label | Read how |
|---|---|---|---|
| Appoggiaturas and suspensions fall on the stronger part of the beat and resolve by step; passing and neighbour notes step in and out; escape tones and anticipations fall on weak parts | [Open Music Theory, embellishing tones](https://viva.pressbooks.pub/openmusictheory/chapter/embellishing-tones/) | THEORY | Via summariser |
| Follow the thirds and sevenths of the chords | Reynolds, Berklee | THEORY | Via summariser |
| Avoid long purely scalar or arpeggiated runs | Simos, Berklee | THEORY | Via summariser |
| Avoid parallel octaves and fifths between melody and bass; oblique motion is commonest | Ewer, Secrets of Songwriting | THEORY | Via summariser |
| 98% of untrained adults sang B♭3 to G4 comfortably; 84% G3 to B4; 75% G♭3 to C5; 50% E♭3 to E♭5. Adults over 65 averaged F3 to C5 | Kuhn et al. 1979 (597 adults); Moore 1992, both via [Reformed Worship](https://reformedworship.org/resource/highs-and-lows-singing) | MEASURED | Secondary summary |
| Suggested congregational range B♭3 to D5; keep the melody below C5 when the congregation sings unison | Scheer; Ryan, same article | THEORY | Secondary summary |

## Suggestions for the maintainer

All notes-only, each to be set down in a PREDICTION file before any count, under the project's rules. Real data: the Hooktheory 3/4 clips (melody and chords together), the 341 real 3/4 songs, the Open Hymnal settings for congregational tunes, and the MPB Corpus for the inflection measure (published counts only until a rule is written).

- **RV3.1 Chord-tone share in the human band.** Duration-weighted share of the melody on chord tones, with sevenths counted when the chord has them, per section. Supported if real songs sit in a band (published figures suggest about 0.62 to 0.80) and engine drafts sit above it; refuted if real songs routinely exceed the engine. If supported, the rule is a band, not a maximum.
- **RV3.2 Strong against weak beats.** Chord-tone share on beat 1 against beats 2 and 3 in 3/4, and on beats 1 and 4 against the rest in 6/8. Supported if real songs show a clear strong-beat advantage; refuted if flat, in which case also test notes against the next chord, since anticipations would flatten the profile. No published baseline exists, so this is new.
- **RV3.3 How non-chord tones leave.** Share resolving by half step and by whole step, by section. Supported if resolution is higher in choruses than in verses, as Temperley describes for rock; refuted if equal. Report half steps separately, since the standard metric ignores them.
- **RV3.4 Ordinary dissonance, placed.** Count of accented non-chord tones that resolve by step (appoggiaturas and suspensions), per section and by position in the phrase. Supported if real songs show a few per section, gathered near phrase peaks; refuted if none or spread evenly. The feeling claim behind it needs a listener study that adds or removes only these notes in real performances; none exists, so it should not become a rule on the strength of Sloboda alone.
- **RV3.5 Guide-tone landing.** At each chord change, whether the melody note is the new chord's third or seventh. Supported if this happens well above chance in real songs.
- **RV3.6 Leap recovery toward the middle.** After a leap, whether the melody moves back when the leap went away from its middle pitch and continues when it went toward it. Supported if real melodies follow this more than shuffled ones and more than a plain "reverse after every leap" rule.
- **RV3.7 Two kinds of expectation, scored apart.** For each melody note, learned surprise (a model trained on held-out real melodies in the same metre) and clash against the chord. Report both; a single combined score would hide which one the engine gets wrong.
- **RV3.8 Melody against bass.** Parallel octaves and fifths between melody and bass, and the mix of motion types. Supported if real songs make them rare and oblique motion common.
- **RV3.9 Arpeggio runs.** Longest run of leaping chord tones. Supported if real songs rarely exceed a short run; the cap comes from the data.
- **RV3.10 Congregational range gate (for hymn and worship forms only).** Span, top note and the share of notes inside B♭3 to C5. Supported if well-sung congregational tunes in the Open Hymnal and similar sit inside this; refuted if they routinely go beyond.

## Gaps

No published chord-tone share by beat, by section or by metre; no corpus frequency of each non-chord-tone type in pop; no experiment that adds or removes appoggiaturas or suspensions and measures being moved; Huron's small-interval and sadness figures; Juslin and Laukka 2003 cue table; contour and valence studies; the de Fleurian and Pearce 2021 chills review; Koelsch on leading-tone resolution; Temperley's *The Musical Language of Rock* (2018); Perricone, Pattison, Webb and other craft books (paywalled; copies that looked pirated were left unopened).
