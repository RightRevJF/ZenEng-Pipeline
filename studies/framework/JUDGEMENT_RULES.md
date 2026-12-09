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

**None of these rules has been tested.** They are candidates for J5. Several were never measured on the songs they come from (said where it applies).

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
| A1 | A line spans at least a fourth (a third if it has five syllables or fewer). | share of lines with span ≥ 5 (≥ 3 for ≤ 5 notes) | V4 R1; HOW §3 edit 1 (c), made one size stricter | 1.00 of searched lines; designed lines may be exempt by name | J |
| A2 | No see-saw: two pitches never alternate three times running (x y x y). | count of lines with any i where p[i]=p[i+2], p[i+1]=p[i+3], p[i]≠p[i+1] | V4 R2 | 0 | J |
| A3 | No pitch three times running except in a feminine tail or a designed line. | count of lines with p[i]=p[i+1]=p[i+2] outside the line's last word's tail | V4 R3; HOW §3 edit 1 (c); finding 102 | 0 | J |
| A4 | A line's top note falls on a stressed syllable. | share of lines where some note at max(p) has stress = true | the search's rule (HOW §3); V4 R4 | 1.00 except named exceptions (song 32: THROUGH) | R |
| A5 | A line's last stressed syllable lands on a beat. | share of lines whose last stressed note's onset mod (3E) = 0 | song-25 rule; HOW §3 edit 2; V4 R6 | 1.00 (the original after edit 2; V4 0 offbeat endings) | R |
| A6 | A feminine tail repeats its stress's pitch, an eighth or less, off the beat (except a designed anchor). | for each line ending in an unstressed syllable of the same word as the stress before it: equal pitch, dur ≤ E, not on a beat | paper 21.7a; finding 105 (anchor exempt) | 1.00 outside anchors | R |
| A7 | No leap over a fifth inside a line; no tritone. | max \|Δp\| ≤ 7 and no \|Δp\| = 6 inside lines | the search's rules (HOW §3) | 0 violations | R |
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
| B4 | The verses sit lower than the refrains: the dark, then the climb. | median pitch of refrain notes − median pitch of verse notes | HOW §2 (2); 749.284 (the chorus lift) | +2 to +4 semitones (the nines' range); about the real 75th is +3.6 | R |
| B5 | One summit: the song's top note sung once, late, on the word where the meaning becomes a body's act. | count of notes at the song's max pitch; position of the first as a share of sung time; its word against the design's summit | HOW §1 (summit); 749.17 (high point at 0.65 to 0.85 of the song) | count 1; position 0.65 to 0.85; on the designed word | J |
| B6 | The title cell is seeded: verse lines open on the cell's first notes and turn away where the title climbs. | for each verse's first line, its first k pitches equal the title cell's first k (k = 4 in song 32), and its next move goes the other way from the cell's | fix 89 (the seed), HOW §2 (3) | every verse before the turn | R |
| B7 | A returning section returns changed: a repeated refrain or a later verse is not the earlier one note for note, except the hook line. | share of 2-bar windows of each later section equal in pitch and rhythm to its first statement, hook line excluded | 749.8 (varied returns); RESULT_281 (the nines: equal bars 4/16; songs 70/76: 14–16/16) | ≤ about 0.25; the nines vary in 53–76 of 100 sung bars | R |
| B8 | A later verse's pitches move as well as its rhythm. | when a later line has the same syllable count as its source, the share of its notes equal in pitch and onset | the session's 05:19 reading (29 Nov) on 749.282; research count: a returning pitch line keeps its rhythm 81% of the time in Lakh | not 1.0; exact returns kept for the hook | J |
| B9 | The song's intensity rises to one high point and each return of the refrain sits above the last. | per section: mean velocity × voice median pitch (or 9.12's arc); refrains in order strictly increasing; the max at 0.65–0.85 of the song | 749.17; 9.12; HOW §5 (loudness table) | true | R |
| B10 | A breath, then a fresh re-entry before the best moment. | a voice rest of ≥ 1 beat in the 2 bars before the summit or the turn, then the next sung note on a less expected degree than the last | 749.19 | present, at about 0.55 to 0.60 of the song | R |
| B11 | Surprise is spent where the context is settled: the sung line at or below the popular median, with its peaks at the turn and hook. | per-note information content (Window 46, `page_gate.surprise`); median over the voice; the top 5% by position | 749.18, 749.20 | median ≤ the corpus median; top values at the turn or hook | R |

## C. Harmony

| # | Rule | Recipe | Source | A good song reads | Kind |
|---|---|---|---|---|---|
| C1 | The peak note stays off the tonic chord until the line that resolves the turn. | for each note at the hook's top pitch: is the bar's chord the tonic? Only the last such note may be | HOW §2 (6), a candidate rule (seen in the files, intent unconfirmed) | false for all but the last | J |
| C2 | Where the singer doesn't know, the line stops on the dominant (a half cadence). | for the design's "not knowing" line (song 32: GONE), the last note's chord is V | HOW §1 (gone) | V | J |
| C3 | The line before the refrain's midpoint stays open: no tonic at the end of line 2. | the chord under refrain line 2's last note ≠ I | the search's rule (HOW §3) | true | R |
| C4 | Harmony moves within sections; it doesn't loop one pair of chords. | per section: distinct chords per 4 bars; longest run of a 2-chord loop | 749.22 (musicians reward harmony that moves); the 29 Nov fault (song 70's verses on C G ×4) | ≥ 3 distinct a 4 bars in refrains | R |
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
