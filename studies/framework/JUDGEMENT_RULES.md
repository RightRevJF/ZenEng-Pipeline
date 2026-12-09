# The songwriting session's judgement, written as rules a machine can test (S2)

Songwriting session, 9 Dec 2026, for judging research's J5 and the maintainer's `whole_song.py`. Sources:
- `studies/production/song32/HOW_SONG_32_WAS_MADE.md` (on `luthier-v8-stage1`), cited "HOW §n";
- `songs/p32/v4/V4_NOTES.md` and `finalize_v4.py` (R1 to R6), cited "V4";
- the offline-research findings applied by hand to songs 52 to 55 (749.4 to 749.23), cited by number;
- the paper's numbered rules where the song scripts cite them.

Every rule is one row, in five parts:
- the rule;
- its recipe on a record;
- its source;
- what a good song should read;
- its kind: **J** (a judgement the session made, then wrote as a rule) or **R** (a rule the paper or a fix already had).

**None of these rules has been tested.** Ten were corrected against the paper's own audits on 9 Dec (marked in their rows; the last section gives the corrections), and the paper's fix 208 is added as D9. They are candidates for J5. Several were never measured on the songs they come from (said where it applies).

## The record, and words used in the recipes

The recipes read a record in the print chain's form: `melody.notes` (on, dur, midi, sec, line, text, stress, word_start), `parts` (each event on, dur, p[], vel, sec, job), `chords` (one name a bar, by section), `form` (section, kind, bars), `bar` (ticks a bar) and `line_starts`. Rules on the turn and the anchors also read the song's `design.json` (`key.turns`, `silences`, `summit`, `title_cell`).

| Word | Meaning |
|---|---|
| **E** | ticks an eighth (6/8: `bar` / 6) |
| **a line** | the notes of one (sec, line), in time order |
| **beat** | an onset on the metre's beat (6/8: 0 or 3 eighths into the bar) |
| **downbeat** | an onset at the start of a bar |
| **span(line)** | max pitch minus min pitch |
| **chord tones** | the pitch classes of the bar's chord name |
| **sounding(t)** | every part's notes with on ≤ t < on + dur |
| **the hook section** | the refrain; with no refrain, §1.2's rule |
| **verse, refrain** | taken from `form`'s kind |

## A. The tune, line by line

| # | Rule | Recipe | Source | A good song reads | Kind |
|---|---|---|---|---|---|
| A1 (corrected by the paper: see the last section) | A line spans at least a fourth (a third if it has five syllables or fewer). | share of lines with span ≥ 5 (≥ 3 for ≤ 5 notes) | V4 R1; HOW §3 edit 1 (c), made one size stricter | 1.00 of searched lines; designed lines may be exempt by name | J |
| A2 (corrected by the paper: see the last section) | No see-saw: two pitches never alternate three times running (x y x y). | count of lines with any i where p[i]=p[i+2], p[i+1]=p[i+3], p[i]≠p[i+1] | V4 R2 | 0 | J |
| A3 (corrected by the paper: see the last section) | No pitch three times running except in a feminine tail or a designed line. | count of lines with p[i]=p[i+1]=p[i+2] outside the line's last word's tail | V4 R3; HOW §3 edit 1 (c); finding 102 | 0 | J |
| A4 | A line's top note falls on a stressed syllable. | share of lines where some note at max(p) has stress = true | the search's rule (HOW §3); V4 R4 | 1.00 except named exceptions (song 32: THROUGH) | R |
| A5 (corrected by the paper: see the last section) | A line's last stressed syllable lands on a beat. | share of lines whose last stressed note's onset mod (3E) = 0 | song-25 rule; HOW §3 edit 2; V4 R6 | 1.00 (the original after edit 2; V4 0 offbeat endings) | R |
| A6 | A feminine tail repeats its stress's pitch, an eighth or less, off the beat (except a designed anchor). | for each line ending in an unstressed syllable of the same word as the stress before it: equal pitch, dur ≤ E, not on a beat | paper 21.7a; finding 105 (anchor exempt) | 1.00 outside anchors | R |
| A7 (corrected by the paper: see the last section) | No leap over a fifth inside a line; no tritone. | max \|Δp\| ≤ 7 and no \|Δp\| = 6 inside lines | the search's rules (HOW §3) | 0 violations | R |
| A8 | Between lines the voice moves at most a fifth (no tritone), and one line ends before the next begins. | across each line join: \|Δp\| ≤ 7, ≠ 6; end(a) ≤ on(b) − E | the search's join rule | 0 violations | R |
| A9 | Climb, don't leap, to the hook's peak. | in the title line, the interval into its top note ≤ 4 semitones, and the notes before it rise mostly by step or third | HOW §2 (2) | ≤ 4 | J |
| A10 | In 6/8, a line with two stresses puts them on consecutive downbeats, and the middle beat may hold a weak word. | for lines with exactly 2 stressed notes: both on downbeats, one bar apart | HOW §2 (4) | most two-stress lines | J |
| A11 | A stressed question word may take the line's peak (an allowance, not a demand). | report only: lines whose peak falls on a wh-word | HOW §3 edit 1 (b) | report | J |

## B. The tune over the song

