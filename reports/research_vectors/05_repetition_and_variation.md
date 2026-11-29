# Research vector 5: repetition and variation of motifs

29 November 2026. Research only: no song was analysed, nothing in the engine was touched. Items are numbered RV5.k. Builds on vectors 1 to 4 in this folder.

## For Jason

The closest evidence yet for "the tune that teaches itself" comes from experiments where 1,797 people sang melodies back from memory, passing each one on: over ten rounds the big leaps mostly vanished, the tunes settled into arches of six or seven notes, and in a drumming version repeating riffs appeared and were re-used. Across about 36,000 melodies from around the world, about 71 percent of the rhythm and 51 percent of the pitches are repeated material, so real tunes hold their rhythm and vary their notes. Classical teaching describes the healthy phrase as a short idea, its repeat, and then a second half that breaks the idea into smaller pieces and drives to a cadence, and our still 3/4 verses do the first half and never the second. In listening studies, liking for something heard with full attention rises over the first few hearings and wears out by about thirty, so a hook should come back a handful of times, not endlessly. Computer song writers fail in both directions here, and the ones that worked all planned the song's form first.

## Why this vector

Vectors 1 to 4 kept meeting repetition: the still 3/4 verse is two bars repeated, choruses that stick are repetitive, and rhythm that holds on repeats aids recognition. This vector asks directly how much and where real songs repeat and vary, what repetition does to pleasure and learning, and how composers and generators shape it.

Labels: MEASURED, THEORY, OUR INFERENCE. Every source was read through a summarising fetch tool, some as abstracts or second-hand (marked); check figures against the originals before they enter a rule. Notes (outside the repository): `/home/claude/research_notes/Repetition and variation/` (`corpora_and_transmission.md`, `perception_and_learning.md`, `craft_and_metrics.md`).

## What the evidence says

### How much real tunes repeat, and what copying by ear does

