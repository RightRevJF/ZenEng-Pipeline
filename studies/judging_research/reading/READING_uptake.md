# READING_uptake: predicting a song's lasting uptake from its notes. What was tried, what failed and why

*Judging research, 17 Dec 2026, stage 1 report under ORDER_the_problem (as re-aimed by ORDER_the_equations: "your reading report stands"). Written on branch judging-research, because this window puts nothing on main but its check-in. No corpus was opened for this report; papers stay outside the repository. This pass's research connectors (Consensus, Elicit) were out of allowance, so the reading went through web search and open copies. One item (Kopiez and Müllensiefen) is cited second-hand and marked so.*

**Mantra: engine checked** (the arena's ~700 measures that did not rank; WF's D, a song's own lines belong to it, 15 of 16; test songs' READING_critic, read first so as not to repeat it). **Goal:** a mathematical framework by which we can know, from the notes alone, that the music works. **Mathematics first:** where a study gives an effect size, it is turned below into what it would mean on THE PROBLEM's pairs.

## 0. In one paragraph
Studies that predict uptake from content fall into two kinds:
- **Between songs:** which song lasts, is covered or is famous. These have mostly failed or come out weak.
- **Within a song or a tune family:** which part of a song survives copying, or which section is recognised first. These succeed modestly and the same way each time: short phrases, expected notes, repetition, conventional material, and the notes that carry the rhythm survive.

Two studies show the gap in one number each:
- In the largest folk-song study, content explains 5 in 100 of whether a phrase survives. The tune family explains about four times that.
- In the largest recognition study, content explains 10 in 100 of how fast a section is recognised. The song explains about 46.

Content speaks inside a song much more than between songs. THE PROBLEM is between songs, though inside one album, which is the closest a between-song design gets to inside.

**The arithmetic:** for a formula to pick the covered song 65 times in 100, its score must correlate about **0.45** with the hidden pull toward being covered. The best published content effects, carried over, sit nearer 0.2 to 0.3, which gives **57 to 60 in 100.**

## 1. What is established (with sources)
1. **Content predicts what survives copying, inside a tune.**
   - **Janssen, Burgoyne and Honing 2017** studied 9,639 phrases in 147 Dutch folk-tune families: which phrases recur across a family's variants. Phrases survive more when they are shorter (β −0.30), less surprising (−0.24), earlier in the tune (−0.10), repeated (+0.09), stepwise (+0.10) and with more pitch reversals (+0.05).
   - Content alone explains R² 0.05; with the tune family, 0.22. The authors' own hypothesis that surprising material would be remembered better failed: every expectancy term pointed the other way.
   - **Savage et al. 2022** aligned 10,062 British, American and Japanese folk melodies. The notes that carry the rhythm change less than ornamental notes. Additions and deletions are commoner than substitutions, and a substituted note is usually a neighbour.
   - **McBride and Fitch 2026** (preprint; abstract only read; their melody data is not to be opened) find that melodic change follows constraints of memory, movement and society, unlike the chemistry that constrains genes.
2. **Content predicts which section of a known song is recognised first.**
   - **Hooked on Music** (Van Balen, Burgoyne et al. 2015; 973 players, 1,715 sections of 321 songs). Sections are recognised faster when they are more conventional in melody, harmony and timbre, more prominent in the voice, and more repetitive in melody (symbolic model, 99 songs).
   - Content explains marginal R² 0.06 to 0.10; with the song, about 0.46. The authors say the song-level difference (marketing, airplay) is beyond content.
3. **Content can predict lasting fame where the outcome is old and the corpus is a canon.**
   - **Simonton 1980** studied 5,046 themes by 10 composers: a theme's fame rose in a straight line with its melodic originality (two-note transition rarity).
   - His larger studies of about 15,600 themes measured originality against the period's own norms (the zeitgeist). They are cited for an inverted-U shape; that is from memory, not checked this pass.
   - **Borowiecki and Mauri 2023** studied 10,890 themes by 684 composers. They measured a composer's originality as the part of their two-note style orthogonal to the past. It goes with Spotify followers (+9.6% per 1% of originality), with influence, and with success within a composer across themes. Within the composer, the success link weakens when themes are dated.
4. **Being re-recorded is a social fact as much as a musical one.**
   - **Phillips 2011** studied jazz from 1897 to 1933: whether a recording was later re-recorded by other musicians (the canon). Tunes from cities poorly tied to the recording network were re-recorded more, and their hard-to-classify elements helped only from those cities.
   - **Ortega 2021**, with 855,000 covers from SecondHandSongs: covering stays inside genre and language, and runs through a few "bridge" artists (Sinatra, Crosby, Dylan, the Beatles). Ortega 2023 finds that recent years are under-indexed.
