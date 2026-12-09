# Research vector 61: R6, moment-level listener responses to songs

9 December 2026, at the maintainer's order of 16:58: every published dataset or study with continuous or moment-level listener responses (real-time arousal or valence, time-stamped chills, skin conductance, skips and replays), with the music, what was measured, the format, the licence, and whether it can be aligned to notes under our limits. Three searches were run in parallel (continuous ratings; physiology and chills; skips, replays and segments). Every figure below was read from a page with a URL; the full notes, with a URL for each figure, are in `/home/claude/research_notes/R6 moment level responses/` (three files, about 13,000 words) and can be committed on request. Nothing here judges the engine or its paper. Items are numbered RV61.k.

Nothing was downloaded. No audio, no YouTube statistics, no TheSession.org data, no McBride et al. melody data and no Hymnary.org pages were touched.

## For Jason

The ratings the paper already uses (CoCoPops, 100 chart songs rated second by second while people listened) are still the only source anywhere that puts listeners' moment-by-moment ratings in the same file as the melody, the chords and the words. Nothing better has been published.

Three new things are worth having. A set of 200 video-game pieces rated moment by moment directly on the written notes. A handful of classical sets, rated moment by moment, whose music has public-domain scores. And a clear measured answer to "how long after the event should we look": the body answers in 1 to 4 seconds, a chosen action (skipping, tagging a song) in about 3 to 9 seconds.

## RV61.1 What CoCoPops carries (for J6)

Read from the release's own README (Billboard folder) and the ISMIR 2023 paper.

