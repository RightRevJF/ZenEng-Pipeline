# Research vector 17: one test plan from sixteen vectors

29 November 2026. A plan only: no song analysed, no data joined, no engine change, no new reading. Sources: the sixteen reports in `reports/research_vectors/` and `reports/chords_by_section/REPORT.md`. Nothing here is MEASURED; quoted figures keep their reports' labels; groupings, order and pass levels are OUR INFERENCE.

## 1. For Jason

The sixteen reading reports gave the engine's keeper about 160 small things to check, and many turned out to be the same question seen from different sides. This plan folds them into fourteen groups, so that each group can be written down as one set of promises before any real songs are looked at. The first job is to tidy how songs are split into two halves for checking, so that one artist or one family of tunes never sits on both sides and makes a test look better than it is. After that come the still verses in waltz time, then whether real songs in waltz time land their strong words on strong beats as often as the engine asks, then simple checks on how high and how wide a tune goes for a congregation. A few questions can only be answered by people listening and reacting, or with songs we do not have, so they wait at the end of the list.

## 2. Method first

From RV9.1 to RV9.10, RV12.1 and RV12.7, merged. Where the project already does an item, close it with one line saying so (RV9's own instruction). Cheapest first.

| # | Method item | Merges | Cost |
|---|---|---|---|
| M1 | Hash on an artist key or tune-family key, not the song; fold exact duplicates, near-duplicates and covers into one unit before hashing; report how many units cross the split (target zero) | RV9.1, RV9.2 | **Cheapest.** A change of hash key plus a dedupe pass (the chords-by-section iReal scripts already dedupe on title plus composer). Most likely to change a result (artist filters moved published accuracy 8 to 25 points). |
| M2 | State power at the number of independent groups, name the smallest effect that matters, and add an equivalence test (or Bayes factor) so a miss reads "no effect" or "inconclusive" | RV9.4, RV9.5 | **Cheap.** Arithmetic in each PREDICTION file. At a few hundred songs, effects much below r = .2 cannot be seen (RV9's calculation). |
| M3 | Invariance and negative controls: rescore after transposing to all twelve keys, after a tempo change and after a change of transcription source; add one outcome the notes should not predict | RV9.8, RV8.6 | **Cheap.** Runs on the engine's own scorer, no new data. |
| M4 | Honest targets written into every file: no single-listener agreement above about .3 to .5; notes-only chart AUC near .60 to .65; anything near .75 on new artists treated as a leak until shown otherwise | RV9.10 (target part) | **Cheap.** Text only. |
| M5 | Clustered surrogates: shuffle within artist, era or genre blocks, never across | RV9.6 | Low. |
| M6 | Survivorship base rate: draw "not kept" songs from the same source as "kept", blind to outcome, and report the rate | RV9.9 | Low to medium; bites hardest in Bundle J. |
| M7 | Nuisance baseline (era, genre, fame, tempo, key only); a notes measure must beat it, not just chance | RV9.7 | Medium; metadata is patchy. |
| M8 | Newer-song hold-out as a second confirming set | RV9.3 | Medium; only where release years exist. |
| M9 | The project's own learning curve (25, 50, 100, 200, all songs; 10-fold; 3/4 and 6/8 apart), and treat any viewpoint gain under about 0.01 bits as noise until it repeats across folds | RV12.1, RV12.7 | Medium; a modelling job, needed before Bundle N. |

Three standing cautions need no data; write them into every scoring PREDICTION file as fixed rules: the song-level score weights the average moment above peak and end together (RV7.9); a lift earns no credit beyond what its higher pitch explains (RV13.10); no credit for delay, longer holds or longer builds alone, and surprise counts only where the material before it already scores well (RV16.10).

One licence rule for all bundles (OUR INFERENCE, not legal advice): a rule may be found on a research-only set, but before any number from it ships in a paid Luthier, confirm it on a CC BY, MIT, CC0 or public-domain set, or get the written licence the chords-by-section report describes.

### The data, once

| Set | Licence and use | Note |
|---|---|---|
| Hooktheory_Raw.json.gz (with the processed file) | CC BY-NC-SA 3.0 release; Hooktheory's terms bar bulk use without a written licence. **Research only** | 3/4: 283 verse, 235 chorus-family clips, 111 songs with both; 275 verse clips of 8 bars or more. 6/8 only 28 songs. Clips are excerpts, usually one section, so not whole songs. No lyric field is listed in the report |
| The 341 real 3/4 songs | The project's own filtered set; terms as its source | Not the same as the 924 clips; state which set each test uses |
| DCML Choro (31 valsas) and Distant Listening (334 3/4 movements) | CC BY-NC-SA 4.0. Research only | Parts A, B, C, not verse and chorus; full scores in Distant Listening |
| Open Hymnal | Public domain (282 of 301 files marked) | 48 in 3/4, 6 in 6/8; SATB with lyrics; no chord symbols; a few copyrighted words |
| RS200 | CC BY 4.0 | Melodies with harmony for 194 songs (vector 3); very little triple metre; analysts agree on labels about 67% |
| iReal in ChoCo | CC BY 4.0 via ChoCo, but fans' charts of mostly copyrighted songs; forum terms unchecked. Ship counts, not charts | 1,961 3/4 charts; A to D are rehearsal letters, not verse and chorus |
| Nottingham via ChoCo | CC BY 4.0 via ChoCo | 60 in 3/4, 370 in 6/8 (mostly jigs); instrumental |
| Essen | Licence not stated in the reports; check | Phrase-marked folk songs |
| Bach chorales in music21 | music21 is BSD-3 (vector 2); encodings' own terms not checked | Four-part norms, fermatas |
| McGill Billboard | Already held; terms as the project records them | Chords and sections, no melody |
| POP909 (plus Dai labels) | MIT; arrangements of copyrighted songs, so ship counts | Whole songs with melody; 28 in 3/4; what A and B mean is unverified |
| Harmonix | MIT | Sections and beats, no chords |
| SALAMI | CC0 | Sections only |
| MPB Corpus | CC BY 4.0 | No metre or sections; published counts only until a rule is written |
| Segmented Lakh MIDI Subset | Licence not checked | Verse and chorus labels on multi-part MIDI |
| Crawford's open edition; Genevan and Sacred Harp tunes; fasola.org minutes; Sacred Harp datasets; HTI and Hymnary | Crawford open; Sacred Harp minutes licence unchecked; Sacred Harp datasets have no licence file and no notes; HTI and Hymnary only with permission | No notes source for Genevan or Sacred Harp tunes is named yet |

Corpus cautions that apply throughout: the McBride et al. figures (vector 5: 71% rhythm, 51% pitch repeated, and the folk spans quoted in vector 15) are not baselines until screened for TheSession data; the pretraining corpus in vector 12 (arXiv 2506.17497) has an unnamed folk source and its figures are not baselines; Folk-RNN data stays excluded. Figures the reports mark "check" are checked against the original before entering any PREDICTION file.

## 3. Test bundles

Each bundle is one PREDICTION file. "K" is the rough number of real tests (items marked *count only* or *check* are descriptive or engineering checks and sit outside K); the pass level is .05/K. **FLAG** marks an item that could change an existing engine rule.

### Bundle A: the 3/4 still verse diagnostic

Purpose: find which measures separate real 3/4 verses from the engine's, before any engine change.

- Beat-one change share in the first 8 bars (RV1.1)
- Seconds per chord, slow against fast 3/4 (RV1.2); if supported, any rule is written in seconds
- Longest still span, opening tonic counted apart (RV1.3)
- Cadential speed-up, bars 7 and 8 against 1 and 2 (RV1.4)
- Early break and sentence completion (RV1.5, RV5.2)
- Bass on the strong beats (RV6.1)
- Motion under held chords: bass changes and onsets (RV1.6, RV6.2)
- Verse surprise and its drop into the chorus (RV2.1)
- A ceiling as well as a floor: distinct chords, unique two-bar units, no change on every beat outside hymn style (RV1.9)
- The 24-bar verse: count real 3/4 verse lengths first, then flag non-multiples (RV14.6)

Data: Hooktheory raw 3/4 clips (research only) and the 341 songs; DCML Choro valsas and Distant Listening for long sections (research only). Hooktheory gives bass only through inversions, so RV1.6, RV6.1 and RV6.2 need real bass lines: Open Hymnal 3/4 bass parts, Distant Listening scores, POP909's 28 3/4 songs. Confirm any rule on Open Hymnal, POP909 or iReal counts. Fresh engine output: yes, fresh 3/4 verses; the engine N limits power and goes in the file. Rule change: none at this stage; a measure that separates goes to an engine form behind a switch. K about 10.

### Bundle B: range and voice gates

Purpose: set the range, span and edition gates from lasting tunes, and check editions and lifts against them.

- Range window at the best key, B♭3 to D5 (C5 for unison) (RV3.10, RV11.1, RV6.10, RV15.4)
- Top note and time above C5 (RV11.2, RV13.3)
- Tessitura centre near G4 to A4, with the compass printed on each edition (RV11.3, RV15.2 *check*)
- Span and section spread (RV11.4, RV15.6)
- Hard leaps and arches: intervals over 7 semitones, upward minor sixths or more onto stressed or long syllables (RV5.8, RV10.7)
- **FLAG** Lift headroom: base peak plus lift at or below the form's ceiling (RV13.2) *check*. The engine has no key lift, so this is a new gate on hand edits, voice editions and any future lift. Song 76's hand-edited lift (peak C♯5 under the D5 alto ceiling) is the one known case; whether it also passes RV11.2 and RV15.4 turns on how long the C♯5 is held, not checked here.
- Edition checks: editions move pitch only; opposite-sex default a fifth, then one semitone either way (RV15.1, RV15.3) *check*
- Voice-load reports: time in the passaggio zone, chest-voice climaxes, set-level load, congregation's window before the leader's (RV15.5, RV15.8, RV15.9, RV15.10) *count only*

Data: Open Hymnal (public domain) for the lasting-tune tests; nothing else needed for the checks. Fresh engine output: yes, congregational songs and their editions. K about 5.

### Bundle C: closure, phrase ends and rests

Purpose: learn how real phrases and sections close and breathe, and check the engine's endings against it.

- Closure ladder, validated on labelled cadences first (PAC > IAC > HC > deceptive > evaded) (RV7.1)
- Closing and open ends: internal half-closes; off-tonic bars in a verse's second half (RV7.2, RV2.7)
- Rare surprise endings, under about 10% (RV7.3)
- Plagal closes allowed, with major IV (RV7.4, RV8.5)
- Phrase-final degrees against the key profile (RV7.5)
- Phrase-final lengthening and fall: longest note last, larger fall in the final phrase, line ends on a rest or long note (RV7.6, RV10.3, RV14.9, RV16.2)
- Endings by section: prechorus most off tonic, chorus least (RV7.7)
- Boundary strength and rest size by boundary level, short and long rests as two groups (RV7.8, RV16.1, RV16.4)
- Long rests after full cadences, not before resolution (RV16.6)
- Dominant holds longer where arrivals are due (RV16.8)
- Share of notes after a rest (RV16.3) *count only*; congregational line holds (RV16.5) *count only*; arrival cues before chorus downbeats (RV16.9) *count only*

Data: Hooktheory clips (section-final chords; research only); RS200; Open Hymnal and Bach chorales in music21; Essen and Nottingham for folk closure; McGill Billboard. RV7.1's labelled cadences: the reports cite Mozart and Haydn cadence studies; ChoCo's licence names a Mozart Piano Sonata set (CC BY-NC-SA); whether a held set carries cadence labels is to check. Fresh engine output: yes. K about 10; split into closure and rests files if the level is too strict.

### Bundle D: section contrast and arc

Purpose: test how real songs build across sections, and whether rule 950 fits them.

- Spread of surprise across sections (RV2.2)
- **FLAG** Where the ceiling falls: top note of last chorus against first, and bridge against chorus, against surrogates (RV2.3; bears on rule 950)
- Something new at the last chorus: new high, unused chord, key shift, part entry (RV2.4)
- Late build, not chorus lift (RV2.5)
- The chorus's own marks (RV2.6): take the register step from the judging research's count on the Hooktheory raw clips (749.284), not a recount on the same clips; count only repetitiveness and contour commonness here
- Chill and tear devices in context, after a quieter run-up; appoggiaturas and sequences at stanza ends of slow songs (RV2.8)
- Silent downbeats clustered at pre-choruses and re-entries (RV16.7)
- A withheld arrival before the last chorus (RV2.10) *count only*

Data: whole songs with sections and melody, since Hooktheory clips are excerpts: POP909 (MIT; A and B unverified), RS200 (CC BY 4.0), the whole-song sets the project holds, the 341 songs if they are whole songs. Fresh engine output: yes, whole songs. K about 7.

### Bundle E: rhythm and stress in 3/4 and 6/8

Purpose: replace duple-time guesses with triple-metre counts, above all for stress on strong beats.

- Syncopation scored on the metre's own grid, ranges per metre (RV4.1)
- Note count kept apart from syncopation (RV4.2)
- 3/4-or-6/8 ambiguity flag (RV4.3)
- **FLAG** Stress on strong beats, by metre (RV4.4). The mouth tests read words only, so what this can move is the engine's setting: the 6/8 stressed-on-beat floor of 0.40 (item 731) and its 3/4 counterpart. Loosen or tighten only to the real figure
- The boundary ladder: line and phrase ends stricter than line interiors (RV4.5)
- Stresses per bar, one in 3/4 against two in 6/8 (RV4.6)
- Pickups follow the first foot (RV4.7)
- Hemiola placed before phrase-final cadences, with the bass (RV4.8)

Data: Open Hymnal (public domain; lyrics with melody) for RV4.4 to RV4.7; Hooktheory 3/4 and 6/8 clips (research only) and Nottingham for RV4.1 to RV4.3 and RV4.8. Power warning for the file: lyric-aligned 6/8 is 6 Open Hymnal settings, and verses of one hymn are not independent (group by tune, M1), so the 6/8 half will probably read "inconclusive" under M2. Fresh engine output: yes, 3/4 and 6/8 songs with marked stresses. K about 8.

### Bundle F: melody against chord

Purpose: set chord-fit as a human band, not a maximum, and place ordinary dissonance.

- Chord-tone share in the human band, sevenths counted when present (RV3.1)
- Strong against weak beats in 3/4 and 6/8 (RV3.2)
- How non-chord tones leave, half and whole steps apart (RV3.3)
- Accented dissonance, placed near phrase peaks (RV3.4; count only, the feeling claim is deferred)
- Guide-tone landing on thirds and sevenths (RV3.5)
- Leap recovery toward the middle (RV3.6)
- Arpeggio runs, cap from the data (RV3.9)

Data: Hooktheory 3/4 clips and the 341 songs (research only); RS200 and POP909 to confirm; Open Hymnal with chords read from the four parts; MPB Corpus published counts only. Fresh engine output: yes. K about 7.

### Bundle G: repetition and self-teaching

Purpose: check that the engine repeats the way real tunes do: rhythm held, pitch varied, a few cells reused.

- Rhythm holds, pitch varies: repeated fraction on each string, and rhythm kept on returning phrases (RV4.9, RV5.1)
- Exact-repeat cap on two-bar cells (RV5.3)
- Bar-similarity profile at distances 1 to 16 (RV5.4)
- New-material band (RV5.5)
- Few cells, reused (RV5.7)
- Hook returns per song (RV5.9)
- The self-teaching curve: surprise on first statement against returns (RV5.10; needs Bundle N's within-song model)
- Same tune across strophic verses (RV10.9) *check*

Data: Hooktheory clips for within-section items; whole songs (POP909, Open Hymnal, Nottingham) for RV5.5, RV5.9 and RV5.10. McBride figures are not baselines. Fresh engine output: yes. K about 7.

### Bundle H: texture, bass and accompaniment

Purpose: set bass and part-writing norms, and test "layers peaking together" before it becomes a rule.

- Root at the chord change, band per style (RV6.3)
- Inversions that buy a stepwise bass (RV6.4)
- Active-part curve by section (RV6.5)
- Rhythm density and voice number per section (RV6.6)
- A rebuild, counted (RV6.7)
- Layer convergence against shuffled section orders (RV6.8)
- Four-part norms and outer-voice parallels (RV6.9, RV3.8)

Data: Hooktheory inversions (research only); Open Hymnal and Bach chorales in music21 for RV6.9 and RV3.8; POP909 (MIT) for piano texture. RV6.5 to RV6.8 need multi-part pop arrangements; the Segmented Lakh subset's licence is unchecked, so those four wait (section 5). Fresh engine output: yes, full scores. K about 3 now, 7 later.

### Bundle I: mode, colour and key changes

Purpose: take mode, chord colour and lift habits from each style, not from one rule.

- Mode mix by style (RV8.1)
- Flat-side chords by style (RV8.2)
- No minor-verse rule (RV8.3)
- Minor dominants by style (RV8.4)
- Colour-chord budget by style (RV8.7)
- Mode and tempo, no fixed link (RV8.9)
- Familiarity scored beside consonance (RV8.8) *count only*; lament and mixed-feeling descriptions (RV8.10) *count only*
- Lift habits in real songs: rate by style, size, placement and no return, entry, the old key's window (RV13.1, RV13.4, RV13.5, RV13.6, RV13.8) *count only*; same tune raised (RV13.7) *check*; join tension (RV13.9, after Bundle N's RV2.9)

Data: Hooktheory user-labelled keys and key-change tag (research only); RS200; McGill Billboard; Open Hymnal (the only route to a hymn lift rate); Nottingham and Essen. Fresh engine output: yes for mode and colour; the engine has no key lift, so the lift items are real-song norms for hand edits and voice editions. K about 6.

### Bundle J: congregational survival

Purpose: the notes-only test closest to the project's meaning of greatness: which hymn tunes last.

- Repetition and balanced motion predict survival outside the Genevan Psalter (RV11.6, with RV9.10's survival point)
- Short tunes carry more texts (RV11.7)
- Starting pitch near the B3 to E4 band (RV11.9)
- Beat clarity and syncopation load, ceiling from lasting tunes (RV4.10, RV11.5)
- Note and syllable rate at the sung tempo (RV10.8, RV11.8)
- Unison sufficiency: the closure ladder on the bare melody (RV11.10; needs RV7.1)

Data: Crawford's open edition (survivors against non-survivors; ready to start); Genevan and Sacred Harp tunes, though no notes source is named yet; fasola.org leading counts (licence unchecked); HTI and Hymnary only with permission. The Open Hymnal is a survivor-only sample, so it serves the rate and beat items, never as its own control (M6). Fresh engine output: not for the survival tests; yes when the results become gates. K about 6.

### Bundle K: originality and copying

Purpose: a copying screen on every output before anything is published or sold.

- **FLAG** Originality score at four-bar and phrase windows against the engine's own training corpora, banded from held-out real songs; report each song's worst window (RV12.8)
- **FLAG** Melodic screen: commonness-weighted interval n-grams, percent melodic identity, riff and chord-with-rhythm screens, calibrated on planted copies and unrelated same-style pairs; no court cut-offs, no note-count rule (RV12.9)
- Every flag, and every song for sale or publication, goes to a person, and to a lawyer where needed (RV12.10) *check*

Data: whatever the engine trained on (the highest-risk reference set, whatever its licence); held-out real songs; POP909 (MIT) for planted-copy calibration. Tools: the MIT `ppm` package or the project's own code; GPL tools only as separate programs. Fresh engine output: yes, every output. These add a gate that can stop a song. K about 2.

### Bundle L: form planning

Purpose: give the planner real form, length and phrase-timing profiles by era and style.

- Form mix by era and style (RV14.1)
- Chorus count and first-chorus arrival (RV14.2)
- Bridge rate by style (RV14.3)
- Length by era (RV14.4)
- Phrases and breaths in seconds, about 5 to 10 s (RV14.5, RV15.7)
- Odd bars at seams, not inside phrases (RV14.7)
- Notes per phrase for folk and congregational forms (RV14.8)
- Congregational stanzas, counted from the Open Hymnal first (RV14.10)
- The opening window: beats to the first sung note (RV7.10) *count only*, never scored as a hit predictor

Data: McGill Billboard, Harmonix (MIT) and SALAMI (CC0) section labels, which are the commercial-safe sets; Hooktheory clips (research only); iReal 3/4 charts in ChoCo (counts only); Essen, Nottingham and Open Hymnal. Fresh engine output: yes, plans and whole songs. K about 8.

### Bundle M: words on notes

Purpose: the fit of words and notes beyond stress, which the mouth tests (words only) cannot see.

- Contrary contour for English, with a within-word flag (RV10.1, RV10.2)
- The key word on the local peak, and the text's climax at the melody's peak (RV10.4)
- Word-intelligibility risk score per line: melisma, off-beat stress, archaic words, rhyming key words, key words above about C♯5 (RV10.5). Could touch the engine's `LUTHIER_MELISMA_RATE` and `LUTHIER_MELISMA_3_4`
- Vowels on peak notes, by voice part (RV10.6)
- Lyric against music feeling (RV10.10) *count only*, a note to the writer

Data: Open Hymnal (public domain; strophic, so each verse puts new words on the same notes, a built-in control); Hooktheory lyrics only if a lyric field exists (none is listed). RV10.1 and RV10.2 need a spoken-pitch reading tool, not yet chosen. Fresh engine output: yes, songs with their lyrics. K about 4.

### Bundle N: the style model and surprise

Purpose: build and check the small-data model that RV1.7, RV2.9, RV5.10 and RV13.9 depend on.

- Pearce's small-data settings against simpler ones (RV12.2)
- Long-term, short-term and combined reported apart (RV12.3)
- Pool pitch across metres, split rhythm by metre (RV12.4)
- Back off to the all-metre rhythm model where thin (RV12.5)
- Metre encoded with pulses; no 3/4 made by stretching 4/4 (RV12.6) *check*
- Two predictability streams for chords, repeats merged and kept (RV1.7)
- Surprise by position: section starts, phrase starts, mid-phrase, and at boundaries (RV1.8, RV5.6)
- Two kinds of melodic expectation scored apart (RV3.7) *count only*
- A tension curve, checked first against a rebuilt published stimulus set (the 50 sequences of Bigand et al. 1996) (RV2.9)

Data: all the project's songs for pitch; the 341 songs and Hooktheory 3/4 and 6/8 clips (research only) for rhythm; Bach chorales in music21, Essen, Nottingham and Open Hymnal. The vector 12 pretraining caution applies. Fresh engine output: yes, scored once the model passes. K about 7. Needs M9 first.

## 4. Order of work

| Step | Work | Why here |
|---|---|---|
| 1 | M1 to M4 | Cheapest, no data, and they change how every later result is read |
| 2 | Bundle A | The known fault; data in hand (275 verse clips); a count only, no engine change |
| 3 | Bundle B | Mostly arithmetic on engine output plus the Open Hymnal; includes the RV13.2 headroom check |
| 4 | Bundle E | RV4.4 is the item most likely to move an existing setting; cheap, though 6/8 will be underpowered |
| 5 | Bundle D | RV2.3 decides rule 950; needs whole songs (POP909, RS200) |
| 6 | Bundle K | Must be in place before any song is published or sold |
| 7 | M5 to M9, then Bundle N | The model unlocks RV1.7, RV2.9, RV5.10 and RV13.9 |
| 8 | Bundles C, F, G | Plenty of data in hand; likely to set bands rather than change rules |
| 9 | Bundles L, M, H, I | Useful norms; H and I wait partly on data or on an engine lift |
| 10 | Bundle J | Closest to greatness, but the outcome data is not yet held; start the Crawford count, and ask now about the fasola.org licence and the HTI and Hymnary permissions so the rest can follow |

## 5. Dropped or deferred

- RV3.4, feeling claim: needs a listener study that adds or removes only those notes in real performances; the count stays in F.
- RV2.10 and RV16.10, reward for delay: needs a study that varies delay length; counted only, earns no credit.
- RV6.8 as a rule: "layers peaking together" waits for its count, and tension cues interact.
- RV6.5 to RV6.8 on pop: need multi-part arrangements; the Segmented Lakh licence is unchecked and POP909 is piano only.
- RV13.10: a lift's credit beyond pitch waits for a study that separates the two.
- RV8.10 and RV10.10 as targets: no notes-level listener test exists; descriptions and writer notes only.
- RV9.10, panel part: no large panel has rated the engine's songs, and renderings are not fit for one.
- RV11.6, RV11.7, RV11.9 at full strength: need a notes source for Genevan and Sacred Harp tunes, the fasola.org licence, and HTI and Hymnary permission.
- RV13.1 and RV13.4 to RV13.9, engine side: the engine has no key lift, so there is nothing to compare yet.
- RV15.3, choosing 7 or 8 semitones: needs published multi-key charts, which no report names as data.
- RV7.10, title-syllable timing: needs dated songs with timed lyrics; none named.
- RV14.3, worship bridge rate: the one worship set has no licence, metre or bars.
- RV4.4 for 6/8: probably inconclusive on 6 lyric settings; the 0.40 floor stays until more lyric-aligned 6/8 is found.
- RV9.3 and RV9.7 where metadata is missing: the Hooktheory clips carry no reliable release year or fame field.
- RV10.1 and RV10.2: wait for a spoken-pitch reading tool.
- Who sings in the pews (vector 11): no measure is proposed, so there is nothing to test.

## Index: where each measure went

RV1: A, except RV1.7 and RV1.8 (N). RV2: RV2.1 A; RV2.7 C; RV2.9 N; the rest D. RV3: F, except RV3.7 (N), RV3.8 (H), RV3.10 (B). RV4: E, except RV4.9 (G) and RV4.10 (J). RV5: G, except RV5.2 (A), RV5.6 (N), RV5.8 (B). RV6: RV6.1 and RV6.2 A; RV6.10 B; the rest H. RV7: C, except RV7.9 (standing caution) and RV7.10 (L). RV8: I, except RV8.5 (C) and RV8.6 (M3). RV9: method. RV10: M, except RV10.3 (C), RV10.7 (B), RV10.8 (J), RV10.9 (G). RV11: RV11.1 to RV11.4 B; the rest J. RV12: RV12.1 and RV12.7 method; RV12.2 to RV12.6 N; RV12.8 to RV12.10 K. RV13: I, except RV13.2 and RV13.3 (B) and RV13.10 (standing caution). RV14: L, except RV14.6 (A) and RV14.9 (C). RV15: B, except RV15.7 (L). RV16: C, except RV16.7 (D) and RV16.10 (standing caution).
