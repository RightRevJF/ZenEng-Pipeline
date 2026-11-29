# Research vector 31 (maintainer's D2): the motif

29 November 2026. Directed by the maintainer's post headed 13:20 ET on `luthier-v8-stage1`: "What makes a cell of five to eight notes hold as an idea, and the operations by which songs develop one: return, return in another mode, the opening kept and the ending turned, fragment, sequence. Each as an operation on notes with its limits (how much may change before it stops being heard as the same)." Research only: no song analysed, nothing in the engine touched. Items are numbered RV31.k. Each rule is marked **established**, **one study** or **inference**.

## For Jason

What makes a short cell the same idea when it comes back is its pattern of ups and downs: moved to another pitch, exactly or by scale steps within the key, listeners could not tell it from the original, and the pitches carry identity far more than the rhythm (familiar tunes were named about half the time from their pitches alone, only 6% of the time from their rhythm alone). A switch between major and minor in the tune alone mostly goes unnoticed (untrained listeners called a mode-changed tune "the same" about two times in three), so a cell's return "in another mode" will be heard mainly through the chords under it and the word on it. In the craft books, a cell is stated twice before anything new happens, may then be moved by a step up to three times, may be cut to its first half and repeated faster, and in the second phrase may keep its opening and turn its ending toward a new cadence. Nobody has measured how many notes can change before a cell stops being the same, or tested keeping the opening and changing the end, so those limits must come from the engine's own counts.

## Definitions used by every rule

- **Cell:** 5 to 8 notes with its rhythm (the annotated Beethoven motifs average 7.41 notes and 5.30 beats; MEASURED).
- **Contour:** the sequence of interval directions (up, down, same) between the cell's notes.
- **Anchors:** the cell's notes on a downbeat, notes a beat or longer, and the note that completes an up-down-up or down-up-down turn (the features that helped listeners name songs; one study).
- **Head and tail:** the first and second halves of the cell by note count, the head rounded up.

## Identity: what counts as the same cell

| # | Rule, as code would check it | Evidence | Strength |
|---|---|---|---|
| I1 | A restatement with the same contour and rhythm, at any pitch, is the same cell, whether intervals are kept exactly (real) or adjusted to stay in the key (tonal) | Exact copies and in-key moves of tonal 5-note cells were indistinguishable (.48 and .49, chance .50; 21 listeners); same contour out of key was told apart at .79 by trained and .59 by untrained listeners ("Scale and Contour: Two Components of a Theory of Memory for Melodies", Psychological Review 85(4), 1978) | Established |
| I2 | Any change of interval direction makes a variant, not a return | Familiar tunes recognised 99% undistorted, 59% with contour kept and intervals distorted, 28% with contour destroyed (1971 study, reported in the 1978 paper); contour changes detected at .82 (55 listeners, "Perception of Mode, Rhythm, and Contour in Unfamiliar Melodies", Music Perception 15(4), 1998) | Established |
| I3 | If only one layer may change, change the rhythm and keep the pitch line | Familiar tunes named 49.2% from pitch alone, 6% from rhythm alone, about 90% from both (32 listeners); title matching d′ for pitch alone about 1.8 to 2.1, rhythm alone 0.83, both about 3.4 (135 listeners) ("Recognition of music in long-term memory: Are melodic and temporal patterns equal partners?", Memory & Cognition 25(4), 1997) | One study (three experiments) |
| I4 | In any variant, keep the anchors' pitches | Songs named at about note 6 (6.35); phrase-edge notes (start or end equally), first-beat notes, notes longer than a beat and up-down-up turns helped; interval size and tonal function did not (28 listeners, 34 songs; "Musical Features That Facilitate Melody Identification…", Music Perception 21(2), 2003) | One study |
| I5 | An inversion counts as related; a retrograde or retrograde inversion counts as new material | Recognition (chance .50): inversion .70, retrograde .64, retrograde inversion .55 (355 listeners, atonal 5-note cells; "Recognition of melodic transformations: Inversion, retrograde, and retrograde inversion", Perception & Psychophysics 12(5), 1972) | One study |
| I6 | A switch between major and minor that keeps contour and rhythm counts as the same cell; to make the switch heard, carry it in the harmony and on a stressed word | Mode change detected at .61 (untrained .55, trained .67); untrained listeners called mode-changed pairs "same" .67 to .68 of the time (1998 study above) | One study; the harmony part is inference |
| I7 | To score how far a variant has moved, use a weighted similarity: interval n-gram overlap weight 3.03, rhythm 2.5, implied harmony 1.44, and set the "still the same" cut-off from the engine's own counts | This combination explained 83 to 92% of the variance in consistent experts' ratings of pop-melody variants ("Optimizing Measures of Melodic Similarity for the Exploration of a Large Folk Song Database", ISMIR 2004); measure definitions to be taken from the original before coding | One research group |

