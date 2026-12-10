# The ears we hold (test songs, 10 Dec 2026; station 2 of `coord/ASSIGNMENTS_grind.md`)

**Mantra:**
- **Engine checked:** Module 11.23 and fix 2.2 for the ledger's inputs; Windows 45, 46 and 90 for what an ear can and cannot tell; `studies/production/OUTSIDE_MARKS.md`; the P1 and P2 folders.
- **Goal:** know from the notes alone that the music works; this file says which human judgements can check a principle's prediction, and how far.
- **Mathematics first:** nothing here is a reading. These are the checks a prediction is held against after it is written down.

Every set below is a place where a person (or many people) chose or responded, with the notes of both sides, or the notes in time beside the response. For each: how many judgements, how clean they are, what they can check, and what they cannot.

## Summary

| set | judgements | who | notes held | cleanest use | cannot check |
|---|---|---|---|---|---|
| P1, the writer's choices | 23 pairs indexed; 12 with both sides as records; 11 with places (`PLACES.json`) | the writer (6 pairs his own), the session, a reviewer, an outside rater | yes, print-chain records | a local reading at a named place (bench B1) | anything general: about twenty choices, one ear, mostly one style |
| Rated songs | 7 songs with a mark or a ranking by construction | outside AIs (prompt on record for 2 only); the writer | yes (records; the nines' as production JSON) | a gross order: nines above the bare records; the original above V3 (bench B4) | fine order; the three nines among themselves; anything that separates notes from production |
| Raters' sentences | about 10 sentences, on V3 (5.5) and the parts of 70 and 76 | outside AIs | yes | naming what a reader heard as wrong, by part | a number; V4 was never rated (the writer's choice) |
| CoCoPops moment ratings | 100 songs × 4 raters × 2 dimensions (valence, arousal), per timestamp; rms beside | listeners in the original study | melody, syllables, chords, section labels; no parts | within-song moments, Window 45's design (bench B3); a principle that predicts **where** | parts; whole-song worth; meaning of the words |
| CoCoPops damaged copies (T1 on CoCoPops) | 770 copies on 77 songs | (no ear: damage pairs) | yes, outside the repo | a floor: does a reading see its own damage | ranking two sound songs |
| P2, hymn printings | 151 tunes matched to Hymnary (129 by incipit) | congregations and editors over centuries | yes (Open Hymnal ABC, stanza 1 soprano) | a slow, collective choice, year held | style is a confound (the effect sits in English hymns); one corpus; mostly American hymnals |
| P5, PDMX favourites | about 1,830 pairs (same song, two arrangements) | site users (favourites per view) | yes | none found: a clean null even on track count | judged a poor ear by the maintainer |
| Whole-song collective outcomes | covers (Discogs-VI), chart peak and weeks (CoCoPops, McGill), Rolling Stone 500 | the public | yes (Hooktheory, Lakh, CoCoPops) | at most a large-sample sanity check | the notes: fame, age and production swamp them (Window 90); mostly spent (`studies/judging_data/README.md`) |
| The writer's blind word picks | 21 ("which line will people quote") | the writer | words only | a lyric study | notes |

## P1, the writer's own ear (`studies/ears_to_notes/P1/`)
- **Count** (INDEX.md, fifth batch): 23 pairs.
  - Both sides as records: 12. Song 29 twice, 25, 29's seed, 32's original against V3, 60, 51, 45, 43 twice, 49 twice.
  - Not reproduced: 3. Cannot be tried: 1. Not tried: 1. Described only: 6.
  - Places for the 11 with records are in `PLACES.json`.
- **Clean:** the writer's own 6 (ASSESS_V1.md), above all the four whose places he named in words: 29 verse 4 against the refrains; 51 the chorus chant; 45 verse 2's opening and the rushed line; 60 the chorus's climb. The session's own choices (songs 25 to 28) are less clean. Pair 16 (60) went against the session's chant rule.
- **Checks:** a reading at the pair's place. It must put the set-aside side worse.
- **Can't check:** generality. One ear, about twenty choices, nearly all 4/4 pop and ballad. A rule that passes here must pass P2 or P3 too (`PLAN_ears_to_notes.md`).

## Rated songs (`studies/production/OUTSIDE_MARKS.md`)
- **Marks:**
  - 52, 54 and 55 "into the nines" (exact figures not on record; productions with hand arrangements);
  - 70: 6.6 (melody 6.5, rhythm 6, chords 6.5, words 8, words on the tune 6);
  - 76: 6.4 (melody 6.5, rhythm 6, chords 6, words 7.5, words on the tune 6);
  - 32 V3: 5.5 (melody 5.5, harmony 5, arrangement 5);
  - 32's original: ranked above V3 by construction (the writer's quality bar);
  - V4: not rated.