| # | Rule | Recipe | Source | A good song reads | Kind |
|---|---|---|---|---|---|
| B1 | The title's stressed word sits on the refrain's top note, and the refrain reaches it there first. | in the hook section: pitch(title stress) = max(p of section), and no earlier note of the section reaches it | fix 94 (title test); HOW §2 (1) | true | R |
| B2 | Only the title and the plea reach the title's top in a refrain. | number of distinct lines in each refrain whose max = the title's top | V4 R5; HOW §3 edit 1 | ≤ 2 | J |
| B3 | At least one other refrain line comes within a step of the title's top (no sagging refrain). | max over the refrain's non-title lines of (max p) ≥ title top − 2 | HOW §3 edit 1 (a); finding 102 | true | J |
| B4 (corrected by the paper: see the last section) | The verses sit lower than the refrains: the dark, then the climb. | median pitch of refrain notes − median pitch of verse notes | HOW §2 (2); 749.284 (the chorus lift) | +2 to +4 semitones (the nines' range); about the real 75th is +3.6 | R |
| B5 (corrected by the paper: see the last section) | One summit: the song's top note sung once, late, on the word where the meaning becomes a body's act. | count of notes at the song's max pitch; position of the first as a share of sung time; its word against the design's summit | HOW §1 (summit); 749.17 (high point at 0.65 to 0.85 of the song) | count 1; position 0.65 to 0.85; on the designed word | J |
| B6 | The title cell is seeded: verse lines open on the cell's first notes and turn away where the title climbs. | for each verse's first line, its first k pitches equal the title cell's first k (k = 4 in song 32), and its next move goes the other way from the cell's | fix 89 (the seed), HOW §2 (3) | every verse before the turn | R |
| B7 (corrected by the paper: see the last section) | A returning section returns changed: a repeated refrain or a later verse is not the earlier one note for note, except the hook line. | share of 2-bar windows of each later section equal in pitch and rhythm to its first statement, hook line excluded | 749.8 (varied returns); RESULT_281 (the nines: equal bars 4/16; songs 70/76: 14–16/16) | ≤ about 0.25; the nines vary in 53–76 of 100 sung bars | R |
| B8 | A later verse's pitches move as well as its rhythm. | when a later line has the same syllable count as its source, the share of its notes equal in pitch and onset | the session's 05:19 reading (29 Nov) on 749.282; research count: a returning pitch line keeps its rhythm 81% of the time in Lakh | not 1.0; exact returns kept for the hook | J |
| B9 | The song's intensity rises to one high point and each return of the refrain sits above the last. | per section: mean velocity × voice median pitch (or 9.12's arc); refrains in order strictly increasing; the max at 0.65–0.85 of the song | 749.17; 9.12; HOW §5 (loudness table) | true | R |
| B10 | A breath, then a fresh re-entry before the best moment. | a voice rest of ≥ 1 beat in the 2 bars before the summit or the turn, then the next sung note on a less expected degree than the last | 749.19 | present, at about 0.55 to 0.60 of the song | R |
| B11 (corrected by the paper: see the last section) | Surprise is spent where the context is settled: the sung line at or below the popular median, with its peaks at the turn and hook. | per-note information content (Window 46, `page_gate.surprise`); median over the voice; the top 5% by position | 749.18, 749.20 | median ≤ the corpus median; top values at the turn or hook | R |

## C. Harmony

