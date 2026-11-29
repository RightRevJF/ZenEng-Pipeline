# Research vector 42 (maintainer's G2): recitation

29 November 2026. Directed by the maintainer's post headed 14:05 ET on `luthier-v8-stage1`, verbatim: "Recitation. When a verse should sit on one or two notes (reciting tones, psalm tones, parlando, the 'low narrow verse' against the lifted refrain): what marks a text as wanting it, how long a repeated note holds before it deadens, how the recitation is left." Sharpened by the 14:07 post: in the fourth reading "the refrain's inner lines recite (C C C D C, A) where the original's each have a turn".

Research plus desk counts. The research agents counted music21's bundled Essen folk songs and Bach chorale sopranos (non-commercial research use; corpora and scripts outside the repository). This report also uses the repository's metre atlas and the 15 song 32 lines that exist as data, against the fourth reading's same lines. Nothing in the engine was touched. Builds on vectors 29 (psalm and chant formulas, not repeated here), 33 (silence and the word), 36 (words on notes) and 41 (G1). Items are numbered RV42.k. Strength marks: **established**, **one study**, **teaching**, **our count**, **inference**.

## For Jason

No study has found the point where a repeated note goes dead, in notes or in seconds. Counts set a working limit instead. In about 7,000 European folk songs, the longest run on one pitch is usually 3 notes, and only 1 song in 20 goes past 6. Bach's chorale tunes are stricter: 1 in 20 passes 4. Long runs behave like a mode the tune switches into: once a run reaches 4 or 5 notes, it is twice as likely to keep going as a run that has just started.

The old rules for recitative say which words recite. Narration and information do. Reflection and feeling, the title and the turn, do not: there the voice takes the tune. Puccini does just that. The voice holds one note while the orchestra plays the tune, then takes the melody at the emotional turn.

On your Gardener the counts settle something. In the lines that exist as data, the original's verses repeat a note on only 8 moves in 100, and its refrains 21. The fourth reading repeats 27 and 36. So the original's "reciting" verses get their character from a low, narrow range, not from sitting on one note. The engine has been copying the wrong feature.

## What marks a line as wanting recitation

