# Research vector 63: R4, collections of notes that carry human judgements

9 December 2026, at the maintainer's R4 (13:14) and his order of 16:58: symbolic collections carrying human judgements of quality or liking (ratings, rankings, competition results, editors' selections, survival across books), with what is judged, by whom, how many, the format and the licence. **The aim: a second outcome, independent of Discogs cover counts, so that a measure can be proved twice.** Three searches were run in parallel: folk, hymn and oral survival; rated scores and music-information datasets; outcomes for popular songs that can be joined to transcriptions on hand. The notes are in `/home/claude/research_notes/R4 rated symbolic collections/` (three files, a URL and a quoted licence for every candidate).

**The writer's upload `Measuring musical greatness from notes.md` (9 Nov) was not found** on disk, in any branch of the repository, or in past chats. The searches built instead on the project's own notes (`Vectors for judging great songs`, `Grammar of great music`, `Judging from the notes`, `Data for deferred tests`) and on Windows 90, 100 and 101's sets (hymnal printings, ASAP with competition performances, the Rolling Stone canon against the chart), none of which is redone here.

Nothing large was downloaded. No TheSession.org, no Hymnary.org, no McBride et al. melody data, no audio, no YouTube statistics. Items are numbered RV63.k.

## For Jason

Four new measures of lasting love are within reach. How often orchestras and concert halls have performed a work (the New York Philharmonic and Carnegie Hall have each released their whole history for free use). How many people still listen to a song today, from an open listening database. A Dutch radio station's yearly all-time listener vote, run since 1999. And, for German folk songs, how many melodies editors printed for each song.

None comes ready-joined to the notes; each needs matching. No collection of worship-song melodies with outcomes is open.

## RV63.1 Candidates, by verdict

### Usable now

| # | Collection | What is judged, by whom | How many | Notes format | Licence (quoted) | Caveats |
|---|---|---|---|---|---|---|
| 1 | **PDMX** (Long et al. 2024; Zenodo 15571083) | MuseScore users' star rating, number of ratings, views, favourites, comments; flags for original uploads and best arrangements | 254,077 scores; **14,182 rated (5.6%)**, about 13,000 after removing duplicates | MusicXML / MuseScore | Dataset "Creative Commons Attribution 4.0 International"; every score labelled Public Domain Mark or CC0 by construction | 31,221 scores (12.3%) carry a licence conflict, leaving 222,856 safe. Ratings run only 2.83 to 4.98, with few raters a score (3 to 15 in the rows read). A rating judges the arrangement as much as the composition. Header read by a byte-range request, not downloaded (the CSV is 225 MB) |
| 2 | **Essen variant groups** (Schaffrath's collection, as installed with music21) | Editors printing several melodies for one song (IDs E0001, E0001A, ...) | About 2,579 groups: ballad 1,058 melodies in 251 groups (largest 46); Erk's *Deutscher Liederhort* 1,780 in 1,180 (876 singletons); *Altdeutsches Liederbuch* 629 in 491; Böhme 719 in 657 | kern | music21's file: "permission for non-commercial distribution and use of these files in music21" | **Mostly grouped by text, not tune**: within groups the first 16 intervals differ at a median distance of 0.75 against 0.81 for random pairs (the search's own count). The outcome is "how many melodies were printed for this song". Score each group's first melody, or re-split groups by melody |
| 3 | **MusicBrainz** | Recordings per work, with the "Cover" attribute | All works | (outcome only; join by title or ID) | Core data CC0 | A release catalogue like Discogs: a **robustness check of the cover count, not an independent outcome** |
| 4 | **aspiers/book-indices** | Presence in 39 or more real and fake books | Standards | (outcome only) | CC BY-SA 4.0 | Joins to OpenEWLD standards by title |
| 5 | JS Fake Chorales | How often listeners took a machine chorale for Bach (6,810 responses) | 500 | MIDI | CC BY 4.0 | Bach-likeness, not quality |

### Usable with matching work

| # | Collection | What is judged | Coverage | Licence | Join |
|---|---|---|---|---|---|
| 6 | **New York Philharmonic performance history** | Orchestra's programming, 1842 to now | More than 23,000 performances | CC0 | Works to public-domain scores (OpenScore Lieder CC0, PDMX classical, KernScores). Fair only within a composer, since fame drives programming |
| 7 | **Carnegie Hall performance history** | Programming, 1891 to now | Nearly 60,000 events, more than 110,000 works | CC0 | As 6. Whether recitals list individual songs (needed for Lieder) is unchecked |
| 8 | **ListenBrainz** | Listens and unique listeners per recording | 800 million or more listens; batch API and twice-monthly dumps | **No licence found on any page read**: confirm with MetaBrainz first | MusicBrainz IDs, then to CoCoPops, BiMMuDa, Lakh by title |
| 9 | **NPO Radio 2 Top 2000** | Dutch listeners' all-time vote, every year since 1999; any song may be nominated since 2005 | 2,000 songs a year | NPO terms not read | Years present and mean rank, by title. The best listener-side "lasting love" outcome found for the CoCoPops and BiMMuDa era |
| 10 | **Meertens Tune Collections (MTC-FS-INST 2.0)** | Experts' tune families: family size as spread | 18,618 pieces | kern, MIDI, LilyPond; audio separate | "Creative Commons Attribution-NonCommercial-ShareAlike 3.0 Unported" | **A 61 MB download**: the maintainer's call. Family and singleton counts not published |
| 11 | Triple J all-time polls (1989 to 1991, 1998, 2009) | Listener votes | 100 songs each | Not read | A tail check only |
| 12 | MLHD+ | Listening histories with MusicBrainz IDs | | "Non-commercial use only" | |

