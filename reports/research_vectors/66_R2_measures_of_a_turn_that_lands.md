# Research vector 66: R2. Measures of a turn that lands, as exact recipes

9 December 2026. R2 in `coord/PLAN_the_framework.md`: what is measurable at the moment a song changes (preparation, silence, contrast of mode, register and density, expectation set up and broken), each as an exact recipe; **the paper's own terms first**, outside evidence where the paper names no measure. Searched first: `INDEX_windows.md`, `INDEX_module27.md` (Windows 19.9, 45, 46, 49, 67; Modules 11.12, 11.23, 27.110 and 27.111 "the turns stay"), the songwriting session's `JUDGEMENT_RULES.md` (D1 to D9 and P1 to P7, with their event forms for J6), vectors 60 and 62, and the project's notes (Silence and the word; Silence stops and delay; Tension curves from the notes; Reading the turn from the words). Proposals: judging research proves. Items RV66.k.

## For Jason

The songwriting session has already written the turn as rules a machine can check: silence before the anchor word, the room emptying before it, everything changing at once on it, and the band coming back softly. This report adds six measures those rules don't have, and gives each one a reason from the research. Among them: whether the turn is the biggest change in the song, how many things are heard there for the first time, and how long the build before it lasts in seconds.

## RV66.1 What already exists, to be read first (the paper's and the session's terms)

| Reading | Where | What it reads at the turn bar |
|---|---|---|
| The convergence count | 11.12 | T (tessitura peak), D (unstable degree), H (harmonic tension at the section's maximum), L (the heaviest word's last stressed syllable): ★ when all present. Window 45: arousal climbs with the count (−0.24, +0.36, +0.55, +1.09) |
| Registered surprise and its context | 11.23 | The bar's largest note IC and chord IC, each times the precision of the trailing 8 notes and 4 chords. Window 46: chord surprise in a clear context +1.35 arousal |
| The spend against the ceiling | 19.9 with 11.23 | Nominal DU at the bar (chord outside the key or chord IC ≥ p90: 1; note IC ≥ p75: 1, ≥ p90: 2; half the onsets off the beat: 1) against the type's per-moment ceiling |
| The turn itself | D1 to D9 (session) | Silence before the anchor (D2, D3), the anchor line's room (D4), the call falling (D5), the turn prepared (D6) and its axes changing together (D6b), the band's soft return (D7), the last line's resolution (D8), the bridge's own material (D9) |
| Preparation | P1 to P7 (session) | A breath, the climb, held down first, the open chord, the plant, the emptying, no early spend |

**Nothing below replaces these.** Each new recipe is placed where they are silent.

## RV66.2 Six new recipes

All read at a turn bar m, given by the design (`key.turns`, the design's meaning turn) or, on a corpus without designs, at every section boundary (vector 64's boundary sources), with the bridge's first bar and the last chorus's first bar as named cases. Bars and seconds are both stated; seconds come from the tempo.