5. **The life of a song's use is short and getting shorter, and it has a shape.**
   - **Bradlow and Fader 2001** modelled Hot 100 chart lives as a Bayesian lifetime curve.
   - **Candia et al. 2019** found that attention decays in two phases (READING_critic).
   - **Tapper et al. (CCLI, reported 2021)** studied the most-sung worship songs from 1988 to 2020: a song's rise-peak-fade arc shrank from 10 to 12 years to 3 or 4. Distribution, not form, is the explanation the commentators offer; content was not measured.

## 2. What was tried and failed, and why
| Tried | What happened | Why it failed (the mechanism) |
|---|---|---|
| Audio features predict hits (Pachet and Roy 2008; Herremans et al. 2014: top 10 against positions 30 to 40, 400 dance songs) | Accuracy 64, AUC 0.65 in cross-validation; 0.81 out of time, which the authors say may be chance | **Between-song variance is mostly not content** (exposure, promotion, the artist). Extreme groups inflate. Late-charting songs are mislabelled as non-hits. |
| Surprise is remembered (Janssen et al. hypothesis 4b) | Rejected: expected material survives | Survival in copying rewards what is easy to rebuild. The "surprise is memorable" intuition comes from recall of single events, not from transmission. |
| A song's melodic features predict the chart success of its covers (Kopiez and Müllensiefen 2011, Beatles songs; **second-hand**: known to me only through Müllensiefen and Halpern 2014's mention) | Reported as a link; no sizes seen | One album, one artist, a handful of songs: the classic small-N, many-feature setting. **This is the nearest published try at THE PROBLEM itself.** |
| Canon from content alone (jazz) | Content mattered only by the origin's network position (Phillips) | **Uptake is a cascade:** who hears a song first decides whether its content gets the chance to matter. |
| Our own arena (~700 measures), our bench of covers within artist (runs 07 to 18) | None ranked; nothing past the bar | The same as row 1, plus a weak outcome (cover or not, by a title match) and seen songs. |
| Lifetime and uptake data across eras (CCLI, SecondHandSongs) | Life lengths changed threefold in thirty years without any change in the songs | **The outcome's scale is set by the era's distribution.** A content formula fixed in advance cannot see that. |

**The common cause, put as mathematics.** Let a song's pull toward uptake be U = f(notes) + g(artist, album, era) + s(exposure, promotion) + ε, where ε is the cascade's chance. Within one album, g cancels and much of the era cancels. What is left is f against s and ε.
- Every study above that measured f alone and also the remainder found f small. The marginal R² values are 0.05 to 0.10, while the unit-level R² is 0.22 to 0.46.
- A within-album pair removes g but not s. A single gets promoted; an album track does not. That is why "like with like" is not a nicety.

## 3. The measurement problems of such studies (promotion, era, artist, and the rest)
1. **Promotion (s).** Singles are heard more; covers follow hearing. Pairs must be single with single, album track with album track. Our only stand-in, the Hot 100 flag, separates charting singles from the rest, not singles from album tracks.
2. **Time at risk (censoring).** A 2005 song has had less time to be covered than a 1965 song. Within one album the start time is shared, but the remaining life of "never" differs with the album's age. A "never" from 2008 is not yet a never. Bradlow and Fader's lifetime model and Candia's two phases say how fast the chance thins.
3. **The outcome's source.** Cover databases (SecondHandSongs, Discogs) are editorial and fan-built: they under-index recent years and over-index collector genres (Ortega 2023's own caution). Our "never" also holds failed title matches.
4. **Artist (g) and the bridge artists.** Covers concentrate on a few artists. Within artist removes the level, not the spread: a Beatles album has many covered songs and few never, so its pairs are few and its "never" songs are odd ones out.
5. **Era (relative content).** Simonton, Borowiecki and Mauri, and Askin and Mauskapf all measure originality against the period. A fixed formula must hold that reference fixed too: within one album, the album is the nearest reference.
6. **Seen songs and authors' knowledge** (READING_critic). Every Lakh song we hold has been joined to its outcome before.

## 4. What is still open
- **Whether any song-level quantity of the notes carries more than about 0.3 correlation with uptake within an album.** No study found tests it on more than one album.
- **Whether the within-song survival laws add up to a between-song one.** Short, expected, repeated, rhythm-carrying material survives inside a tune. Is a song made more of such material more often taken up? The folk data is about variants of one tune, not about which tune lasts.
- **Whether "relative to its album" is the right home for originality.** The classical results measure it against the past; within an album, the album-mates are the natural past.
- **The ceiling.** How much of THE PROBLEM is s and ε. Not estimated anywhere for covers.

## 5. Three tools worth carrying over to THE PROBLEM, and what each predicts
1. **Copyability: the transmission laws as one song-level quantity.**
   - From Janssen (phrase length, surprisal, position, repetition, proximity) and Savage (the rhythm-carrying notes are conserved), on all parts.
   - A cover is a re-transmission. The equations' "one quantity maximised" could hold this as the share of the song a listener can rebuild after one hearing.
   - **Prediction:** the covered song is the more copyable one more often than chance, but weakly: at the published effect (R² about 0.05, correlation about 0.22), **about 57 in 100.** It is a limit term more than the thing maximised.
   - It also predicts a known large fact: repetition and steps. It does that by derivation from memory, not by counting.