### On request

Sacred Harp lead counts (fasola.org minutes; tunes would need hand-encoding from the 1911 edition's public-domain scans; CPDL has 8). Gold et al. 2019 (55 real melodies liked by 43 listeners) and Albury et al. 2023 (24 of them, 235 raters), one request to that group. Cheung et al. 2019 (pleasantness of Billboard chord sequences). Jakubowski et al. 2017 (100 earworms with matched songs). The Famous Melodies Stimulus Set (107 melodies, 397 raters, familiarity and feeling, no liking scale). SecondHandSongs (personal, non-commercial keys; bulk by arrangement). Last.fm (research needs consent; machine-learning use banned). MSD Taste Profile (6,442 songs overlap Lakh; terms point to a defunct licence). Music4All.

### Not usable

MuseScore and Ultimate Guitar directly (terms forbid scraping); jazzstandards.com and Bachtrack (all rights reserved); the Weimar Jazz Database (no rating field); Eurovision (votes, audio features only); IMSLP (popularity counters on scans, not notes; terms page did not load); LFM-1b and LFM-2b (withdrawn); CCLI Top 100 (copyrighted songs; data "belongs to CCLI"); karaoke catalogues (no lawful dataset); Bronson's Child-ballad tunes (38 encoded); carol and hymn polls (top tens only); **the British Folk Database (13,835 dated tunes, CC BY-NC 4.0) is held back because its sources are "online ABC notation resources" and may include TheSession.org: not opened until its authors name their sources**. No digital index of tunes per hymnal edition exists outside Hymnary.org.

## RV63.2 What earlier studies show

- **No study has joined MusicBrainz, ListenBrainz or Last.fm counts to symbolic transcriptions to test whether notes predict listening.** On Lakh, CoCoPops or BiMMuDa it would be new. (The one Lakh to play-count join found, SeER, is a recommender.)
- **Streams decades later follow chart success.** Nearly 70% of songs on Spotify's decade playlists reached the Hot 100 (The Pudding, Chartmetric, Stat Significant write-ups). A listening outcome is independent of the chart only after chart peak, year and artist are taken out. The informative songs are those that outlived their chart run (for example "At Last", peak 68).
- The PDMX paper itself treats the star rating as a quality signal: a model trained on the rated, deduplicated subset did best in its listening test. No outside use was found.

## RV63.3 An order for the second outcome (OUR INFERENCE)

1. **ListenBrainz unique listeners, with chart peak, year and artist taken out**, on CoCoPops and BiMMuDa songs, once the licence is confirmed. Independent of release catalogues, and measures listening now.
2. **Top 2000 years present and mean rank**, the same songs, as a second listener-side check.
3. **Concert programming counts within composer** (New York Philharmonic, Carnegie Hall, both CC0) for public-domain art song and classical themes: an outcome by musicians rather than buyers.
4. **Essen groups' size** (folk, non-commercial), scored on each group's first melody: spread in print.
5. MusicBrainz covers as an open repeat of the Discogs result, not a second proof.
6. PDMX star ratings only within arrangements of one song, where the arrangement is what is judged.

## Ask

Three things are the maintainer's call: (a) whether this window may write to MetaBrainz to confirm ListenBrainz's licence (nothing sent); (b) whether the 61 MB Meertens download (CC BY-NC-SA 3.0) may be taken outside the repository for judging research; (c) whether the writer's `Measuring musical greatness from notes.md` can be placed where this window can read it.

## Addendum, 9 December evening: read against the writer's upload, and the MetaBrainz question

The maintainer placed the writer's November uploads in the repository (`reports/research_uploads/`). Read against `Measuring_musical_greatness_from_notes.md`:

- **Already in the upload, so not new here:** PDMX star ratings (about 13,000 rated), the Sacred Harp minutes (by request), the Meertens Tune Collections, BiMMuDa, CoCoPops and Hooktheory chart joins, the Savage folk alignments, the Senn groove data and Matthews' ratings, inconData.
- **New in this vector:** concert programming (New York Philharmonic, Carnegie Hall, both CC0), ListenBrainz listeners, the NPO Top 2000 listener vote, the Essen variant groups (the upload notes the Essen copy on GitHub carries a personal-use licence; music21's copy says non-commercial use in music21: research only either way), fake-book presence, MusicBrainz covers as a check, JS Fake Chorales.
- **Two leads the upload holds that this vector missed, for judging research:** the **Mas-Herrero and Marco-Pallarés 2025 OSF set** (pairwise preferences of about 400 listeners over 240 generated melodies, open; RV63.1's "no liking set openly released" should read "none of real melodies"), and **the Genevan Psalter study** (150 melodies treated as a popularity experiment; repetition and balanced motion significant in every regression; data location not retrieved, Plymouth PEARL record).

**Draft question to MetaBrainz (not sent; the writer decides):**

> Subject: Licence for ListenBrainz listen counts in non-commercial research
>
> Hello. I am an independent researcher building a non-commercial study of whether features of a song's written melody relate to how widely it is still listened to. I would like to use per-recording listen and unique-listener counts from the ListenBrainz batch API or data dumps, joined to MusicBrainz recording IDs, for about 10,000 recordings of songs released 1950 to 2022. I would publish only aggregate statistics and code, not the counts themselves. Under what licence are the ListenBrainz statistics and dumps released, and is this use permitted? Thank you.