| # | Rule, as code would check it | Evidence | Strength |
|---|---|---|---|
| R1 | A line may recite only if the design's `reading` (vector 32) marks it as narration, report or information: what happened, who was there, what was done. A line marked as reflection, feeling, address, the turn, or a title or refrain line does not recite; it gets a turn (vector 41, F3 and the peak rules of vector 30) | Recitative "carries the brunt of the plot", often in prose; aria carries reflection and feeling (San Francisco Conservatory analysis lectures). Verse lyrics advance the story; the chorus repeats and holds the title (Open Music Theory, verse-chorus form). Sulzer: recitative mixes plain narration with sudden strong feeling, which the setting must mark | Teaching |
| R2 | Where a reciting section reaches the emotional turn, the voice leaves the reciting note and takes the melody, often higher | Puccini: the reciting voice holds a repeated note (Tosca's repeated b-flat) while the orchestra carries the tune; the voice takes the melody at the emotional turn, often an octave higher at the close (Baragwanath, MTO 14.2) | Teaching, from analysis |
| R3 | Supporting signs in the words, used only to break ties when the reading is silent: syllable count above the song's median, a list, reported speech, no end rhyme. Two or more signs make the line a candidate | Draft from the text-and-craft notes; no study links text type to range or repetition with counts | Inference |
| R4 | In the band, recitation is supported, not doubled: when the voice recites, a part carries motion (a figure, a moving inner voice) or the harmony changes under the held pitch | Puccini (above); Conniff: a run of same-note starts needs harmony or rhythm to bring a surprise; Ewer: a static line hands attention to the words | Teaching |

## How long a repeated note holds

| # | Rule | Evidence | Strength |
|---|---|---|---|
| H1 | **Hymn style:** a run of one pitch is at most 4 notes; 5 or 6 only on a line R1 marks as reciting; never 7 or more | Bach chorale sopranos (412, some tunes shared): longest run median 2, 90th and 95th percentiles 4, 99th 6; 4.9% of tunes have a run of 5 or more, 1.0% of 7 or more (our count). Open Hymnal: longest run quartiles 2, 3, 3 in 4/4 and 3/4 (197 and 46 hymns; metre atlas) | Our count |
| H2 | **Folk and song style:** up to 4 is ordinary; 5 or 6 is marked and needs R1; 7 or more is deliberate recitation and needs all of H4 | Essen European (7,159): longest run median 3, 90th percentile 5, 95th 6, 99th 8; 15.0% with a run of 5 or more, 2.5% of 7 or more. German children's songs (213): 99th percentile 13. Chinese (1,224): 95th percentile 5 (our count) | Our count |
| H3 | **Pop style:** runs are about twice as long (longest-run median 6, upper quartile 8). Do not carry pop limits into hymn_lead mode | CoCoPops Billboard, 160 songs (metre atlas): longest run quartiles 4.75, 6, 8; repeated notes 31% of moves at the median | Our count from the atlas |
| H4 | A run of 5 or more keeps life by at least two of: unequal note lengths inside it; a change of harmony under it; ending on a stressed or key word; a wider range in the next line or section | Speech heard as song: steadier pitch within syllables turns speech into song (27.6 against 40 semitones per second; Tierney et al., 24 against 24 phrases); contrasts in note length helped, a regular beat did not (Falk et al. 2014, abstract only); a regular beat between repeats made no difference (Margulis et al. 2015, 24 listeners). Teaching from Conniff and Ewer above | One study each, plus teaching |
| H5 | Repeated notes as a share of a section's moves: hymn style at most about 0.25; above 0.33 flag in any style except pop | Bach sopranos 14.4%; Essen European 21.6%; German children's songs 32.6%, the highest of the folk sets; Open Hymnal 4/4 median 0.16, upper quartile 0.23 (our counts). Song 32's lines that exist as data: verses 0.08, refrains 0.21; the fourth reading's same lines 0.27 and 0.36 (our count) | Our count |

Why a long run behaves as a mode: in the European folk songs, once a run has begun, the chance of one more repeat rises from 0.18 at the first repeat to about 0.36 by the 4th or 5th note and 0.47 by the 7th (our count). A tune either sets a word or two on a pitch, or enters a reciting stretch. So the engine should choose recitation for a line (R1), not let repeats pile up note by note.

The brain treats a long run as a stronger prediction: a change after 36 repeats registers more strongly than after 2 or 6 (Haenschel et al. 2005, 40 adults). That is a reason the note that leaves a run is heard as an event (L1 below). It is not a measure of boredom. No study rates boredom against the number of repeats.

## What a reciting line is: range, not only repeats

| # | Rule | Evidence | Strength |
|---|---|---|---|
| N1 | A reciting line is first of all narrow and low: range at most 7 semitones, centred below the refrain's centre. Repeated notes are allowed within H1 to H5, but are not what makes it recite | Song 32's verse lines that exist as data span 5 to 9 semitones, with longest runs of 1 or 2, while its refrain lines span 7 to 12 (our count). Broadcast English falls about 1.2 to 2.7 semitones a second (5,652 utterances), about 5 semitones over a 2 to 3 second phrase (our arithmetic), so a narrow line is already near speech. Read passages span about 13 to 15 semitones per speaker (88 speakers, four languages) | Our count plus one study |
| N2 | Sulzer's setting rules for every reciting line: one note per syllable; stressed syllables on strong beats; longer notes for words a reader would dwell on; rests only at real breaks in the sentence; a cadence only where the sentence ends; a question's or exclamation's cadence on its main word, not its last syllable | Sulzer's 11 numbered rules for recitative (Boyle's translation, MTO) | Teaching |
| N3 | A reciting line falls 1 to 2 semitones over its last stressed syllables, as speech does; a line with no fall sounds like chant | Speech declination (above); the falling cadence of every psalm tone (vector 29) | Inference on one study |

## How the recitation is left

| # | Rule | Evidence | Strength |
|---|---|---|---|
| L1 | The line leaves the reciting pitch once, on its last stressed content word, and closes with 2 or 3 moving notes, by falling step or falling fourth | Psalm tones fit only a small fixed cadence to the last one or two stresses (vector 29). The falling-fourth formula: the voice on the leading tone anticipates the tonic, then drops a fourth; the voice finishes before the bass strikes the tonic. In one Bach recitative the falling false fifth closes a line 4 times and the falling fourth 3 (Boyle and Sherrill, MTO 2024, one piece) | Teaching plus one piece |
| L2 | No more than 3 lines in a row start on the same pitch, and the refrain does not start on the verse's reciting pitch unless its next anchor is higher | Conniff: starting line after line, and then the chorus, on the same note is the danger unless harmony or rhythm brings a surprise. The number 3 is ours | Teaching; the number inference |
| L3 | **Verse to refrain:** the refrain's centre is above the verse's, and its peak at least 3 semitones above the verse's peak. Practitioners report the gap as small, so the rule fixes direction, not size | Choruses have a slightly higher pitch (coefficient 0.10, 95% CI 0.07 to 0.12; 649 Billboard songs, audio features; Van Balen et al., ISMIR 2013). Choruses are marked by a higher-register melody (Summach, cited by Open Music Theory). The chorus is only "a note or two" higher and the ranges overlap; lowering the verse is the alternative (secretsofsongwriting.com). Song 32: verses in D4 to B-flat4, the refrain climbing to D5 (HOW, section 2) | One study plus teaching |

## Song 32 and the fourth reading on these rules (our count)

Same 15 lines (verse lines: the first lines of verses 1 to 3 and all of verse 4; refrain lines: 1 and 4 of refrains 1 and 2, lines 1, 3 and 5 of refrain 3):

| Measure | Original | Fourth reading |
|---|---|---|
| Repeated notes, verse lines (H5) | 0.08 | 0.27 |
| Repeated notes, refrain lines (H5) | 0.21 | 0.36 |
| Longest runs, verse lines | 1 to 2 | 1 to 3 |
| Longest runs, refrain lines | 1 to 3 | 1 to 3 |
| Range, verse lines | 5 to 9 | 5 to 11 |
| Range, refrain lines | 7 to 12 | 5 to 12 |

Neither has a run over 3 in these lines, so H1 and H2 are met by both. The difference is the share of repeats (H5), and the narrowing of two refrain lines to 5 semitones. Both are what R1 and L3 forbid: refrain lines are title lines and get a turn, and refrains stand above the verse.

The other verse lines exist only as print (read by eye), so the original's verse character beyond these lines is not counted here.

## Suggestions to the maintainer (for 749.302)

- **RV42.1 Choose recitation by line from the design's reading (R1), never by default.** Refrain and title lines get a turn. This answers the 14:07 fault directly.
- **RV42.2 Hold the fill to a repeat share per section (H5):** hymn style at most 0.25, flag above 0.33. Set the exact band from the Open Hymnal by section once lines are counted.
- **RV42.3 Make a reciting verse narrow and low first (N1, L3), with runs inside H1.** Range is what the original uses.
- **RV42.4 Code H1 as a gate in hymn_lead mode** (no run of 7 or more; 5 or 6 only on a reciting line), and **H4 as a check on any run of 5 or more.**
- **RV42.5 Leave the reciting pitch by L1:** once, on the last stressed content word, with a 2 or 3 note falling close.

## Gaps

- **Not found:** any rating of boredom or monotony against the number of repeated notes or their length in seconds; counts of repeats by section in pop (RS200 would not download; adding the CoCoPops repository was refused by the permission system and skipped); counts linking text type to range or repetition; any figure for how many syllables a speaker holds near one pitch; a primary source for the claim that recent pop melodies are more monotone (Hamilton and Pearce 2024's abstract, 366 songs, does not mention repeated notes).
- **Not read:**
  - de Clercq 2017, Adams 2009 and Summach 2012.
  - Purcell and Verdi parlante sources.
  - The second half of the Sulzer translation (including the section on the falling fourth).
  - Perricone and Pattison.
  - Animal studies of adaptation to a repeated tone.
  - Falk et al. beyond the abstract.
  - Huron's and von Hippel's figures (not found online).
  - arXiv 2408.12635, which was McBride et al. and excluded.
- **Method:**
  - Run counts are in notes, not seconds, so no tempo limit can be given.
  - Some Bach settings share a tune.
  - Every web page was read through a summarising tool; check figures against the originals before any enters a rule.
  - No TheSession, Hymnary.org or McBride et al. data; Consensus not used.
  - Notes (outside the repository): `/home/claude/research_notes/Recitation in song/` (`text_and_craft.md`, `repeated_notes.md`).