2. **Originality against the album (Simonton; Borowiecki and Mauri; relative, not absolute).**
   - Score each song by the part of its note-transition profile (tune, chords, bass) that is orthogonal to its album-mates' profile, with a sparsity correction.
   - **Prediction:** the covered song is the more distinct one, with a sign fixed in advance (Simonton's straight line says more distinct wins). The rival reading (Askin and Mauskapf's middle) is to be committed as a second, separate prediction, not chosen after.
   - Its expected size, from the classical within-composer result, is small. **The first committed read would be about 55 to 60 in 100.**
3. **The lifetime model as the yardstick (Bradlow and Fader; Candia).**
   - Treat "covered" as an event with time at risk, and weight or keep pairs by the album's age. The bench's count says albums of every age are mixed.
   - **Prediction:** any content formula reads higher on pairs from albums 25 or more years old than on young albums, because young "nevers" are not yet nevers. If it reads the same on both, it is likely reading something other than uptake (length, tempo, era of style).
   - This raises the ceiling honestly and is test songs' "wide gap" in another form.

**The arithmetic behind the predictions.** Take a formula score X and a hidden pull U, jointly normal with correlation ρ across songs. Then the chance that X picks the song with the larger U is 1/2 + arcsin(ρ)/π:

| ρ | Picks right (in 100) |
|---|---|
| 0.22 | 57 |
| 0.30 | 60 |
| 0.45 | 65 |
| 0.50 | 67 |

THE PROBLEM's mark asks for ρ near 0.45 with uptake itself. The binary outcome (covered or not, through a title match) adds noise, so ρ with the pull must be a little higher still.

At 200 pairs the standard error of the share is 0.035, so 65 against 50 is a clear reading. At the 21 pairs we can find today it is 0.11, and no reading is possible.

## Sources
- Janssen, Burgoyne and Honing 2017, "Predicting variation of folk songs: a corpus analysis study on the memorability of melodies", Frontiers in Psychology 8:621: https://pmc.ncbi.nlm.nih.gov/articles/PMC5403935/
- Savage et al. 2022 (Savage, Passmore, Chiba, Suzuki and others), "Sequence alignment of folk song melodies reveals cross-cultural regularities of musical evolution", Current Biology (Keio summary): https://www.keio.ac.jp/en/press-release/20220204-1/
- McBride and Fitch 2026, "Contrasting statistical patterns in melodic and molecular evolution…", arXiv 2607.12673 (abstract only): https://arxiv.org/abs/2607.12673
- Van Balen, Burgoyne, Bountouridis, Müllensiefen and Veltkamp 2015, "Corpus analysis tools for computational hook discovery", ISMIR: https://archives.ismir.net/ismir2015/paper/000148.pdf
- Simonton 1980, "Thematic fame and melodic originality in classical music", Journal of Personality 48(2): https://stafforini.com/works/simonton-1980-thematic-fame-melodic/
- Borowiecki and Mauri 2023, "Originality, influence, and success: a model of creative style" (working paper): https://kjb.staff.sdu.dk/pdfs/Originality,%20influence%20and%20success_KJ%20Borowiecki%20and%20C%20Mauri_May%202023.pdf
- Phillips 2011, "Jazz and the disconnected: city structural disconnectedness and the emergence of a jazz canon", American Journal of Sociology: https://business.columbia.edu/faculty/research/jazz-and-disconnected-city-structural-disconnectedness-and-emergence-jazz-canon
- Ortega 2021, PLoS ONE 16(4) e0250212: https://doi.org/10.1371/journal.pone.0250212; Ortega 2023, F1000Research 11:1273: https://f1000research.com/articles/11-1273/v2
- Herremans, Martens and Sörensen 2014, "Dance hit song prediction": https://ar5iv.labs.arxiv.org/html/1905.08076
- Bradlow and Fader 2001, "A Bayesian lifetime model for the 'Hot 100' Billboard songs", JASA 96: https://ideas.repec.org/a/bes/jnlasa/v96y2001mjunep368-381.html
- Tapper et al. on CCLI worship-song lifespans, as reported by Christianity Today, Dec 2021: https://www.christianitytoday.com/ct/2021/december/worship-music-lifespan-shrinking-faster-study-tanner-ccli.html
- Müllensiefen and Halpern 2014, Music Perception 31(5), for the second-hand mention of Kopiez and Müllensiefen 2011: https://eprints-gro.gold.ac.uk/10838/1/PSY-Mu%CC%88llensiefen2014.pdf
- Pachet and Roy 2008; Salganik, Dodds and Watts 2006; Askin and Mauskapf 2017; Candia et al. 2019: as in test songs' READING_critic.
