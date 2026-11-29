# Research vector 14: song form, section and phrase lengths

29 November 2026. Research only: no song was analysed, nothing in the engine was touched. Items are numbered RV14.k. Builds on vectors 1, 5, 7 and 11 in this folder.

## For Jason

Form depends heavily on era and style: in 700 chart songs from 1955 to 1989, about three in ten were AABA and one in eight strophic, verse-chorus became nearly universal by the late 1980s, and even in the rock canon only about two thirds of songs have a chorus and a third a bridge. Recent hits most often have three choruses, with the first arriving about a fifth of the way in, and hit songs have shrunk from about 4 minutes 40 seconds in 1992 to about 3 minutes 20 now. Folk phrases are short everywhere they have been counted, about nine notes on average, about five or six phrases to a song, with the last note of each phrase held about one and a half to two times as long. Pop counts its phrases in time more than in bars: a bar lasts about two seconds and a four-bar phrase about eight, so in a quick 3/4 song two written bars act as one, which is why waltz-song choruses were described as 32 bars "in triple time" where a duple song would have 16. Odd phrase lengths in pop come from an ordinary 8- or 16-bar frame with a bar or two added or cut, usually at the seam between sections; and almost nothing has been counted for hymns, country or worship-song forms.

## Why this vector

The engine plans sections before writing notes, and earlier vectors found its 3/4 verses sometimes run 24 bars. This vector asks which forms and section sequences real songs use by era and style, what the forms of 3/4, folk and sacred songs are, and how long phrases and sections run in bars and in seconds.

Labels: MEASURED, THEORY, OUR INFERENCE. Every source was read through a summarising fetch tool, some in part or second-hand (marked); check figures against the originals before they enter a rule. Notes (outside the repository): `/home/claude/research_notes/Song form and lengths/` (`form_corpora.md`, `triple_folk_sacred_forms.md`, `phrase_hypermetre.md`).

## What the evidence says

### Form types and sections