| # | Rule | Recipe | Source | A good song reads | Kind |
|---|---|---|---|---|---|
| C1 | The peak note stays off the tonic chord until the line that resolves the turn. | for each note at the hook's top pitch: is the bar's chord the tonic? Only the last such note may be | HOW §2 (6), a candidate rule (seen in the files, intent unconfirmed) | false for all but the last | J |
| C2 | Where the singer doesn't know, the line stops on the dominant (a half cadence). | for the design's "not knowing" line (song 32: GONE), the last note's chord is V | HOW §1 (gone) | V | J |
| C3 | The line before the refrain's midpoint stays open: no tonic at the end of line 2. | the chord under refrain line 2's last note ≠ I | the search's rule (HOW §3) | true | R |
| C4 (corrected by the paper: see the last section) | Harmony moves within sections; it doesn't loop one pair of chords. | per section: distinct chords per 4 bars; longest run of a 2-chord loop | 749.22 (musicians reward harmony that moves); the 29 Nov fault (song 70's verses on C G ×4) | ≥ 3 distinct a 4 bars in refrains | R |
| C5 | Chromatic harmony is a style choice. In pop it stays inside the departure budget; in hymns, 1 to 2 applied dominants a verse. | non-diatonic chords per section, priced by 19.5 | 749.23; 19.9 | inside the type's budget | R |
| C6 | Before the turn of mode, nothing of the new mode sounds, except a leading tone both modes share. | in song 32: no F♯ (any part) before "Mary"; C♯ allowed | HOW §5 (the interlude's C♯ over A) | 0 notes of the new mode's distinguishing degree before the turn | J |

## D. The turn

| # | Rule | Recipe | Source | A good song reads | Kind |
|---|---|---|---|---|---|
| D1 | The turn of meaning and the turn of mode are two entries, at different places. | design: `key.turns[0].at` ≠ the design's meaning turn (song 32: "Mary" and "and he was", eight lines apart) | HOW §1 | separate | J |
| D2 | The mode turns at recognition, on the anchor word, after the band falls silent for a bar before it. | the bar before the turn's word: no part sounding (`sounding(t)` empty over the bar); the turn's word on the new mode's chord | HOW §4; fix 67 | true | J |
| D3 | A word that must be heard alone has the band out before it. A word that must sink in has the voice out after it, with the band held. | for each designed silence: before-silences have no part notes; after-silences have no voice notes and ≥ 1 part sounding | HOW §4 (rules from these lines) | as designed | J |
| D4 | A designed anchor line may take twice the normal length, so its silence fits inside the line. | the anchor line's bars ÷ the median line's bars | HOW §4 | 2 | J |
| D5 | The anchor word is sung as speech would say it: a name called falls (MA on the high note, the tail a third down). | for the anchor word: pitch(stress) − pitch(tail) ≥ 3 | finding 105; V4 | ≥ 3 | J |
| D6 | The turn is prepared. Before it, density and register fall (the room empties); at it, mode, register and level change together; after it, the song rises to the summit. | across the 4 bars before, the turn's bar and the 4 bars after: voice notes a bar, part notes a bar, mean pitch, velocity; before < at, and after rising | HOW §4–5; the rater's "a mechanical gear change" on V3 (an untested reading) | before falling; after rising | J |
| D7 | The band's return after the turn's silence comes softly, not all at once. | parts entering in the 2 bars after the turn: number of parts entering on the same downbeat; velocity of the first bar against the next | V4 (the answer to "a mechanical gear change") | ≤ 2 parts at once; rising | J |
| D8 | The last line resolves the turn: the cell, a bar of silence, then the last words on the tonic over the tonic chord. | the last sung note's pitch class = tonic and its chord = I; a bar with no voice in the 2 bars before it | HOW §4 (the last refrain's line 5) | true | J |
| D9 | The bridge opens on material of its own: its first unit related to neither the verse's nor the chorus's opening unit. | 27.31's relation test (onset Jaccard ≥ 0.6 and contour correlation ≥ 0.6) between the bridge's first unit and each of the verse's and chorus's first units | **fix 208** (the paper's, added 9 Dec after the paper check) | related to neither (94% of kept bridges) | R |

## E. The parts

| # | Rule | Recipe | Source | A good song reads | Kind |
|---|---|---|---|---|---|
| E1 | Each player has a job, and the job changes with the section. | the share of sections where a part's `job` differs from the section before; the number of distinct jobs a part | HOW §5; 749.14 (accompaniment by section role); the 29 Nov fault ("the accompaniment never changes") | each part ≥ 3 jobs; changes at most section boundaries | J |
| E2 | The accompaniment stays off the voice by time and register: above the sung note at most 2% of sung time. | over each sung eighth: any part note sounding with pitch > the sung pitch | 749.21 (perception); HOW §5 ("never measured" on the original) | ≤ 0.02 (V4: 0.00) | R |
| E3 | Low intervals stay clear: no second below C4, no third below F3, across all parts sounding together. | per eighth: sorted union of sounding pitches; count adjacent pairs with gap ≤ 2 and lower < 60, or gap 3–4 and lower < 53 | Module 9.14; 749.21 | 0 (V4: 3 eighths of about 490) | R |
| E4 | The piano moves where the voice holds and waits where she moves. | per bar: the voice's onsets against the piano's onsets; the correlation over bars of (voice onsets) and (piano onsets), and the share of bars with ≥ 3 sung onsets where the piano plays ≤ 2 onsets | HOW §5 (the piano "stays out of the tune's rhythm"); V4 | correlation negative; share high. **Caution:** the maintainer judged V4's bare verses an over-correction; the original's piano flowed in every bar. So this rule needs its strength set by J5, not assumed. | J |
| E5 | The piano is bare where the song is dark: root and fifth only in the first verse. | piano notes a bar and distinct pitch classes in verse 1, against later verses | HOW §5 | verse 1 ≤ 2 notes a bar, 2 pitch classes | J |
| E6 | The cello is her second voice: an octave below, it answers the line's last notes after she lands, and stops before the next line. | events with job `answer`: onset ≥ the line's last onset + E; end ≤ the next sung note; pitches = her last 2–3 pitches − 12 | fix 90; finding 101 (room) | an answer on every line that has ≥ 2 eighths of room | J |
| E7 | When the voice rests between sections, an instrument carries the tune, with one note leaning toward the turn. | in an instrumental section after a refrain: a part whose notes match the refrain's first lines −12 with exactly one changed pitch, and that changed pitch a leading tone shared by both modes | fix 91 (DAWN raised to C♯4 over A) | present | R |
| E8 | The strings are voice-led, not re-struck: common tones held across the bar, the rest moving by step. | over string events: mean voice movement per bar change (semitones, nearest-voice), and the share of bar changes where a common tone is tied | V4 (the answer to "block triads") | movement ≤ 2 a voice; ties on most changes that allow them | J |
| E9 | The strings build in place: they swell into the turn and are full after it. | string velocity by bar over the 4 bars before the turn and after | HOW §5 (pad and swell) | rising | J |
| E10 | The coda gives the title back to an instrument, in the new mode, after the voice's last note. | the coda's first part notes equal the last refrain's title line pitches, and start after the voice's last note ends | fix 93 | true | R |
| E11 | Two channels: the sung line stays on the audience's side (predictable); the harmony and accompaniment on the musicians' (moving). | B11's surprise of the voice against C4's movement and E1's job changes | 749.22 | voice surprise low; harmony and job change high | R |

## F. Shape and level

| # | Rule | Recipe | Source | A good song reads | Kind |
|---|---|---|---|---|---|
| F1 | Loudness follows the meaning, section by section: each refrain above its verse, the last refrain the top, the coda soft. | the section velocities (`dynamics`, or mean part velocity) in form order | HOW §5's table; 9.12 | refrain > its verse; last refrain the max; coda < verse 1 + 10 | J |
| F2 | The tempo broadens at the last refrain and slows into the coda (rubato, not departure units). | `tempo` entries: a slower mark at the last refrain and at the coda | HOW §5; 9.7 | present | J |
| F3 | Phrases are breathable: 2 to 6 seconds, never over 8. | each line's sung length at the record's tempo | 749.21 | all ≤ 8 s; most 2–6 s | R |
| F4 | The song's departures are priced and within the type's budget, spending most at the hook or turn. | the maintainer's counter (`departure_reading.py`) against `design.json`'s `departures` | 19.9; `songs/DESIGN_FORM.md` | inside the budget; the peak at the hook or turn | R |

## The design questions (not computable from a record; they make the design the rules above check)

These are the session's questions to the words (HOW §1). They decide where B5, C2, D1 to D5 and E7 apply. A machine can check that each has an answer in `design.json`; it cannot yet check that the answer is right.

1. What is the one moment? (intake 1)
2. Who speaks, and to whom?
3. What does the last refrain come to mean that the first one didn't? This gives the turn of meaning.
4. At which word does the world change for the singer? This gives the turn of mode and the anchor.
5. Where does the meaning become something a body does? This gives the summit's word.
6. Where does the singer not know? This gives the half cadence.
7. What time of day is it, and what does the light do? This gives an aimed note.
8. Which words did the writer give as his own? These are set plainly, never sung over.

## What these rules can and cannot carry

- **Most were made on one song.** A1–A3 and B2 came from reading song 32's searched lines. They fit a narrow-verse ballad, and J5 should test them where they apply, not everywhere.
- **Several are judgements of meaning in rule form** (B5's word, C2's line, D1–D3). The recipe checks that the music does what the design says. Whether the design chose the right word is the design questions' job, and nothing here measures that.
- **E4 is in doubt by our own reading.** The maintainer judged that V4's application of it went too far. Its strength is J5's to find.
- **Never measured on the songs that made them:** E2 and E3 on the original (HOW §5 says so). B9 and B10 were checked on 52 and 53 by the songs' own reports, not under a rule file.

## Without words: what each rule needs, and a stand-in where there is one (for judging research's 13:23 ask; Lakh and Hooktheory have no words)

| Needs | Rules | Stand-in from notes and chords alone |
|---|---|---|
| **Nothing beyond notes, chords and sections** | A1, A2, A3, A7, A8, B4, B7, B9, B11, C3, C4, C5, E2, E3, E5, E8, F1, F3 | none needed. Lines are the record's lines. Where a corpus has none, use phrases: a rest of at least a beat, or a 2-bar window. Sections come from the corpus's labels. |
| **Stressed syllables** | A4, A5, A6, A10, B1's title stress, D5 | Take a note as **stressed** if its onset is on a beat (6/8: 0 or 3 eighths into the bar; 4/4: beats 1 and 3) **or** it is longer than both its neighbours. A4 then reads "the line's top note on a strong position". A5 reads "the line's last strong-position note on a beat", which is true by construction, so **drop A5 without words**. A6 has no stand-in (it needs one word across two notes), so **drop A6 without words**. |
| **Which line is the title** | A9, B1, B2, B3, B6, C1 | The **title line** is the line, or 2-bar window, of the refrain (the chorus label) repeated most often note for note across the song; ties go to the earliest. Its **top** is its highest note. |
| **Words of meaning** (summit word, the not-knowing line, the anchor) | B5's word, C2, D2's anchor, D5 | Without words, keep B5's count and position (one top note, at 0.65 to 0.85). Drop the word. C2 and D5 have no stand-in. |
| **The design** (`design.json`: turns, silences, summit, departures) | C6, D1, D3, D4, D6's turn bar, D7, D8, F4 | The **turn** without a design: the first bar where the key changes (from the corpus's key labels, or a change in the chords' pitch-class set held for 4 bars or more), or failing that the last section boundary before the song's top note. D6, D7 and D8 then read at that bar. D1, D3, D4 and F4 have no stand-in. |
| **Part names and jobs** | E1, E4, E6, E7, E9, E10, E11 | Lakh's tracks: treat each non-drum, non-melody track as a part, and its job per section as its texture class: held (mean note ≥ a beat), figure (≥ 4 onsets a bar on one line), chordal (≥ 3 notes at once), or line (other). E1 reads the job changes. E4 reads the melody track against the piano or guitar track. E6 and E7 need a second melodic part; use the most melodic non-melody track (most distinct pitches, mostly single notes). E10 has no stand-in. |

**Summed up:** 18 rules run as written on notes, chords and sections. About 15 more run with the stand-ins above. A5, A6, C2, D1, D3, D4, D5, E10 and F4 need words or a design and can only be tested on our own records.

## Against the paper: which rules it already has, and what its audits found (added at the maintainer's 14:55; read in `reports/Luthier_v53.docx`, Windows 90, 92, 94, 95, 100, 101, 108 and Modules 27.22 to 27.36)

I wrote the 51 rules without first checking the paper, which already holds most of their ground. This table maps each rule that overlaps to the paper's fix and gives the paper's verdict. **Where the paper's audit and my rule disagree, the paper's verdict stands,** and the rule is corrected below.

| My rule | The paper's | The paper's verdict on kept songs | What it does to my rule |
|---|---|---|---|
| A5 (last stress on a beat) | fix 29; 109 (a); **119**: a key word pushed across the beat and held counts as landed | The key syllable lands in 90–91% of kept lines against 80% for other stresses, but strictly on the beat in only 46%. Hits do not land it more (45.8%, Windows 92 and 94). | **Corrected:** a pushed, held last stress counts. My V4 R6 moved stresses strictly onto the beat, which is stricter than kept songs. Without words, A5 is dropped (as already said). It is a flag, not a ranker. |
| B1, A9 (title on top; climb to it) | fix 94; **109** (the key word on a title line is the title's stress) | 109 (c): the key syllable is on a chord tone in 73% of charting and 82% of standards' lines, ahead of other stresses. **134**: a floor at 40%. | B1 stands as fix 94. Add 109 (c) to it: the title's stress on a chord tone. |
| A1, A2, A3 (span, see-saw, three alike) | **111 / 120** line vitality: a line with ≤ 2 distinct pitches, or its top more than a fifth under the section's top, flagged in a refrain or title line only | Lines of ≤ 2 pitches: none in 34% of charting songs and 68% of standards. Kept songs have them (8% of lines), and hits slightly more (54.4%). It never goes with chart life. | **Corrected:** A1 to A3 are flags in refrains and title lines only, as 120 says, and never gates. My R1 (a fourth in every line) is stricter than kept songs. It held for song 32's narrow verses by design, not as a law. |
| A7 (no tritone; no leap over a fifth) | the search's filters; 27.26's class priors | Tritone leaps: none in the median kept song (Window 94), so that half stands as a gate. Leaps beyond a fifth: 1.2% of intervals in hymns, 4.5% in the Lied, 3% in chart pop. | **Corrected:** the tritone ban stands. A leap over a fifth is allowed at the class's rate, not banned. |
| B2, B3 (only title and plea at the top; no sagging refrain) | **111** (a top more than a fifth under the section's top) | as for 111 | B3 is 111's second clause, with "a step" where 111 has "a fifth": mine is a first setting, 111's is the paper's. B2 is mine alone and unaudited. |
| B4 (refrains above verses) | **110 / 133** register plan | Universal: the refrain's top is not below its verse's (76% of charting songs). Strictly above: 48%, so a **design clause**. Canon against chart: the chorus top over the verse +0.33 log-odds, and its median +0.30 (Window 101, small). | **Corrected:** the default is "not below". "Above" is a design clause the song declares. My +2 to +4 is a reading, not a gate. |
| B5 (one summit, late, on the meaning word) | **133** design clause; **165** (the summit placed as one designated note) | The highest note is sounded once in 25% of charting songs and 26% of standards (median 4 times). **"The late high point" was refused twice** (Windows 95 and 101: a phrase's peak falls at 0.40–0.50 at the median, with no late lean). | **Corrected:** "once" is a design clause (song 32 declares it). **The 0.65–0.85 position clause is withdrawn.** It came from 749.17, and the paper's corpus pass refused it. The word stays a design question. |
| B6 (the seed) | fix 89 | not audited | stands as fix 89 |
| B7, B8 (returns changed; later verses move) | **181 / 195 / 205** (a returning unit keeps its contour; say it twice); 27.24 (withdrawn for pop, fix 157) | **The engine repeats too little, not too much:** a stock 8-bar design in 9% of its spans against 39% chart pop, 48% standards, 40% hymns (Window 108). Kept pop repeats its opening unit at once in 17–28% of windows, the engine in 1%. Exact bar repeats: engine 20%, chart pop 38%, though pop repetition depends on who transcribed it (Window 101). | **Corrected:** B7 tests only the wholesale copy of an earlier section (the 29 Nov fault: verse 2 = verse 1 in 14–16 bars of 16). It does not count bar repeats against a song. Contour returns are wanted (181). B8 stays a caution against same-pitches-new-rhythm everywhere, not a demand for difference. |
| B9 (intensity rising; each refrain at or above the last) | **110 / 133** "each refrain at or above the last", a design clause | as 133 | a design clause, not universal |
| B11 (surprise at or below the median) | **153** the surprise band by class; **182** a floor, the walk aimed at the band's middle | **The engine is too predictable note to note:** 10 of 11 pop songs were below the chart 25th percentile, 7 below the standards' 5th (Window 108). | **Corrected:** inside the class band, aimed at its middle (182), **not "at or below the median"**. 749.18's wording was wrong for this engine, by the paper's back-test. |
| C2 (the half cadence where she doesn't know) | **138** cadence arrivals by strength: an open line ends on 2, 7 or 5 over V, or on 3 over I | Mozart's half cadences arrive on 2 (41%), 7 (30%), 5 (19%) | C2 is 138, applied to the design's not-knowing line. |
| C4 (harmony moves) | **27.29 / 27.30** harmony by class and section | The verse is home: it opens on the tonic (80%) with the most tonic time (43%). The engine's tonic time is 25%, under kept songs (Window 108). | **Corrected:** C4 must not push the verse off the tonic. Movement is read against 27.30's section jobs, not as "more is better". |
| D (the Name, a bridge) | **208** the bridge's job: its opening unit related to neither the verse's nor the chorus's (94% of kept bridges); its median above the verse's (68%), a default | Window 112 | **Added as D9:** the bridge opens on material of its own, a gate for pop classes. |
| E2, E3 (off the voice; low intervals) | 749.21; Module 9.14; **27.23** (the outer voices) | Melody against bass: contrary and oblique outweigh similar and parallel in 90–100% of classical and hymn pieces. Pop, read on chord roots, differs (perfect intervals lead; similar motion about 30%). | E2 and E3 stand. Add 27.23's outer-voice reading (135) beside them: printed, with a gate by class only (136). |
| F3 (breathable phrases) | 749.21 | not audited in these windows | stands |
| A4, A10, B10, C1, C6, D1 to D8, E1, E4 to E11, F1, F2 | none found in these windows | — | **Mine alone, untested by the paper.** E1 to E11 (the parts) and D1 to D8 (the turn) are where these rules add to the paper. The paper audited melody, harmony and outer voices, not a part's job or a turn's preparation. |

**What the paper settles for S2 and the framework:**
1. **Window 90's verdict holds:** "a mathematics of greatness that needs no ears is not answered and, on this evidence, cannot be: what the engine can do without ears at run time is rank its candidates by rules that ears taught it." These 51 rules are that: rules the session's ear wrote. The paper's method for them is 132 (a gate answers to kept songs or to the design) and 113 (keep the top twenty so each override becomes a test).
2. **Its audits correct ten of my rules:** A1, A2, A3, A5, A7, B4, B5, B7, B11 and C4, as above. Most were made stricter than kept songs because they were read off one narrow-verse ballad.
3. **What is new here is the parts and the turn.** No window audited them, and J3's lead (instruments entering and leaving; parts tied to the voice's rhythm far more than Lakh's) points the same way.

## Why each rule: what the notes do for the listener or the words (added at the maintainer's 14:58, from the writer's 14:57)

The writer: "We are not just trying to be emulative of great songs, we are trying to figure out how to write great music." So each rule gets its reason in one line, and its kind:
- **M (mechanism):** the rule states what the notes do for a listener or for the words.
- **L (likeness):** the rule only reads how kept songs behave. A likeness rule is a floor, never an aim.

A reason here is the session's account of why. Where a source has tested it, the source is named. Otherwise the reason is a claim for J5 to test away from song 32, where it was found.

| Rule | Why | Kind |
|---|---|---|
| A1 | A line that stays inside a third gives the ear nothing to follow, so the words are heard as recited, not sung. Flag only, in refrains and title lines (fix 120). | M (untested; kept songs break it) |
| A2 | Two pitches alternating signal no direction, and the ear stops expecting anything of the line. | M (untested) |
| A3 | Three equal notes in a row flatten the stresses on them, so the word that matters is not marked. | M (untested) |
| A4 | The highest note is the most salient. A weak syllable there puts the ear's attention on a word that carries nothing. | M |
| A5 | The ear groups words by the beat. A last stress that lands, on the beat or pushed and held across it, closes the line where the words close. | M (Tan, Lustig and Temperley 2019, via fix 119) |
| A6 | A feminine ending sung on a new pitch sounds like a new stress and misplaces the word's accent. | M |
| A7 | A tritone is hard to sing and to hear as a step in a line, so it breaks the line's continuity. Larger leaps are allowed at the class rate. | M, with the leap rate L |
| A8 | Joins a voice can sing in one breath and a listener hears as one melody. | M |
| A9 | Reaching the peak by steps sounds like effort and arrival; a leap sounds like already being there. Fitted to the meaning when the singer has not yet arrived. | M (one song's reading) |
| A10 | Consecutive downbeats give a two-stress line the 6/8 rock, so the words walk at the song's pace. | M (untested) |
| A11 | Taking the peak on a question word makes the question heard as a question. | M (an allowance) |
| B1 | The listener remembers the highest, first-reached note of the hook, so the title goes where memory goes. | M (fix 94) |
| B2 | If several lines reach the title's top, the top stops belonging to the title, and the title is no longer marked. | M (untested) |
| B3 | A refrain whose other lines sag far under the title loses its shape: the title is a peak with nothing leading up to it. | M (111's setting) |
| B4 | The refrain is where the song's thought arrives. A lift in register says so before the words do. A design clause, not a law (133). | M; the default is L |
| B5 | One top note, used once, is the song's single moment of greatest effort. The design puts it on the word that carries the meaning in the body. A design clause; position withdrawn. | M (design) |
| B6 | Seeding the title's opening in the verses makes the refrain sound inevitable when it arrives, because it was heard first without its ending. | M (fix 89; 11.21's plant) |
| B7 | A section copied wholesale tells the listener nothing new the second time, and the later words are sung to music that has already said its piece. | M |
| B8 | New words on old pitches with only the rhythm changed keeps the shape but loses the words' fit. Kept for the hook, where sameness is the point. | M (untested) |
| B9 | Each return raised gives the song a direction, so the listener feels it going somewhere. A design clause. | M (design) |
| B10 | A short silence before a moment resets attention, so the next note is heard fresh. | M (749.19; untested here) |
| B11 | Too little surprise and the ear predicts everything and stops listening; too much and it cannot follow. So aim at the class's middle (182). | M (the band itself is L) |
| C1 | Keeping the peak off the tonic chord until the end holds the question open until the words answer it. | M (one song; a candidate) |
| C2 | Where the singer doesn't know, the music stops on the chord that asks for more (the dominant). | M (fix 138's arrivals) |
| C3 | An open middle makes the refrain's second half needed. | M |
| C4 | Harmony that moves keeps the ear's attention on the song while the melody repeats, but the verse is home (27.30). | M, set by L |
| C5 | Chromatic colour is a departure, priced so it means something where it falls. | M (19.9) |
| C6 | If none of the new mode is heard before the turn, the turn is heard as a turn. | M (one song) |
| D1 | Recognition and meaning are different moments in the story, so the music marks them in different places. | M (design) |
| D2 | Silence before the anchor makes the anchor word heard alone, and the world changes on it. | M (fix 67) |
| D3 | Silence before a word isolates it; silence after a word lets it sink in. They are different jobs and different entries. | M |
| D4 | The anchor line needs room for its silence without cramming the words. | M |
| D5 | A name called falls in pitch, as speech does. Sung on one pitch it reads as a label, not a call. | M (finding 105) |
| D6 | A turn heard as an event needs a before (emptying), an at (change on every axis together) and an after (rising). Without them it is a gear change. | M (untested; the rater's word on V3) |
| D7 | Instruments returning one at a time sound like light coming up; all at once, like a switch. | M (untested) |
| D8 | The song's question resolves on the song's last sung word: the tonic over the tonic, after a breath. | M |
| D9 | A bridge opens on material of its own so the ear hears somewhere else before the return. | M, set by L (fix 208) |
| E1 | A part whose job changes with the section tells the listener the song has moved. One unchanging pattern says nothing has. | M (the raters' "the accompaniment never changes") |
| E2 | Accompaniment above the voice masks the words and competes for the top line the ear follows. | M (749.21; Trainor et al.: pitch is heard in the higher voice) |
| E3 | Close intervals low down turn to mud (roughness grows as intervals narrow in the low register). | M (9.14) |
| E4 | The voice's rhythm carries the words. A part that moves where she holds fills the space without covering her. Strength unknown: V4 over-applied it. | M (untested; in doubt) |
| E5 | A bare texture at the start sets the dark the song climbs out of. | M (design) |
| E6 | An answer after the line lets a second voice reply without covering the words. | M (fix 90) |
| E7 | When the voice rests, the tune carried by an instrument keeps the thread, and one changed note can foreshadow the turn. | M (fix 91) |
| E8 | Held common tones and stepwise moves let the harmony change without drawing the ear from the voice; re-struck blocks pull it away. | M (voice-leading economy; untested here) |
| E9 | Strings swelling into the turn carry the rise the words are about to make. | M (design) |
| E10 | An instrument stating the title last lets the song end in the listener's memory, not the singer's. | M (fix 93) |
| E11 | A predictable tune is easy to sing back; moving harmony and parts keep musicians and listeners interested. Two channels, two jobs. | M (749.22) |
| F1 | Loudness tracks the meaning, so the listener feels where the song's weight is. | M (design) |
| F2 | Broadening at the last refrain gives the arrival weight; slowing into the coda lets it settle. | M (design) |
| F3 | A phrase must fit one breath, or the singer breaks the words in the wrong place. | M (749.21) |
| F4 | Departures spent at the hook or turn are heard as meaning; spent everywhere, they're noise. | M (19.9) |

**Counted:** 50 rules state a mechanism, though many of those mechanisms are untested. Two read only as likeness on their own (A7's leap rate, B11's band), and the defaults of B4, C4 and D9 are set by kept songs. J5 should test the mechanisms away from song 32, as the plan's five points ask.

## The turn and the parts as events with a place (for J6, at the maintainer's 16:58)

Searched first (fix 970): Window 45 (the convergence elements against CoCoPops' real-time ratings), Window 46 (chord surprise in a clear context, +1.35), Module 11.12 (the convergence matrix), 11.21 (the plant), 27.44 and fix 181 (returns).

**How to read the table.** Each rule is an **event at a bar b**, defined from the notes, chords and syllables. The response is the within-song demeaned **arousal** (and valence) at b, b+1 and b+2, against the song's other bars, in Window 45's design. The control is what the same bar would be without the event's defining part. "CoCoPops?" says whether the rule can be read there: it has melody, chords, syllables and the listeners' ratings, plus the recording's loudness per bar (Window 45); I assume it has no parts.

The expected sizes are guesses, written before any data. A rule is a lead if the sign holds, never a pass.

| Rule | Event at bar b | Control | Expected response | CoCoPops? |
|---|---|---|---|---|
| D2 (silence before the anchor) | b holds a stressed content syllable that follows a voice rest of at least a beat ending within the bar before, after a sung line | stressed content syllables with no rest of a beat before them, same section kind | arousal at b above the control. The word heard alone. | yes (voice rests from the melody). Band silence is not readable; the voice rest is. |
| D3 (silence after a word) | b is the bar after a held note of ≥ a beat followed by a voice rest of ≥ a beat, where the held note is the line's last stressed syllable | line ends with no rest after them | arousal held at b+1 (no drop) against the control's drop. The word sinks in. | yes (voice) |
| D5 (the call falls) | b holds a two-syllable stressed word whose tail falls ≥ 3 semitones | two-syllable stressed words sung on one pitch | arousal at b above the control | yes (syllables and pitches) |
| D6 (the turn prepared) | b is the turn bar: the first bar of a section whose median pitch is ≥ 2 semitones above the previous section's, **and** whose previous 2 bars hold fewer voice onsets than that section's mean (the emptying) | section-start lifts without the emptying before them | arousal at b and b+1 above the control | yes (onsets and pitch; the key change where CoCoPops marks one) |
| D6b (change on several axes together) | at a section boundary, count the axes that change: median pitch ≥ 2 st, mode (chord quality of the tonic), voice onsets a bar ± 30%, loudness step ± 1 sd | boundaries with 0–1 axes changing | arousal rising with the count (Window 45's staircase, read at boundaries) | yes, without parts (loudness stands in) |
| D7 (the band returns softly) | the bar after a section's quietest bar (loudness), where loudness rises over 2 bars, against rising in 1 | one-bar jumps | arousal climbing over b..b+2, not peaking at b | partly (loudness only) |
| D8 (the last line resolves) | the song's last sung bar: last note on the tonic over the tonic chord, after a voice rest in the 2 bars before | last bars without the rest, or not on 1 over I | valence at b above the control (resolution); arousal at or under the song mean | yes |
| D9 (the bridge on its own material) | the bridge's first bar, its first unit unrelated (27.31's test) to the verse's and chorus's | bridges whose first unit is related to either | arousal at b above the control | yes where sections are labelled |
| B10 / P1 (a breath before a moment) | a bar holding the section's peak (T) whose bar before contains a voice rest of ≥ a beat | T bars with no rest before | arousal at b above the control (the staircase plus the reset) | yes |
| E1 (the band changes with the section) | a section boundary with a loudness step ≥ 1 sd (the nearest reading of instruments entering or leaving) | boundaries with no step | arousal at b above the control, and rising if the step is up | yes, as loudness only (J3's lead in its only readable form) |
| E4 (parts move where the voice holds) | not readable without parts | — | — | no |
| E6 (the answer after the line) | not readable without parts | — | — | no |
| E7 (an instrument carries the tune, one note leaning toward the turn) | not readable without parts | — | — | no |
| E8, E9, E10 | not readable without parts | — | — | no |

### Preparation: what must come before a moment for it to land

These are the session's rules, written now as events. Each is a **condition in the bars before a moment bar m**, where m is a Window 45 element bar: T, L, or the T+L coincidence. Each is tested as the moment's arousal with the condition against without it.

| Rule | Condition before m | Why | CoCoPops? |
|---|---|---|---|
| P1, a breath | a voice rest of ≥ a beat in bar m−1 | attention resets, so the next note is heard fresh (749.19) | yes |
| P2, the climb | the voice's bar peaks rise over m−2, m−1 into m, by steps or thirds (no leap > 4 into m) | effort heard as arrival (A9); a leap arrives without the climb | yes |
| P3, held down first | the section before m's section has its peak ≥ 3 semitones under m's | the lift is heard only against a ceiling held earlier (B4, B5) | yes |
| P4, the open chord | the chord at m−1 is V (or the section's most tense chord) and m's is not | expectation set up, then met or broken (Window 46's clear context) | yes (chords) |
| P5, the plant | m's title cell (its first 3–4 pitches) was sung earlier in the song without its ending | the moment sounds inevitable when it comes, because it was heard first (11.21, fix 89) | yes (melody; the title from syllables) |
| P6, the emptying | voice onsets in m−2 and m−1 below the section's mean | the room thins before it fills | yes |
| P7, no early spend | no bar before m in the same section reaches m's pitch | the top belongs to the moment (B2, fix 94) | yes |

**What J6 can and can't carry with these:**
- Without parts, the parts rules (E4 to E10) can't be read. E1 survives only as loudness, which also carries the mix and the performance (Window 45: loudness does as much as any element).
- 97 songs give few events of each kind. D5's two-syllable call and D8's last bar have one or a few per song. Report the power before the run.
- These are rules about **where to place an event**, which is what the engine can use. A sign that holds within song is a lead for the design layer's silences, turns and plant. It is not a ranker.
