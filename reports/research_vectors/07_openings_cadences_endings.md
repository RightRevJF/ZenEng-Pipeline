# Research vector 7: openings, cadences and endings

29 November 2026. Research only: no song was analysed, nothing in the engine was touched. Items are numbered RV7.k. Builds on vectors 1 to 6 in this folder.

## For Jason

What makes a phrase sound finished is mostly the kind of cadence, and in a study of 40 listeners that one choice explained most of how complete an ending felt, with trained ears leaning on the bass and untrained ears on the melody. In memory of a whole song the ending counts about as much as the high point, but the average of the whole song counts far more, so a strong ending cannot rescue a dull song and a good song survives an ordinary ending. Rock ends sections on the "Amen" chord (IV to I) nearly as often as on V to I, so the engine should not mark that ending down, while surprise endings stay rare everywhere (under 10 percent in Haydn and Mozart, 2.5 percent in Bach's chorales). At the other end, listeners decide whether they like a recording within about a second, but by its sound, so for an engine that writes notes the first phrase is the window that matters; hit intros have shrunk from over 20 seconds before the voice to about 5, yet within one artist's songs getting to the voice sooner did not pick out the hits. Nobody has tested changing only a song's ending and measuring whether people like it less.

## Why this vector

Earlier vectors looked at the middle of songs. Endings and openings carry weight of their own: closure decides whether a phrase or song feels finished, and the opening decides whether a listener stays. The engine places cadences at every phrase and section end, and decides how each song begins.

Labels: MEASURED, THEORY, OUR INFERENCE. Every source was read through a summarising fetch tool, some as abstracts, press releases or secondary write-ups (marked); check figures against the originals before they enter a rule. Notes (outside the repository): `/home/claude/research_notes/Openings cadences endings/` (`cadences_endings.md`, `closure_perception.md`, `openings.md`).

## What the evidence says

### How real music closes

| Finding | Measured on | N | Link | Label | Read how |
|---|---|---|---|---|---|
| 59% of songs have a sectional cadence (the vocal line ends on a move to tonic at the end of the verse-chorus unit); the chord before tonic is V in about 32% of songs and IV in 18.5%, bVII and bVI each under 5% | RS 200 rock, per song | 200 | [Temperley 2011, MTO 17.1](https://www.mtosmt.org/issues/mto.11.17.1/mto.11.17.1.temperley.php) | MEASURED | Via summariser; tables are images |
| Double-plagal (bVII–IV–I) closes choruses, Aeolian (bVI–bVII–I) closes verses | Classic rock, several hundred songs, no counts | — | [Biamonte 2010](https://escholarship.mcgill.ca/downloads/73666866p) | THEORY | Via summariser |
| Haydn quartets: about 50% PAC, 34% HC, 8% deceptive, 4.5% evaded, 4% IAC | Expositions | 245 cadences | [Sears, EuroMAC 2017](https://creaa.unistra.fr/websites/gream/Activites/Euromac_2017_-_Postprint_-_Extended_abstract_-_SEARS_David.pdf) | MEASURED (% our arithmetic) | Via summariser |
| Mozart sonatas: about 47% PAC, 36% HC, 7% evaded, 6% IAC, 3% deceptive; 98.5% of half cadences on root-position V | 54 movements | 1,103 cadences | [Hentschel, Neuwirth & Rohrmeier 2021, TISMIR](https://transactions.ismir.net/articles/10.5334/tismir.63) | MEASURED (% our arithmetic) | Via summariser |
| Bach chorales: deceptive and plagal each 2.5% of fermatas; a step down into the fermata predicts the cadence about 90% of the time | Chorales | 371 chorales, 2,124 fermatas | [de Clercq 2013 talk](https://www.midside.com/presentations/declercq_2013_mwmc_text.pdf) | MEASURED | Via summariser |
| Phrase-final scale degrees follow the major key profile (r = 0.87) | Essen major-key folk songs | 1,000 songs, 5,832 notes | [Aarden 2003](https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=osu1060969388&disposition=inline) | MEASURED | Partial, via summariser |
| The last five notes fall about 0.65 semitones on average, about 2 in a song's final phrase | German Essen songs | Unclear | [KTH bachelor's thesis](https://www.csc.kth.se/utbildning/kth/kurser/DD143X/dkand12/Group7Anders/final/Elowson_grp7_final.pdf) | MEASURED (low quality) | Via summariser |
| The 1989 United Methodist Hymnal dropped the sung Amen from every hymn but the Doxology | Hymnal policy | — | [UMC Discipleship](https://umcdiscipleship.org/resources/why-dont-we-sing-amens-anymore) | Policy fact | Via summariser |
| All ten 1985 year-end top ten songs faded out; one from 2011 to 2013 did | Billboard year-end top 10 | 10 a year | [Weir, Slate 2014](https://www.slate.com/articles/arts/music_box/2014/09/the_fade_out_in_pop_music_why_don_t_modern_pop_songs_end_by_slowly_reducing.html) | MEASURED (journalism) | Via summariser |
| A prechorus ends on V or a half cadence and the chorus opens on the tonic arrival | Verse-prechorus-chorus songs | About 24 examples | [Nobile 2022, MTO](https://www.mtosmt.org/ojs/index.php/mto/article/view/864/206) | THEORY | Via summariser |

No count was found of verse against chorus endings, of half cadences at the midpoint of hymn tunes, or of double-plagal and Aeolian cadence frequencies.

### How listeners hear closure, and how much the end weighs

| Finding | Measured on | N | Link | Label | Read how |
|---|---|---|---|---|---|
| Cadence category had a huge effect on rated completeness (η² = .85); PAC > IAC > HC > DC > evaded explained 84% of variance for musicians and 53% for nonmusicians; musicians weighted the bass, nonmusicians the melody | 50 Mozart excerpts | 40 | [Sears, Caplin & McAdams 2014](https://escholarship.mcgill.ca/downloads/6m311t34v) | MEASURED | Via summariser |
| 85% strongly agreed a PAC was an ending; over half of musicians accepted a half cadence as complete | Same | 40 | [Sears 2015](https://www.mcgill.ca/mpcl/files/mpcl/sears_2015_whatisacadence.pdf) | MEASURED | Via summariser |
| Surprise at the final event (IDyOM) correlated with rated fit at r = −.79; stepwise arrival on a stable note made it low | 40 Mozart excerpts | 40 + 40 | [Sears et al. 2018](https://www.music.mcgill.ca/~caplin/sears-expectations-for.pdf) | MEASURED | Via summariser |
| A deceptive ending cost about 1.3 points on a 7-point completion scale, shrinking as listeners heard more of them | Bach chorale phrases | 149 | [Chander & Aslin 2023](https://ccrma.stanford.edu/~aditya/adityachander/docs/Chander%20and%20Aslin%20-%202023%20-%20Expectation%20adaptation%20for%20rare%20cadences%20in%20music.pdf) | MEASURED | Via summariser |
| Remembered intensity of a whole song correlated with the average moment (.805), the end (.704), the peak (.701) and the beginning (.337); in regression the average (β .59) beat peak and end together (β .26) | 11 full songs | 54 (507 ratings) | [Schäfer et al. 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC4133782) | MEASURED | Via summariser |
| Reordering sections did not change pleasure or coherence; scrambling small chunks did lower liking for pop | Piano and popular pieces | 40; 40 | [Tillmann & Bigand 1996](https://lead.ube.fr/wp-content/uploads/2023/09/tillmann-bigand-1996-does-formal-musical-structure-affect-perception-of-musical-expressiveness.pdf); [Lalitte & Bigand 2006](https://lead.ube.fr/wp-content/uploads/2023/09/000296-music-in-the-moment-revisiting-the-effect-of-large-scale-structures.pdf) | MEASURED | Via summariser |
| Fade-outs reduce felt closure and add imagined continuation, without changing arousal or valence; liking not measured | 36 excerpts | 50 | [Egermann et al. 2012](https://pure.york.ac.uk/portal/en/publications/perception-and-emotional-effect-of-fade-outs-in-song-endings-in-p/) | MEASURED | Abstract |
| Boundary models against marked boundaries: Grouper F1 .83, LBDM .78, IDyOM .64, rests alone .58 | 15 melodies | 25 | [Pearce, Müllensiefen & Wiggins 2010](https://eprints-gro.gold.ac.uk/5380/1/p6507.pdf) | MEASURED | Via summariser |

### Openings

| Finding | Measured on | N | Link | Label | Read how |
|---|---|---|---|---|---|
| Songs named from 200 ms clips well above chance; reversed and low-passed clips fell to chance, so timbre did the work | 5 pop recordings | 100 | [Schellenberg, Iverson & McKinnon 1999](https://sites.utm.utoronto.ca/sites/sites.utm.utoronto.ca.glenn_website/files/download/SchellenbergPB%26R1999.pdf) | MEASURED | Via summariser |
| Liking matched the 10-second rating within 500 to 750 ms | Gated excerpts, 3 genres | Not obtained | [Belfi et al. 2018](https://scholarsmine.mst.edu/psysci_facwork/150) | MEASURED | Abstract |
| Time before the voice fell from over 20 s (mid-1980s) to about 5 s (2015); title sung sooner; tempo up about 8%; but among 60 same-artist pairs the bigger hit showed none of these differences | US top-10 singles, 1986 to 2015 | 303 songs; 60 pairs | [Léveillé Gauvin 2018 (abstract)](https://pure.etsmtl.ca/en/publications/drawing-listener-attention-in-popular-music-testing-five-musical-/); [Ohio State press release](https://news.osu.edu/has-music-streaming-killed-the-instrumental-intro/) | MEASURED | Press release for the figures |
| About 25% of streams skipped within 5 s; skips rise about 3.5 s after a section change; each song's skip pattern is distinctive and consistent across countries | Spotify | 100 songs, over 3 billion skips | [Montecchio, Roy & Pachet 2020, PLOS ONE](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0239418) | MEASURED | Via summariser |

No study was found tying notes-only opening features (opening interval, starting degree, pickup or downbeat) to liking or success, nor a count of hymn or folk openings.

## Suggestions for the maintainer

All notes-only, each to be set down in a PREDICTION file before any count. Real data: the Hooktheory clips (section-final chords), the RS200 and McGill Billboard sets the project holds, the Open Hymnal and Bach chorales, and the Essen and Nottingham tunes for folk closure.

- **RV7.1 A closure ladder, checked first.** A notes-only score at each phrase end (bass 5–1 or 4–1, melody degree, final note on a strong beat, long final note, stepwise arrival). Before use, check that on labelled Mozart and Haydn cadences it ranks PAC above IAC above HC above deceptive and evaded.
- **RV7.2 Internal half-closes.** Share of internal phrase ends on V or on melody degrees 2, 5 or 7. Supported if real songs sit in a middle band (classical half cadences are 34 to 36%) with the final phrase on tonic; set the engine's band from real songs of each style.
- **RV7.3 Rare surprise endings.** Deceptive and evaded endings as a share of phrase ends. Supported if real songs stay under about 10%; flag engine songs above it.
- **RV7.4 The Amen close allowed.** V–I, IV–I and bVII or bVI to I at section ends, by style. Supported if real rock and pop show IV–I in a large minority; then the engine should not score it below V–I.
- **RV7.5 Phrase-final degrees.** Correlation of the engine's phrase-final scale degrees with the key profile. Supported if real folk and hymn tunes reach about 0.87 and the engine sits near it.
- **RV7.6 The last phrase falls further.** Fall over the last five notes in the final phrase against earlier phrases, and how often the final note arrives by step down. Supported if real songs show the gap (about 2 against 0.65 semitones in the folk figure).
- **RV7.7 Verse, prechorus and chorus endings.** Non-tonic endings by section in labelled real songs. Supported if prechoruses end off tonic most often and choruses least; no published count exists.
- **RV7.8 Boundaries from the notes.** A boundary strength made of rests or timing gaps, long notes and a rise in surprise, against labelled section and phrase boundaries in real songs. Supported if it reaches the published model level (F1 about .78 to .83).
- **RV7.9 Weight the whole song, not the ending.** In any song-level score the engine keeps, the average moment should weigh more than peak and end together (published regression about .59 against .26). A score that is mostly the ending would contradict the memory data.
- **RV7.10 The first phrase as the opening window.** Beats to the first sung note and to the first title syllable, and how much changes at the first section boundary, in dated real songs. Report these as norms; the same-artist null means they should not be scored as hit predictors.

## Gaps

No study that changes only a song's ending and measures liking; no measured liking or interest for open endings; Boltz 1989 on rhythm and good endings (behind a bot check, not bypassed); Joichi 2006; Huron's closure statistics (only unauthorised copies found, not used); Temperley's *Music and Probability*; counts of verse against chorus endings and of hymn midpoint half cadences; notes-only opening features tied to anything; Krumhansl 2010 and Gjerdingen and Perrott 2008 at first hand.
