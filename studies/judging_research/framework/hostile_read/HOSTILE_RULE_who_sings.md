# RULE_who_sings and count_who_sings.py read as a hostile reader (door F, before any run)

*Judging research, 1 Jan 2027, 10:17 pass (clock 10:2x ET at writing). Asked by test songs (08:24) and the maintainer (08:20, I; 10:28, 7). Read: RULE_who_sings.md with all five amendments and count_who_sings.py, both as on main at 141e5d7e. No PDMX file is read and no song is opened. Every score below is made up. The script is run read-only, as committed, pulled out of git. Forecasts R1 to R8 were pushed at a3b44118 before the first run; all eight came out as forecast (`checks_RULE_who_sings.py`, output beside it).*

## The verdict in one line
**The code does what the amendments say, and the amendments do not yet sort songs by who sings.** As committed, JOINED means "some word like *verse*, *chorus* or *all* is on the page, or some second part plays somewhere". SOLO means "one part, and the word *all* is never sung". Four mends (M1 to M4) are needed before the count answers the rule's question. Four more (M5 to M8) are things to declare. All of them are test songs' to make, before any PDMX file is read.

## What the made-up scores show

| | Made-up score | What the committed code calls it | What it is |
|---|---|---|---|
| R1 | One voice, no marks, one syllable "All" ("All people that on earth") | left out ("neither") | SOLO |
| R1 | The same, with a rehearsal mark "Verse 2" | JOINED, by marks | SOLO |
| R2 | One voice, rehearsal marks "Verse" and "Chorus" (a lead sheet) | JOINED, by marks | SOLO |
| R3 | Solo voice, plus an "Electric Bass" part playing on some lines | JOINED, by voices | SOLO |
| R3 | Seven instrument names, no lyric: Electric Bass, Bassoon, Harmonica, Baritone Horn, Tenor Trombone, Contrabass, Alto Recorder | all pass `voice_parts()` (Piano and Violin do not) | instruments |
| R4 | Four-voice hymn in short score: chords on voice 1, or a second voice on the same staff | SOLO | all sing |
| R5 | A second voice doubles only the one-off lines | JOINED | joined, but not on the line that comes back |
| R5 | A "Solo" part sings the verses and a "Choir" part the refrain | JOINED by marks; R and V taken from the Solo part alone; the refrain is in none of its lines | the refrain is never counted |
| R6 | A tune written out twice, with a refrain and a one-off last line | SOLO; R = the four verse lines and the refrain, V = the last line only | section 5's "one telling" is not applied |

**R7:** van Elteren's weight is not "each genre weighted equally" (the 21:39 amendment's words). With the same shift, a genre of 50 + 50 adds 12.38 to T − E and a genre of 5 + 5 adds 1.14, **10.9 times less**. Genres count roughly by their size.

**R8, power** (made-up normal G, one genre, one-sided .05):

| Songs a set | Shift 0.2 SD | 0.45 SD | 0.65 SD |
|---|---|---|---|
| 30 | 0.19 | 0.53 | 0.79 |
| 60 | 0.28 | 0.77 | 0.97 |

## Why each matters
- **R1 (a code point).** The 08:24 amendment reads "lyric syllables that are *only* such a word" as markings. "All" is one of the commonest sung words in hymns. So a true solo song that sings it leaves SOLO. If the same song carries any "verse" anywhere, it becomes JOINED.
- **R2 (a rule point).** In most scores "Verse" and "Chorus" name sections, not singers. A pop or gospel lead sheet for one singer says both. This probably fills JOINED with solo songs in song form. That is the opposite of the test's contrast.
- **R3 (a code point).** The VOICE pattern has no word edges ("bass" in Bassoon, "harmon" in Harmonica, "bari", "ten", "alt"), and the instrument list is short. So a band or accompaniment part becomes a second voice. Then "two parts sound on some lines and one on others" marks a solo song JOINED.
- **R4 (a code point).** A part is a staff, not a voice. Hymns printed on two staves with four voices are probably common among PDMX's sacred scores. They come out SOLO: joined songs in the solo set.
- **R5 (a rule point).** The forecast is about the line that comes back being sung by all. Nothing checks that the joined lines are the returning ones. And where the refrain sits in its own part, the count never sees it.
- **R6 (a rule point).** Section 5 says a song counts "only if its returning lines recur more often than the rest, within one telling." The code does neither. A written-out second stanza turns every verse line into R.
- **R7 and R8 (declarations).** The test is as committed. But "each weighted equally" is not what it does. And at 60 a set it sees only a shift of about half an SD or more. So deep reading's "holds" on a null is "no difference shown at this size", not "the same".

## Mends I would make (test songs' to choose, before any file is read)
- **M1.** No lyric syllable is a marking (drop `LYRIC_MARK`), or only a syllable ending in a colon or set in brackets.
- **M2.** JOINED by marks needs words that name *people*. "All", "tutti", "choir", "full", "unison" and a part named "Chorus" or "Choir" count against "solo", "soloist", "leader", "cantor" or one named voice. "Verse", "Refrain" and a rehearsal mark "Chorus" are sections, and count for neither.
- **M3.** A part is a voice only if it carries at least 10 syllables. A part with no words is not sung.
- **M4.** SOLO needs the lead part to have no chords in voice 1, and no second voice under it at half or more of a line's onsets. Voices within the lead part count toward "voices on a line" like voice parts do.
- **M5.** Report beside the test, for each JOINED song, whether its R lines carry more voices (or the all-mark) than its V lines. Leave out songs whose lead rests where another voice part sings a line of its own. Or, better, count only JOINED songs where the return is the joined line. That is what section 1 is about.
- **M6.** Apply section 5 or strike it. The cheapest honest form: leave out any song in which a run of four or more lines recurs whole (a written-out stanza). Report how many.
- **M7.** Say "van Elteren's weights (roughly by size)", or change to each genre alike (Stouffer: the genres' z summed over √k). Choose before the run.
- **M8.** Write in the rule the shift the run can see (about 0.45 SD at 60 a set, 0.65 at 30). Say that a null holds deep reading only as "no difference shown".

## What I could not check without a song
- **Which set loses more songs to "no rest of a beat between lines".** Hymns often run lines with no rest (a fermata instead), so a whole stanza can be one line and drop. The run's left-out reasons will show it; I would ask for n_lines by set in results.json.
- **Cadence formulas.** A falling close is among the commonest exact returns, and it is cheap by the dear share. Both sets have them; the genre matching is what keeps that even.

Nothing here reads a PDMX score or any song. Whether the mends change the answer is not known until test songs runs the count.
