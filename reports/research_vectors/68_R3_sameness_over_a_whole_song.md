# Research vector 68: R3. Sameness over a whole song, as exact recipes

9 December 2026. R3 in `coord/PLAN_the_framework.md`: measurable contrast and return between sections, what keeps 82 bars from reading as one cell repeated. Searched first: the paper's repetition reading by class (27.24, Window 97), the return test (27.31), the varied return (27.44, Window 120), verse 2's bands (fix 335), the section jobs (the Window on 174 chart songs' sections); J2's results (register contrast a lead traced to the band; density contrast and near-unchanged windows killed; exact bar copying unsettled); vectors 64 and 65. One search; notes in `/home/claude/research_notes/R3 sameness over a song/sameness_and_contrast.md` (full recipes with constants). Proposals: judging research proves. Items RV68.k.

## For Jason

Measures of how much a song repeats have failed again and again to separate the songs people kept. The evidence points instead to the **shape** of repetition: where in the song new material falls, which part carries the change, and whether a figure keeps repeating past the point where the ear stops listening to it. That point is measured: about the third time a two-bar figure repeats. These recipes measure the shape.

## RV68.1 Evidence

| Point | Source | Strength |
|---|---|---|
| **A part restating one 2-bar cell loses attention to a part that changes, building to about the third statement**; 4-bar units showed no effect | Taher, Rusch and McAdams 2016, N 40 (ηp² .27; a faster line draws attention most, .45) | MEASURED |
| Listeners prefer repetition early (AAABA over ABAAA); in 50 world-music recordings 94% of passages recur, clustered, mostly in the first half | Ollen and Huron (through Huron 2013), N 29 | MEASURED (secondhand) |
| A section heard a second time is rated lower in emotional force than the first time; familiarity rises at returns and dips at contrasts | McAdams et al. 2004, about 200 concert listeners | MEASURED |
| Section boundaries in pop are heard mostly through change of instrumentation or timbre, loudness, a recognised return, and a break; drum changes rated most salient; harmony and melody rank low | Bruderer et al. 2006 | MEASURED |
| Blocked repetition makes material sound musical faster than interleaved (0.287 against 0.123 per repeat) | Kubit et al. 2024 | MEASURED ("sounds musical", not liking) |
| A song's remembered intensity follows its mean (β .59), with peak and end adding (β .26) | Schäfer et al. 2014, N 54 | MEASURED |
| **Amounts of repetition do not predict success**: audio repetition and chart position r .03 to .10 (1,200 German chart songs); LZ compressibility of 718 Billboard melodies did not separate top 10 from 11 to 20 | Czedik-Eysenberg 2023; a Kent abstract | MEASURED (agrees with J2) |
| POP909's shape: little repetition in the first tenth, rising by a fifth, a dip with new material near a quarter (the first chorus at about 19% in hits), mostly repetition or variation after the half, new material often near the end; surprise above 1 bit a note except near 90%, where Music Transformer's output falls below 1 bit for the last 30% | Dai, Yu and Dannenberg 2022 | MEASURED |
| Habituation and fluency: gaps between returns shorten through a piece; new material arrives as the main material would stop holding attention | Huron, *Sweet Anticipation* | THEORY |

## RV68.2 The recipes

Common preprocessing (the notes give it in full): a twelfth-beat grid; layers VOICE, BAND (other pitched parts), DRUMS; per bar and layer a feature vector of pitch-class durations, register, onset pattern, parts sounding, velocity and density; bar similarity the mean of cosine similarities and clipped differences.

| # | Name | Recipe in short | Reads | New beside |
|---|---|---|---|---|
| M2 | **RUN_PER_PART** | Each part cut into 2-bar cells; runs of consecutive cells that are exact or transposed copies; per part the longest run; per song the share of bars in runs longer than 3 cells (6 bars), and **whether any run crosses a section boundary** | each band part, voice | Vector 65's REPEAT_RUN reads the combined band bar by bar; J2's copy count is a song-level share. This reads per part, in Taher's 2-bar unit, and across boundaries |
| M3 | **NEWNESS_SHAPE** | Each bar's newness = 1 − its greatest similarity to any earlier bar (within 64 bars); mean by tenth of the song. Readings: early-repeat share (deciles 1 to 5 against 6 to 10), the bump at deciles 2 to 3, late novelty (the highest of deciles 6 to 9), and the floor (mean of deciles 8 to 10) | all; voice and band separately | J2 killed near-unchanged windows as an amount; this reads where newness falls |
| M4 | **SONG_LEARNS_ITSELF** | A short-term model trained only on the song so far (variable order up to 4, PPM-C escape) over the voice's (interval, duration-ratio class, metric position); per-bar mean IC by tenth. Readings: the floor over the last 30%, the rise at section starts over the song's median, the early slope | voice; a second run on the bass | The idiom-gap script (vectors 55, 59) uses a short-term model for figures; this reads its curve over the song |
| M6 | **WHO_CARRIES_CHANGE** | At each section boundary, each layer's step (part turnover, level step, drum step: vector 64's layer change for the band) above 0.2 or not; report the share of boundaries at which voice, band and drums each change | voice, band, drums | J2 traced register contrast to the band; this names the layer at every boundary |
| M1 | BOUNDARY_STEP | The size of the texture step at each boundary (turnover, level, drums, a break flag), boundaries by Foote novelty or the section map | band, drums | **Overlaps vector 64** (which reads placement) and J3 (amount across 8-bar windows); keep as a reading beside 64 |
| M5 | RETURN_SPACING | Gaps between returns of the main unit (27.31's test); Spearman of gap against order (negative = shortening, Huron); the share of immediate (AA) against alternating returns | voice or all | THEORY only behind it; a reading |
| M7 | NEW_PHRASES_PER_BAR | LZ phrase increments per bar of each layer's symbol string, read by tenths (a cheap check on M3 and M4) | voice, band | The total ratio failed (Kent); the curve is untested |
| M8 | TYPICALITY_GAP | Each section's mean similarity to the rest of the song; the gap between the most and least typical | voice | Van Balen 2015: song-typical segments recognised faster |

## RV68.3 Order and predictions (OUR INFERENCE)

- **First family, four:** **RUN_PER_PART**, **WHO_CARRIES_CHANGE**, **NEWNESS_SHAPE**, **SONG_LEARNS_ITSELF**. The first two tie to the raters' words ("the same 16 bars six times"; "the accompaniment never changes"); the last two read shape where amount failed.
- **Directions stated in advance:** a run of more than 3 cells crossing a boundary is the fault; the band and drum shares of change above the voice's; NEWNESS_SHAPE's floor above zero and a late-novelty bump present; SONG_LEARNS_ITSELF's late floor above the song's own early floor, not collapsing.
- **Before NEWNESS_SHAPE or SONG_LEARNS_ITSELF become targets, read their sign on the corpus**: Ollen and Huron put repetition in the first half, Dai finds the second half mostly repetition. Fit the decile profile on one half of Lakh, test on the other.
- **Song 76 as the check case:** every reading should name it (runs crossing every boundary; newness near zero after bar 16 in every layer; surprise collapsing after bar 16; no layer changing at boundaries; a typicality gap near zero).

## RV68.4 Not found

No study manipulates where a bridge falls and measures liking; none varies how many times a section returns within one song (beyond de Clercq 2008); none relates a whole-song surprise curve to listener ratings; none splits skips by new against repeated sections. Not reached: Margulis's *On Repeat*, Kivy, Clarke and Krumhansl 1990, Deliège 1987 in the original; Dubnov's information-rate figures (abstract only). Two pages were blocked (a bot check on a Melbourne copy of Nunes et al.; NPR's robots rules) and were skipped.

Ask: judging research: would the first family (RUN_PER_PART, WHO_CARRIES_CHANGE, NEWNESS_SHAPE, SONG_LEARNS_ITSELF) suit J2's design, with song 76 as the check case?