| Finding | Measured on | N | Link | Label | Read how |
|---|---|---|---|---|---|
| Repeated fraction (1 − length left after removing repeats ÷ length): rhythm 71%, pitch 51%; information left after repeats: folk 80 to 144 bits, children's 40 to 93, art 245 to 673; non-repeating core 13 to 45 notes | Folk, art and children's melodies, 113 corpora | About 36,000 | [McBride, Pearce, Tlusty et al., arXiv 2408.12635](https://arxiv.org/pdf/2408.12635v4) | MEASURED | Via summariser; signs of the art-music correlations conflicted, check |
| About 94% of passages are literally repeated later in the piece | Huron & Ollen 2004, unpublished | Unknown | [via Albrecht's review of Margulis, MTO](https://mtosmt.org/issues/mto.14.20.4/mto.14.20.4.albrecht.html) | MEASURED (unpublished) | Second-hand |
| In POP909, over half of phrases repeat straight away; 15 to 35% of the song is new material in 79% of songs; surprise per note highest at section starts (over 3.5 bits), then phrase starts (about 3.2), lowest mid-phrase (about 2.6); tonic ends 35% of phrases against about 20% elsewhere | Chinese pop | 909 | [arXiv 2209.00182](https://arxiv.org/pdf/2209.00182) | MEASURED | Via summariser |
| Pop melody compressibility rose with year (R = +.23); top 10 did not differ from 11 to 20 (p = .070) | Billboard year-end top-20 MIDI melodies, 1956 to 2015 | 718 | [Sanchez 2020, Kent State poster](https://oaks.kent.edu/ugresearch/2020/art/melodies-pop-measuring-melodic-repetitiveness-throughout-billboard-era) | MEASURED (undergraduate, not refereed) | Abstract |
| Lyric repetition rose 1970 to 2020 in all five genres (weak fits) | English lyrics | 353,320 | [Parada-Cabaleiro et al. 2024, Sci. Rep.](https://www.nature.com/articles/s41598-024-55742-x) | MEASURED | Via summariser |
| More repetitive lyrics more likely to reach number one and faster; too much word repetition slows the rise | Hot 100, 1958 to 2012 | 2,480 | [Nunes, Ordanini & Valsesia 2015](https://iris.unibocconi.it/handle/11565/3955321); [press report](https://psmag.com/?p=30843) | MEASURED | Abstract and press report |
| Iterated singing: interval entropy and copying error fell; intervals over 7 semitones fell from 36.4% to 11.9%; arch contours and 6 to 7 note melodies won out | Online singing chains, US and India (rhythm held fixed) | 1,797 people, 3,424 melodies | [Anglada-Tort et al. 2023, Current Biology](https://research.gold.ac.uk/36541/1/Anglada-Tort_2023.pdf) | MEASURED | Via summariser |
| Drumming chains: structure rose, errors fell, durations settled into 3 categories, repeating riffs emerged and were re-used | Lab chains | 48 people | [Ravignani, Delgado & Kirby](https://core.ac.uk/download/195266656.pdf) | MEASURED | Via summariser |

**Caution (added the same day):** the project's world-music summary (`reports/world_music/SUMMARY.md` on `world-music`, finding 7) flags that the McBride et al. song list has not been screened for TheSession data. Until it is, the 71% and 51% figures and RV5.1's targets should not be used as baselines; RV5.1 should take its rhythm and pitch figures from the project's own permitted corpora.

OUR INFERENCE: the evidence for repetition and chart success is mostly about lyrics and choruses and shows a ceiling; the one notes-only test of melody against chart position found no difference.

### What repetition does to pleasure and learning

| Finding | Measured on | N | Link | Label | Read how |
|---|---|---|---|---|---|
| Focused listening: liking is an inverted U, peaking at 2 to 8 hearings, back at baseline by 32; incidental listening: liking keeps rising; recognition reaches ceiling after about 8 to 16 focused hearings | Orchestral excerpts and tone sequences | 40; 50; 150 total | [Szpunar, Schellenberg & Pliner 2004](https://sites.utm.utoronto.ca/sites/sites.utm.utoronto.ca.glenn_website/files/download/Szpunar.pdf) | MEASURED | Via summariser |
| Happy and sad music wear out on the same curve under focused listening | Piano excerpts | 108 | [Schellenberg, Peretz & Vieillard 2008](https://sites.utm.utoronto.ca/sites/sites.utm.utoronto.ca.glenn_website/files/download/SP&V2008.pdf) | MEASURED | Via summariser |
| Familiarity followed a learning curve (log, β .41); liking rose only slightly with exposure (β .04, no inverted U) and depended more on endings that confirmed predictions (β .10) | Unfamiliar-scale melodies, 0 to 16 exposures | 667 pooled | [Kathios et al. 2024](https://par.nsf.gov/servlets/purl/10516817) | MEASURED | Via summariser |
| Inserted repeats raised enjoyment and interest; six loops raised the musicality of random tone sequences (a small effect) | Berio and Carter excerpts; random sequences | Not seen | [Margulis 2013](https://collaborate.princeton.edu/en/publications/aesthetic-responses-to-repetition-in-unfamiliar-music/); [Margulis & Simchy-Gross 2016](https://collaborate.princeton.edu/en/publications/repetition-enhances-the-musicality-of-randomly-generated-tone-seq/) | MEASURED | Abstracts |
| Speech turns to song with exact repeats; transposed repeats only slightly, jumbled not at all; musicality rose 0.27 per repeat (1 to 10) over 8 repeats | Spoken phrases | 64; 22 | [Tierney, Patel & Breen](https://core.ac.uk/download/151163316.pdf); [Deutsch](https://deutsch.ucsd.edu/psychology/pages.php?i=212) | MEASURED | Via summariser |
| Repetition strength and preference are separate factors | 14 real excerpts | 60 | [Touizrar et al. 2021](https://jyx.jyu.fi/bitstream/123456789/76316/1/fpsyg-12-673706.pdf) | MEASURED | Via summariser |
| A melodic-similarity measure (shared interval patterns, fuzzy rhythm, harmony) explained 92% of expert similarity judgments of pop melody variants | Pop melody variants | 12 raters | [Müllensiefen & Frieler 2004, ISMIR](https://archives.ismir.net/ismir2004/paper/000178.pdf) | MEASURED | Via summariser |
| Interest as learning progress (compression progress); predictive information rate peaks at intermediate entropy; pleasure from "predictably surprising" input | Theory and simulations | 0 listeners | [Schmidhuber](https://arxiv.org/abs/0812.4360); [Abdallah & Plumbley](https://core.ac.uk/download/30696123.pdf); [Koelsch, Vuust & Friston 2019](https://stefan-koelsch.de/papers/koelsch_vuust_friston_2018_predictive_processes_and_the_peculiar_case_of_music_trends_in_cognitive_sciences.pdf) | THEORY | Via summariser |

None of the learning-progress theories has been tested on listeners with music. No experiment was found comparing exact against varied repetition for liking, or giving how many hearings it takes to sing a new song back.

### Craft and generators

| Rule or finding | Source | Label | Read how |
|---|---|---|---|
| The sentence: a 2-bar basic idea, its repetition (not necessarily exact), then a 4-bar continuation that fragments into 1-bar units, speeds the harmony, sheds the characteristic motives and cadences | [Open Music Theory](https://hybrid-pedagogy.github.io/openmusictheory/sentence.html); [UC Irvine handout](https://music.arts.uci.edu/abauer/5.3/downloads/Theme_Form.pdf) | THEORY | Via summariser |
| The period: 4 + 4 bars, an antecedent on a weak cadence, a consequent restating the idea to a full cadence | Same | THEORY | Via summariser |
| Sequences usually repeat three times before moving on (a norm, not a ceiling); no citable source found for "never more than three" | [Comprehensive Musicianship 7.2](https://iastate.pressbooks.pub/comprehensivemusicianship/chapter/7-2-melodic-sequences-tutorial/) | THEORY | Via summariser |
| Real jazz structureness 0.35 to 0.36 at three timescales against 0.10 to 0.27 generated (too little repetition) | [Jazz Transformer](https://ar5iv.labs.arxiv.org/html/2008.01307) | MEASURED | Via summariser |
| Real POP909 rhythm consistency 0.74 against 0.84 to 0.92 generated (too regular); theme returns every 12.2 bars real against 9.5 and 6.0 generated | [Theme Transformer](https://ar5iv.labs.arxiv.org/html/2111.04093) | MEASURED | Via summariser |
| Bar-pair similarity in real melodies peaks at distances 1, 2, 4 and multiples of 4; Museformer matched it most closely (similarity error 0.95% against 1.97 to 15.66%) | [Museformer](https://arxiv.org/pdf/2210.10349) | MEASURED | Via summariser |
| Generators that worked all made form explicit: chosen-bar attention, theme tokens, form templates (motif, sequence in bars 3 and 4, transformation in 5 and 6, ending in 7 and 8), hierarchical plans | Museformer; Theme Transformer; [MeloForm](https://arxiv.org/pdf/2208.14345); MusicFrameworks | MEASURED and THEORY | Via summariser |

OUR INFERENCE: the 3/4 still verse is a sentence's presentation with no continuation.

## Suggestions for the maintainer

All notes-only, each to be set down in a PREDICTION file before any count. Real data: the Hooktheory 3/4 and 6/8 clips, the 341 real 3/4 songs, the Nottingham and Open Hymnal tunes, and published POP909 figures for 4/4 comparison.

- **RV5.1 Rhythm against pitch repetition.** McBride's repeated fraction computed on the rhythm string and the pitch string separately, per section. Supported if real 3/4 songs show rhythm clearly above pitch (near 0.7 against 0.5) and engine verses sit near the top on both (static); refuted if real songs show no gap.
- **RV5.2 Sentence completion.** In an 8-bar verse whose bars 3 and 4 restate bars 1 and 2, whether bars 5 to 8 differ, use shorter repeating units (fragmentation), and drop the opening's characteristic intervals or rhythm (liquidation). Supported if real verses complete the sentence far more often than engine verses; refuted if real 3/4 verses often repeat all four two-bar units, in which case the period (4 + 4) is the better template. This joins RV1.4 and RV1.5.
- **RV5.3 Exact-repeat cap.** Longest run of exact statements of a 2-bar cell (same pitches, durations and positions). Supported if real songs rarely exceed two; set the cap from the real distribution.
- **RV5.4 Bar-similarity profile.** Engine against real bar-pair similarity at distances 1 to 16. Supported if the real profile peaks at 2, 4 and 8 and the engine's distance-2 similarity sits well above it.
- **RV5.5 New-material band.** Share of each song that is not repetition. Supported if real 3/4 songs show a band (POP909: 15 to 35%) the engine falls outside; a hymn or folk band may differ and should be counted separately.
- **RV5.6 Surprise by position.** Under a simple model trained on held-out real tunes, surprise per note at section starts, phrase starts and mid-phrase. Supported if real songs rank them in that order (POP909: about 3.5, 3.2, 2.6 bits) and the engine's curve is flat or reversed.
- **RV5.7 Few cells, re-used.** Distinct one-bar rhythm cells per song, and how many bars the top two or three cover. Supported if real songs re-use a few cells for most bars, varying them rather than replacing them.
- **RV5.8 Leaps and arches.** Share of intervals over 7 semitones and share of arch-shaped phrases. Supported if real singable tunes sit nearer 12% than 36% and favour arches, matching the iterated-singing endpoint.
- **RV5.9 Hook returns.** Number of exact returns of the chorus hook per song. Supported if real songs cluster in a middle band (the focused-listening curve suggests a handful, well short of the point where liking wears out); set the band from the data, not from the lab figure.
- **RV5.10 A self-teaching curve.** A within-song predictive model's surprise for each motif on its first statement and on its returns. Supported if real songs show a steep early fall that levels off, more than phrase-shuffled versions do; refuted if flat. This is the most direct notes-only reading of "the tune that teaches itself", and no one has published it.

## Gaps

Eerola and North 2000 on the Beatles (no open copy); Ockelford's zygonic counts; corpus counts of exact against varied repeats by phrase position, and of sequences; any study linking melodic repetition to folk-tune survival; Margulis 2013 and Margulis and Simchy-Gross 2016 sample sizes; Deliège and Lamont and Dibben on how far a motif can change and stay recognisable; any human test of compression progress or predictive information rate; Schoenberg's *Fundamentals* (a copy that looked unauthorised was left unopened), Perricone, Pattison.