| Item | What it is |
|---|---|
| Rated songs | 100 files with the extension `.varms.hum` |
| Ratings | `**valence` and `**arousal` spines, each with **four separate raters' traces** stored as four space-separated stops on a 0 to 127 scale; 2 Hz (every 500 ms); 8 raters a song in all (4 for each dimension); 80 raters, mostly Georgia Tech students who were not music majors, each rating 10 songs |
| Same file | `**kern` melody, `**silbe` syllables, `**harte` and `**harm` chords, `**timestamp`, `**phrase`, and `**rms` (the recording's rolling loudness) |
| Not in the file | No audio. No parts or instruments: loudness (`**rms`) is the only reading of texture |
| Licence | **The repository README now reads "CC BY-NC 4.0"** and says commercial use needs the authors' written permission. The ISMIR paper said CC BY 4.0. The README is the later statement |

Because each rater's trace is kept separately, a test can be run per rater as well as on the mean (OUR INFERENCE: four traces a dimension give a check on whether an effect is carried by one rater).

## RV61.2 Sources already aligned to notes

| # | Source | Music | Responses | Format, where | Licence | Use |
|---|---|---|---|---|---|---|
| 1 | **CoCoPops** (Arthur and Condit-Schultz 2023) | 100 Billboard songs, full | Valence, arousal; 2 Hz; 4 raters each | Humdrum, GitHub | CC BY-NC 4.0 (README) | On disk. All six J6 candidates that need words can be read only here |
| 2 | **VGMIDI** (Ferreira and Whitehead 2019) | Video-game music as piano MIDI, 26 s to 3 min; 200 labelled pieces (README; an arXiv version says 95) | Valence-arousal time series drawn on the MIDI itself; 30 Mechanical Turk raters a piece | MIDI and CSV, GitHub (`vgmidi_labelled.csv`) | **None found** (`LICENSE` 404 on both branches) | No words, so it can test the register, loudness, return and chord candidates (J6 2, 5, 6) but not those tied to words. Licence and whether raw per-rater series are released must be asked |
| 3 | **Egermann, Pearce, Wiggins and McAdams 2013** | Six solo flute pieces: Hindemith, Poulenc (recorded); Varèse *Density 21.5*, Debussy *Syrinx*, Bach Partita in A minor Corrente and Sarabande (live) | Continuous unexpectedness or arousal/valence ratings; skin conductance, heart rate, respiration, facial EMG at 256 Hz; N 50 | Each live note aligned by hand to MIDI events | No data statement: **ask the authors** | The only study with body responses already aligned note by note. *Syrinx* and the Bach movements have public-domain scores |

## RV61.3 Sources alignable to public-domain scores

| # | Source | Music | Responses | Where | Licence | Note |
|---|---|---|---|---|---|---|
| 4 | **Coutinho MP DB2 and DB3** (Zenodo 345944) | DB2: 9 Romantic classical pieces, 43 to 240 s; DB3: 8 Hollywood film pieces | Valence, arousal; 1 Hz; 39 and 52 raters | `annotations.zip`, **19 KB** | **CC BY 4.0** | Labels included. Piece titles are in the 2011 and 2013 papers, not the record. DB2 likely has public-domain scores; DB3 does not |
| 5 | **TenseMusic** (Barchet, Rimmele and Pelofi 2024) | 38 classical excerpts, baroque to atonal, 60 to 90 s, plus Schubert's "Morgengruss" whole | Continuous tension, 60 Hz; 24 raters | OSF zspuw | Article CC BY; data licence unread (OSF would not render) | The OSF project also holds audio, which must not be downloaded |
| 6 | **Belfi et al. 2021** | Two Sousa marches, Holst *First Suite* mvt 3, Vaughan Williams *English Folk Song Suite* mvt 3 | Felt pleasure, 1 Hz; 32 raters, live and lab | OSF c5d3h | Unread | Wind band; live concert |
| 7 | **Vuoskoski et al. 2022** | 7 excerpts, 2 to 3 min (Allegri, Vltava and five copyrighted) | "Being moved", sadness, joy, beauty, connection, warmth in the chest, chills; 1 Hz; about 415 raters | OSF xgj85 | Unread | The only continuous "being moved" data found |
| 8 | **Czepiel et al. 2023** | Bach BWV 874, Beethoven Op. 10/3 ii, Messiaen; live and recorded piano | Heart rate, respiration, skin conductance, EMG; N 25 | OSF edzu9 | Unread | Whether raw time series (not section means) are posted is unverified |
| 9 | Request only | Czepiel 2021 and Tschacher 2024 (Beethoven Op. 104, Brahms Op. 111 string quintets; N 98 and 695, body measures); Farbood and Upham 2013 ("Morgengruss", tension at 10 Hz, N 25); Lehne et al. 2013/14 (Mozart, Mendelssohn, Schubert, Tchaikovsky piano, tension every 10 ms, N 25) | | "From the corresponding author on request" or no statement | | All public-domain music: an email could yield data that align to scores |

## RV61.4 Real listener behaviour with time stamps

| # | Source | Music | Responses | Licence | Can it meet notes? |
|---|---|---|---|---|---|
| 10 | **Shazam SRD-O** (Kaneshiro et al. 2017) | 20 Billboard year-end hits of 2015 | 188 million tag times within the song | CC BY-NC-ND 3.0; about 4 GB | Not in CoCoPops or McGill; the songs would need new transcriptions |
| 11 | **Montecchio, Roy and Pachet 2020** | 100 popular Spotify songs | Skip profiles from over 3 billion skips | CC BY 4.0; 22.4 MB | No: Spotify withheld the songs' identities |
| 12 | **Hooked!** (Van Balen et al. 2015) | 321 pop songs, 99 transcribed | Recognition speed per segment, 973 players | Not released | **Ask the authors** (Burgoyne, Amsterdam). The 99 transcriptions and segment data would fit the return and repetition candidates |
| 13 | **SSME** (Yadati et al. 2014) | 402 Creative Commons dance tracks | Time-stamped listener comments at drops, builds and breaks | Tracks CC; annotation licence unread | No transcriptions |
| 14 | Not usable | MSSD (skips in buckets only, tracks anonymised); "Most replayed" sets (exclude music, built from YouTube statistics); no published sing-along onset data | | | |

## RV61.5 Body responses and chills, open data

| # | Source | Music | Responses | Licence | Note |
|---|---|---|---|---|---|
| 15 | **NMED-T** (Losorelli et al. 2017) | 10 named electronic and pop songs, full | 128-channel EEG; beat tapping on 35 s excerpts; N 20 | CC BY 3.0; 39 GB in all (tapping files small) | No audio; songs would need transcription |
| 16 | **ChillsDB** (Schoeller et al. 2023) | 204 chill-eliciting videos (music, film, speech) | One most-likely chill time per stimulus | CC0 | Keyed to YouTube IDs; coarse |
| 17 | **Bannister and Eerola 2018** | Sigur Rós *Glósóli*, Holst *Jupiter*, Steven Wilson *Ancestral*, each whole and with its chill section removed | Continuous chill slider, skin conductance; N 24 | Harvard Dataverse; licence unread | Chill sections time-coded in the paper |
| 18 | **Chabin et al. 2020** | Listeners' own chill pieces | 256-channel EEG, chill button; N 18 | figshare; no licence shown | Piece titles not given |
| 19 | **PMEmo** (Zhang et al. 2018) | 794 pop choruses | Valence, arousal at 2 Hz, with skin conductance | MIT (software wording); archive bundles copyrighted MP3s | Metadata only; choruses only, so no section starts |
| 20 | Not open | Benedek and Kaernbach 2011 (goosebumps timed by camera, N 50); Mori and Iwanaga 2017 (198 listener-chosen songs with words, chill and tear buttons plus body measures, N 66); Salimpoor 2009 and 2011; Grewe 2007 and 2009 | | | |

Continuous ratings with no notes behind them: DEAM (1,802 excerpts, 2 Hz, BY-NC), MERP (54 songs, 10 Hz, 277 raters, CC BY 4.0), MuVi (81 music videos), MoodSwings Turk (15 s clips). Not moment-level at all: ChiM (a list of 988 chill pieces with no times), the FAV corpus (one favourite 15 s excerpt a piece), EMMA, MUSIFEAST-17. No worship-song continuous ratings were found.

## RV61.6 How long after the event to look (MEASURED)

| Response | Lag after the event | Source |
|---|---|---|
| Skin conductance rises, heart rate dips, after an unexpected note | 1 to 4 s (read in 1 s bins from −1 to +6 s) | Egermann 2013, N 50 |
| Skin conductance after a chill press | 0.6 to 2.7 s; skin conductance level 8.6 to 15 s | Mori and Iwanaga 2017, N 66 |
| Pleasure before a chill | Rises 6 s before (+0.19) and 3 s before (+0.34), falls after | Salimpoor 2009 |
| Skips after a section boundary | About 3.5 s | Montecchio 2020 |
| Shazam tags after the voice enters or the first chorus | About 9 s (the authors call the figure speculative) | Kaneshiro 2017 |

OUR INFERENCE for J6's "bars after": at a typical pop tempo a bar of 4/4 lasts about 2 to 2.5 s, so a felt response belongs in the event's bar and the next one, and a chosen action two to four bars later. A window of the event bar plus two bars after covers the measured lags.

## RV61.7 Mechanisms already reported, by J6 candidate

| J6 candidate | What the literature reports | Strength |
|---|---|---|
| 1. Silence before a key word | **No study found tests it** | Untested |
| 2. Register lift at a section start | Guhn 2007: some chill passages widen the overall frequency range; Grewe 2007: melody in the vocal register (both read through reviews) | Measured, secondhand |
| 3. Loudness step at a boundary | Grewe 2007: "the entry of a voice and changes in volume were the most reactive patterns"; Guhn 2007: sudden dynamic leaps; Czepiel 2021: loudness predicted shared skin-conductance responses (Beethoven, coefficient 76.2, SE 17.4) | Measured |
| 4. Peak after preparation | Salimpoor 2009: pleasure climbs over the 6 s before a chill; Salimpoor 2011: caudate activity rises over the 15 s before | Measured |
| 5. Return after contrast | Czepiel 2021: the most shared responses cluster at "transitional passages, formal boundaries, and phrase repetitions" (no sizes) | Measured, descriptive |
| 6. Chord surprise at the turn | Sloboda 1991: new or unprepared harmony brings shivers, appoggiaturas bring tears (read through reviews); Egermann 2013: note-level surprise raises skin conductance (pitch only) | Measured |

R5 takes these up next as rules with their mechanisms.

## RV61.8 Routes by request (none sent)

Each would need an email from the project, which this window has not sent: Egermann et al. 2013 (note-aligned flute data); Burgoyne for Hooked! (99 transcribed songs with recognition by segment); Czepiel and Tschacher (quintet concerts, scores public); Farbood and Upham, and Lehne et al. (tension on public-domain music); Mori and Iwanaga (chill and tear times in songs with words); Ferreira (VGMIDI licence and raw series).

## What this window could not read

OSF project pages rendered empty and the OSF interface was refused, so the licences of TenseMusic, Belfi, Vuoskoski and Czepiel 2023 are unread. Harvard Dataverse was refused, so the Bannister and ChillsDB file lists are unread (ChillsDB's CC0 comes from its article). The VGMIDI ISMIR 2019 paper, Egermann's data statement, the Lehne 2013 paper, the MoodSwings download page and the Guhn 2007 and Grewe 2007 primary papers were not read.

## Addendum, 9 December evening: the two small files read (the maintainer's yes, 17:59)

- **Coutinho MP DB2 and DB3** (Zenodo 345944, `annotations.zip`, 19 KB, CC BY 4.0; held outside the repository): 17 files of mean arousal and valence at 1 Hz, one row a second, normalised. The DB2 rows match the nine pieces of Coutinho and Cangelosi 2011 (Emotion 11:921) by length: Albinoni Adagio (200 s), Grieg "In the Hall of the Mountain King" (135), Bach BWV 860 Prelude (43), Beethoven Romance No. 2 (123), Chopin Nocturne Op. 9 No. 2 (157), Mozart K. 137 "Allegro di molto" (155), Debussy *La Mer* II (184), Liszt Liebestraum No. 3 (183), Bach Chaconne in Busoni's transcription played by Pletnev (240). 39 raters, **felt** emotion, EMuJoy mouse tracking. Most scores are public domain (the "Albinoni" Adagio is Giazotto's of 1958 and is not; the Busoni transcription is a separate score). **Limit:** the excerpts are shorter than the works and their start times in the recordings are not given, so note alignment needs the excerpt boundaries from the authors.
- **VGMIDI's `vgmidi_labelled.csv`** (read, not committed): 204 rows, 194 pieces, each a MIDI **phrase** with **binary** valence and arousal (+1 or −1): 76 positive-positive, 62 positive valence with low arousal, 39 negative-high, 27 negative-low. **It holds phrase labels, not time series**; the per-rater traces are not in it. It cannot carry a within-song test; at most a phrase-level check of valence cues.