| Finding | Measured on | N | Link | Label | Read how |
|---|---|---|---|---|---|
| AABA 202 and strophic 93 of 700 songs (29% and 13%); verse-chorus averaged 8 of 20 slots a year in 1965 to 69 and was near universal by the late 1980s; a prechorus in about a third of verse-chorus songs in 1965 to 69, 60% by the late 1980s | Billboard annual Top 20, 1955 to 1989 | 700 | [Summach 2011, MTO](https://mtosmt.org/issues/mto.11.17.3/mto.11.17.3.summach.html) | MEASURED (% our arithmetic) | Via summariser |
| Chorus present in 59 to 68% of songs, bridge 31 to 38%, prechorus about 6%; bridges end on V 58%; analysts agree on section labels only 67% of the time | RS 200 rock canon, 1949 to 2003 | 200 | [de Clercq 2017](https://www.midside.com/publications/declercq_2017_jmt.pdf) | MEASURED | Via summariser |
| Most top-10 hits have 3 choruses; the first chorus arrives at 0:42 on average (19% in); a handful open with the chorus; 63% of 2025 top-10 hits have a post-chorus | Hot 100 top 10 | 23 (2014); 64 (2025) | [Hit Songs Deconstructed](https://reports.hitsongsdeconstructed.com/articles/hit-song-choruses/) | MEASURED (proprietary method) | Via summariser; free highlights only |
| Mean song length by decade: 1960s 2:51, 1980s 4:14, 1990s 4:25, 2010s 3:42, 2020s 3:18; peak 4:39 (1992), low 3:13 (2019) | Billboard Year-End Hot 100, Spotify lengths | 6,618 | [Wang, dev.to](https://dev.to/tonywangca/are-songs-really-getting-shorter-6618-hot-100-hits-1959-2025-4cdg) | MEASURED (blog, methods stated) | Via summariser |
| One popular worship song runs V C V C Br C C C, three choruses back to back after the bridge | One CCM song | 1 | [Ng 2022, MTO](https://mtosmt.org/issues/mto.22.28.4/mto.22.28.4.ng.pdf) | MEASURED (one song) | Via summariser |

The large annotated datasets (McGill Billboard, Harmonix, SALAMI) carry section labels but publish no sequence statistics; they could be counted from their label files. No form counts were found for 1990 onward, for country, or for Christian music.

### Forms of 3/4, folk and sacred songs

| Finding | Measured on | N | Link | Label | Read how |
|---|---|---|---|---|---|
| 5.6 phrases per song (SD 2.8) and 9.5 notes per phrase (SD 3.4); phrase-final notes 1.58 against 0.93 for others | Essen folk songs | 9,467 songs; 52,899 phrases | [Tierney, Russo & Patel 2011, PNAS](https://pmc.ncbi.nlm.nih.gov/articles/PMC3174665) | MEASURED | Via summariser |
| 9.11 notes per phrase (SD 2.23), range 3 to 26 | Dutch folk songs, 147 tune families | 9,639 phrases | [Janssen et al. 2017, Frontiers](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2017.00621/pdf) | MEASURED | Via summariser |
| The Tin Pan Alley chorus was "usually 16 bars, or 32 in triple time", in ABAC; the verse longer; AABA became the default by about 1925; triple time was common, and some ballads had two verses rather than three | Tin Pan Alley, 1890s to 1920s | No counts | [Scott, Victorian Web](https://www.victorianweb.org/victorian/mt/dbscott/10.html); [Rafferty 2017](https://theses.ncl.ac.uk/jspui/bitstream/10443/3749/1/Rafferty%2C%20K.F.%202017.pdf) | THEORY | Via summariser; thesis 20% read |
| A 1905 waltz song: introduction, verse and chorus, each a separate waltz, sung strophically | One song | 1 | [Parlor Songs](https://www.parlorsongs.com/issues/2005-9/thismonth/feature.php) | THEORY | Via summariser |
| Hymn metres: common 8.6.8.6, long 8.8.8.8, short 6.6.8.6, "D" for doubled | Definitions | — | [Wesley Center](https://wesley.nnu.edu/?id=4444) | DEFINITION | Via summariser |
| Single Child-ballad versions in Canadian collections run from 3 to 13 stanzas | Canadian collections | 586 versions | [Doucette & Quigley 1981](https://cjtm.icaap.org/content/9/v9art2.html) | MEASURED (examples only) | Via summariser |

No count was found of hymns with refrains, stanzas printed per hymn, metre shares from any metrical index, Essen phrase lengths by metre, or the forms of country waltzes, Broadway waltzes or the project's own iReal 3/4 charts.

### Phrase and section lengths, in bars and seconds

| Finding | Measured on | N | Link | Label | Read how |
|---|---|---|---|---|---|
| Median phrase 8 notes (Essen), 9 notes (Dutch); median theme 18 notes | Folk and theme corpora | 44,765; 1,890; 2,067 | [arXiv 2610.40303](https://arxiv.org/pdf/2610.40303) | MEASURED | Via summariser, partial |
| Pop passages are 8 or 16 bars; variants of 7, 9, 10, 11, 17 and 23 bars arise from stalling on a chord, elision into the next section, turnarounds, or cuts in final choruses | Curated pop catalogue, 1960 to 2022 | About 135 passages | [Fink 2023, Popular Music](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/22D74F53CFF118FFF2545ACE5172A212/S026114302300048Xa.pdf/the-anchoring-vi-schema-and-its-relation-to-phrase-rhythm-in-popular-music.pdf) | MEASURED (curated, not random) | Via summariser |
| 4-bar hypermetre "more often than not" in pop; about half of chords on odd-numbered downbeats are tonic | Rock (Stephenson; Temperley 2018) | Not stated | Via Fink 2023 | THEORY; MEASURED | Second-hand |
| Average 4/4 pop tempo about 120 bpm, so a bar lasts about 2 s, proposed as the felt ideal; compound-metre songs average about 60 bpm, none above 80 | Three pop and rock corpora | Small for compound | [de Clercq 2016, MTO](https://mtosmt.org/issues/mto.16.22.3/mto.16.22.3.declercq.php) | MEASURED (tempo); THEORY (ideal) | Via summariser |
| Phrase segments rated complete lasted about 5.3 to 6.7 s | Lab excerpts | 32 | [Palmer & Krumhansl 1987](https://core.ac.uk/download/194484843.pdf) | MEASURED | Via summariser |

OUR INFERENCE: at the 2-second felt bar, a four-bar phrase lasts about 8 seconds. A 3/4 bar at 120 quarter-note beats a minute lasts 1.5 seconds, and at a quick waltz tempo under about 1.2 seconds, so two written bars act as one felt bar and 8-bar phrases and 32-bar refrains become the natural units. A 24-bar 3/4 verse is then 12 felt bars, which fits neither the 8-bar nor the 16-bar frame unless it is planned as three 8-bar phrases. No listener study of added or deleted bars, or of liking regular against irregular phrasing, was found.

## Suggestions for the maintainer

All notes-only, each to be set down in a PREDICTION file before any count. Real data: the McGill Billboard, Harmonix and SALAMI section labels (counting labels only), the Hooktheory clips, the Essen and Nottingham tunes, the Open Hymnal, and the project's iReal 3/4 charts.

- **RV14.1 Form mix by era and style.** Share of AABA, strophic, verse-chorus and verse-prechorus-chorus plans, against the target profile (pre-1965 and rock-canon profiles about 30 to 40% without a chorus; late-1980s pop near all verse-chorus). A planner that only ever writes verse-chorus fails the older profiles.
- **RV14.2 Chorus count and first-chorus arrival.** Contemporary pop: mode 3 choruses, the first starting 15 to 25% of the way in. Count the real distribution from section labels before setting the planner's.
- **RV14.3 Bridge rate by style.** Rock canon about a third; worship higher (unverified); count by style before fixing one rate.
- **RV14.4 Length by era.** Planned length within about 20 seconds of the era's median (about 2:45 in the 1960s, 4:05 in the 1980s, 3:15 to 3:30 now).
- **RV14.5 Phrases in felt bars.** Convert each phrase to seconds at the marked tempo; most phrases should last about 5 to 10 seconds. In quick 3/4, treat two written bars as one felt bar and plan 8- and 16-bar phrases and 16- and 32-bar sections in written bars.
- **RV14.6 The 24-bar verse.** Flag any 3/4 verse whose length is not a multiple of 8 written bars (in quick 3/4) or 4 (in slow 3/4), unless it is planned as three 8-bar phrases with the third completing the sentence (RV5.2). Count real 3/4 verse lengths from the Hooktheory and iReal sets first.
- **RV14.7 Irregular bars at seams.** Added or dropped bars should fall at section seams (ends, turnarounds, tags before a chorus, final chorus), not inside phrase bodies. Supported if real songs place most odd bars there.
- **RV14.8 Notes per phrase.** Median about 7 to 10 notes for folk and congregational forms; flag means above about 14 or below about 5.
- **RV14.9 Final-note lengthening.** Each phrase's final note about 1.5 times the phrase's mean or longer (Essen about 1.7). This joins RV7.6 and RV10.3.
- **RV14.10 Congregational stanzas.** Four lines per stanza (eight for a doubled metre), one phrase per line; flag stanzas over eight lines or phrases spanning two lines; count stanza numbers and refrain shares from the Open Hymnal before setting a target, since no published figure was found.

## Gaps

Form counts after 1990 and for country and Christian music; Summach's 2012 dissertation and Burgoyne's thesis section tables; chorus-first song counts; hymn refrain shares, stanzas per hymn and metre shares; Essen phrase lengths by metre; any count of 4-bar against 8-bar phrases in 3/4; Temperley 2008 on hypermetrical transitions and Rothstein; any listener study of irregular phrasing; Huron 1996 at first hand; Verosky 2023 (link blocked).