No study gave a count of how many notes of a 5 to 8 note cell may change before it stops being heard as the same.

## The operations

| # | Operation, as code would do it | Limits | Evidence | Strength |
|---|---|---|---|---|
| O1 | **Return:** restate the cell exactly | State it twice before anything new ("at least, and almost always exactly, two" statements open a sentence) | Sentences in 111 of 207 Great American Songbook songs, 54% ("Sentential Lyric-Types in the Great American Songbook", MTO 19.3, 2013); Caplin's sentence ("a two-measure basic idea… immediately repeated") | One corpus count; teaching |
| O2 | **Return at another pitch:** move the whole cell, tonal by default, real if the design asks | Identity holds by I1 | I1 | Established |
| O3 | **Sequence:** restate at a constant step, two or more times in a row | At most three statements, then break off ("rule of 3"); follow the model soon | One textbook ("Comprehensive Musicianship", 7.2); returns keeping only intervals tend to follow the original soon ("Melodic Pattern Repetition and Efficient Encoding: A Corpus Study", Empirical Musicology Review, 2024, abstract) | Teaching; weak corpus support |
| O4 | **Opening kept, ending turned:** keep the head (with its anchors, I4) and write a new tail landing on a different degree or cadence | The head must contain the cell's first downbeat and its first turn; the new tail may break the old contour (it is now a variant, I2) | The period's second phrase "begins to be repeated… but ends this time with a perfect authentic cadence" (Caplin, "Teaching Classical Form"); aa′ "new musical endings… warrant a 'prime'" (Open Music Theory, "Melody and Phrasing") | Teaching; untested |
| O5 | **Fragment:** take the head (about half the cell) and repeat it at a faster pace | Halving the unit (Caplin's 2-bar idea into "one-bar units"); with faster harmonic change | Caplin; "Fundamentals, Function, and Form", ch. 35 ("a breaking down of the initial idea into even smaller parts, repeated at a faster pace") | Teaching |
| O6 | **Liquidate:** each later fragment keeps fewer of the cell's distinctive intervals and rhythms, until only cadence material is left | Ends at the cadence | Schoenberg via "'Away with Motivic Working?' Not So Fast" (MTO 21.3) and "Musical Coherence, Motive, and Categorization" (Music Perception, 1999) | Teaching |
| O7 | **Vary one layer:** change one of rhythm, interval size or decoration and keep the others; prefer rhythm (I3) | One layer per restatement is our coding of "similar but not identical" | Textbook advice; I3 | Inference on teaching |
| O8 | **Return in another mode:** keep degree contour and rhythm, switch degrees 3 and 6 (and 7 if wanted) to the parallel mode, tie it to a turn in the text, keep it rare | Heard mostly through harmony (I6) | A motive "restated in the parallel minor" in a Schubert song; mode mixing "almost always a sign of emotional conflicts" (Laitz, The Complete Musician, ch. 22) | Teaching; perception one study |

## Placing the cell in a song

| # | Rule | Evidence | Strength |
|---|---|---|---|
| P1 | Put the cell's returns at line heads and at the same metrical position as its first statement | Repeated interval patterns tend to recur at the same metrical position (EMR 2024 abstract); "a title cell that seeds and returns" is the design standard | Weak corpus; design |
| P2 | Seed the cell early and repeat it: early, repeated phrases survive best | In 9,639 Dutch folk-song phrases, phrases survived across versions more when shorter (−0.30), less surprising (−0.24), earlier (−0.10), repeated in the tune (+0.09) and with motifs repeated inside (+0.08); marginal R² .05 ("Predicting Variation of Folk Songs…", Frontiers in Psychology 8, 2017) | One study, small effects |
| P3 | Use few cells: one title cell, perhaps one more | Annotated Beethoven movements average 8.22 motifs whose occurrences cover 28.87% of notes ("BPS-Motif…", ISMIR 2023); a song is far shorter; the count is inference | Inference |
| P4 | A default sentence for a line pair: [cell][cell, or cell on V][head][head][cadence], bars 2 + 2 + 1 + 1 + 2 (1 + 1 + 2 at slow tempi) | Caplin; "Fundamentals, Function, and Form" ch. 35 | Teaching |
| P5 | Keep any sequence's highest note below the song's peak note (vector 30, R1) | Our joining of D1 and D2 | Inference |

## Suggestions to the maintainer

- **RV31.1 Code I1 and I2 first as the test of "is this the same cell":** same contour and rhythm at any pitch is a return; any change of direction is a variant. Both rest on several studies.
- **RV31.2 Code O1 to O5 as the design's operations, each with its stated limit,** and record in the design which operation each line uses.
- **RV31.3 Treat a modal return (O8) as an event of the harmony and the word, not of the tune alone.** In the tune it is mostly not heard (I6); "major on 'Mary'" in song 32 is carried by the chords under the word.
- **RV31.4 Prefer rhythm changes to pitch changes when varying the cell (I3, O7).**
- **RV31.5 Keep the anchors (I4) in every variant and in the kept head of O4.**
- **RV31.6 Build the similarity score of I7 and set its cut-off from counts:** on the Open Hymnal (public domain) and OpenScore Lieder (CC0), score every later line against the first line's opening cell, and report the distribution for lines a reader marks as returns against those that are not. No published threshold exists. PREDICTION file first.
- **RV31.7 Count, on the same data, how often lines share an opening and turn their ending, how often sequences run 2, 3 or 4 statements, and where cells return (line heads or elsewhere).** None of these has a published count.
- **RV31.8 Keep retrogrades out of the operation list (I5).**

## Gaps

- Not read: Schoenberg's Fundamentals of Musical Composition itself (bot check; its list of motive-variation methods is unverified and nothing here relies on it); Caplin's Classical Form; Perricone's Melody in Songwriting; the 2001 study of motivic structure and similarity; "Themes as prototypes" (server error); the cue-abstraction papers; the two older studies quoted in the 1978 paper (figures second-hand); the 2004 cognitive-adequacy paper beyond its abstract; Boot, Volk and de Haas 2016; Conklin's Basque study.
- Not found: a note-count limit for a cell's identity; any test of opening kept with ending turned, of fragmentation or of augmentation; any count of melodic sequence in folk, hymn or pop; any count of shared openings with turned cadences; any count of modal return; any motif analysis of hymn tunes with numbers.
- Two tune pages on Hymnary.org were read by one researcher whose brief left out the project's rule against touching that site; nothing from them is used here, and later briefs will exclude it again.
- Every web source was read through a summarising tool; check against the originals before any figure enters a rule. No TheSession or McBride et al. data were used. Notes (outside the repository): `/home/claude/research_notes/The motif/` (`identity_under_change.md`, `operations_in_corpora.md`, `craft_operations.md`).