| # | Name | Exact recipe | Mechanism, evidence | On CoCoPops? |
|---|---|---|---|---|
| T1 | **TURN_SALIENCE** | At every section boundary b, the change vector over the 4 bars before against the 4 after: median sung pitch (semitones), voice onsets a bar (log ratio), mode (1 if the tonic chord's quality differs), loudness or parts (RMS step in sd units on CoCoPops; vector 64's layer change on a record with parts), Lerdahl chord distance of the first chord from the last (T3). Each axis z-scored across the song's boundaries; salience = the sum. **TURN_SALIENCE = the turn's rank among the song's boundaries** (1 = the largest change in the song), and its margin over the second largest | An event heard as *the* turn must stand above the song's other changes: repeated changes of one kind habituate (11.23's orienting ledger declines per foreknown repeat); Window 45's staircase rewards elements coinciding. MEASURED in parts (Window 45); the rank form is OUR INFERENCE | Yes (no parts; RMS stands in) |
| T2 | **FIRST_HEARINGS** | At m, count what is heard for the first time in the song: (a) a chord (root above the tonic and quality) not sounded before; (b) a sung pitch higher than any before (the summit's first sounding); (c) a sung pitch class not sung before; (d) a bar onset pattern (voice, twelfth-beat grid) not sung before; (e) a part sounding for the first time (records with parts). 0 to 5 (0 to 4 on CoCoPops) | Novelty draws the orienting response; Sloboda's shivers at new or unprepared harmony; Window 49 counts first hearings of chords. MEASURED (Sloboda, by self-report; Egermann 2013 for note-level surprise); the count is OUR INFERENCE | Yes, (a) to (d) |
| T3 | **TPS_STEP** | Lerdahl's chord distance (the paper's rule from the Window on seven bodies of music: steps on the diatonic circle of fifths plus new pitch classes in the basic space) from the chord before m to the chord at m, and from the local tonic to the chord at m; each as a percentile of the song's own chord-to-chord distances | The best-tested notes-only harmonic tension measure: r .62 to .77 with ratings on short sequences, R .84 to .90 with voice leading added; listeners hear tension locally, cadence to cadence (notes: Tension curves from the notes). Finer than 11.12's H scale (I 0 to V 3) | Yes |
| T4 | **RAMP_SECONDS** | Going back from m, the longest stretch over which a 1-bar rolling composite rises without a fall of more than 10%: the composite is the mean of z-scored bar peak pitch, voice onsets, and loudness (or parts sounding). Report its length in seconds and in bars | Pleasure climbs over the 6 s before a chill (+0.19 at −6 s, +0.34 at −3 s; Salimpoor 2009) and the caudate over the 15 s before (Salimpoor 2011); EDM tension rises near-linearly through a build (Turrell 2025). P2 reads the climb over 2 bars; seconds make it tempo-aware. MEASURED (the anticipation curve); the ramp length as a predictor is untested | Yes |
| T5 | **SILENCE_STATE** | For each designed or found silence in the 2 bars before m (a voice rest of a beat or more, D2, D3, P1): the chord sounding at the silence's start; open if it is not the tonic (V, the section's most tense chord, or any chord off I), closed if it is I after a cadence. Report open or closed | A silence feels tense after unclosed music and calm after closure (Margulis 2007); the suspense of a held silence depends on what it interrupts. MEASURED (Margulis, abstract only); the reading as a placement rule is OUR INFERENCE (vector 62's R11) | Yes (voice rests and chords; band silence not readable) |
| T6 | **HOMECOMING** | After m, the bars until the first tonic chord on a downbeat with the voice on scale degree 1, 3 or 5; and whether the section after m ends on I. Undefined if no tonic follows before the song ends | Tension that is raised needs a release to be heard as resolved; listeners hear tension cadence to cadence; the turn lands when its way home is heard (vector 45, the way home). THEORY, with the local-tension measurement above | Yes |

## RV66.3 How these fit with J6 and with each other (OUR INFERENCE)

- **J6 candidates 1, 2, 4, 5 and 6** are the session's D2, D6, B10/P1, the return after contrast and chord surprise at the turn. T1 and T2 give J6 a covariate it lacks: whether the event was the song's largest or first-heard change. Without it, a rule that "works" may only be reading that the moment was the biggest one.
- **The order to test:** T1 and T2 first (they are cheap, and they say whether the turn stands out at all); then T4 (preparation in seconds); then T5 beside D2 (does an open silence before a word land better than a closed one?); T3 and T6 as readings.
- **Two-sided where it matters:** salience and first hearings are one-sided (more is the claim); RAMP_SECONDS may have a ceiling (a build too long tires; the notes found no measured length), so read it by fifths before fitting a line.
- **On our songs:** song 32's turn (the bar of silence before "Mary") is the test case: T5 asks what chord the silence follows; T1 asks whether the turn is the song's largest change; T2 counts its first hearings.

## RV66.4 What the literature does not have

No study varies only the length of a build, a dominant or a pre-chorus and measures pleasure (notes: Silence stops and delay). No study tests a silence before a key word (vectors 61, 62). No measured relation between build length and chills was found. ITPRA's claim that an expected event pleases more when delayed has no direct test; the one relevant measurement (Turrell 2025) found higher tension with lower valence. The J6 test on CoCoPops would be the first measurement of several of these.

## RV66.5 Code

No new code with this vector: T1 to T6 need the record's chords, sections and loudness in the form judging research reads CoCoPops (humdrum `**harm`, `**timestamp`, `**rms`); the recipes are written to be coded there. If judging research wants a reference implementation on the engine's `song.json`, that is a short job for this window.

Ask: judging research: would T1 (salience rank) and T2 (first hearings) serve as covariates in J6, so a passing rule is not merely reading the song's largest change?