- **Clean:** only 70 and 76 share a prompt on record. The nines differ from the rest in production as well as notes. V3's mark carries the key confound: the mezzo score went with the soprano songbook.
- **Checks:** seven songs can only rule a reading out. A reading that puts V3 or 76 above a nine fails. No reading can be ruled in on seven (OUTSIDE_MARKS.md, point 1).

## Raters' sentences
- **V3:**
  - melody "square and repetitive";
  - piano figure "almost non-stop";
  - strings on "block triads";
  - cello "generic";
  - the turn at "Mary" a mechanical gear change.
  The rater also marked the two keys as a fault (the mezzo score sent with the soprano songbook).
- **70 and 76:** marks by part, no sentences on record beyond the parts' numbers.
- **The writer's own words on the sheets** (29 Nov):
  - 70 and 76 "really simplistic";
  - the rewrites' full score "like a C first year music theory class wrote this";
  - the Gardener original: "This is the level you need to get to."
  These are judgements on whole songs, not pairs.
- **Checks:** what a principle should see as wrong in V3 (parts on the voice's rhythm, a sudden turn) and in 70 and 76 (simplicity). Each sentence is a prediction target, not a measure.

## CoCoPops moment ratings (`/home/claude/corp/CoCoPops`, outside the repo; CC BY-NC 4.0)
- **What it holds:**
  - 100 Billboard songs (`*.varms.hum`) with four raters' valence and arousal at each timestamp, and the recording's rms;
  - the melody in kern, syllables (no stress: from CMUdict), chords (Harte and roman), section labels, the lead instrument;
  - no parts.
- **Clean:** within song, demeaned, errors by song (Window 45's design) removes artist, era and exposure. Four raters let a sign be checked in each. Effects found so far are small: D2 +0.10 sd.
- **Checks:** a principle that says where in a song a response should rise or fall (B3).
- **Can't check:** parts and texture (only loudness steps, 70 boundaries); whole-song worth.
- **Beside it:** T1's kinds on 77 of these songs (770 copies, k5, k10, k6, k7, k13; `run_cocopops.py`). Judging research read four checks on them (three pass).

## P2, hymn printings (`studies/ears_to_notes/P2_open_hymnal/` on luthier-v8-stage1; `P2_controls/` on main)
- **What it holds:** 151 whole hymn tunes with words (Open Hymnal, public domain), Hymnary's printing counts (CSV export), the tune's year, and a style mark.
- **Clean:** year held; incipit matching fixed the title noise; fermatas read as holds.
- **Checks:** a slow collective choice. Hymnary's hymnals are mostly American, and within styles only English hymns carry the effect. The maintainer has closed it as a line of work (17:17); it stays filed as one check of a law about room at a line's end.

## Not held
- The open rated-melody sets of P3 (Mas-Herrero's 240 melodies with liking ratings; Gold's melodies): research vectors is fetching.
- PMEmo: its annotations come only with its MP3s, so it is blocked.
- Draft-against-revision sets (P4): none in hand.

## Module 11.23's code and calibrations: not in anything we hold
Searched 10 Dec, 17:40 to 18:00 ET:
- **All nine branches of RightRevJF/ZenEng-Pipeline, with full history** (unshallowed: 2,166 commits): no `attention.py`, no `search/calibrations.json`, no file of the ledger's percentiles. No such file was ever added and later deleted.
- **RightRevJF/Zeneng** (the web app's name): the repository is empty.
- **The writer's Google Drive:** only paper versions (ZenEng_v54 to v80) mention the files. `zeneng-pipeline.zip` (7 Nov, 989 KB) is this repository's first commit (c6f3dca9, 7 Nov 06:37 ET); it holds `lib/pop/pop_ppm.pkl` and `lib/pop/pop_calibration.json` (keys cal, mu, sd, real_knn, Z: the composite's calibration, not the ledger's).
- **What we do hold of 11.23's inputs:** the melody expectation model (`lib/pop/pop_ppm.pkl`, Window 46, orders 0 to 3, Witten-Bell) and the paper's printed numbers (precision anchors 1.549 and 2.067; thresholds 7.248 and 9.005; registered ceiling 6.913; repeat discount 0.6).
- **Missing:** the chord expectation model.
This agrees with the songwriting session (16:44) and the maintainer's ruling (17:17): rebuild the melody channel from the paper's numbers, and mark the chord channel absent.
