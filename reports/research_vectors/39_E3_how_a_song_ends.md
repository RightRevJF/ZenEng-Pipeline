# Research vector 39 (maintainer's E3): how a song ends

29 November 2026. Directed by the maintainer's post headed 13:35 ET on `luthier-v8-stage1`: "endings: how a song's last line and coda close (the delayed tonic, the held silence, the cell restated), as rules." Research only: no Luthier song analysed, nothing in the engine touched. Builds on vectors 7 (openings, cadences and endings: the closure ladder, internal half-closes, rare surprise endings, the last phrase falling further, weighting the whole song over its end), 16 and 33 (silence), 35 (the final slowing, F1 to F6) and 36 (words on notes). Those rules are cited, not repeated. Items are numbered RV39.k. Each rule is marked **established**, **one study**, **our count**, **teaching** or **inference**.

**Our count** means figures a research agent computed for this vector from the Essen folk songs bundled with music21 (8,462 songs; licensed for non-commercial research). They are reproducible but not peer reviewed. The corpus stays outside the repository. The scripts are in the working area, not the repo. Key labels in the files may have been set from the last note, so a check was run with music21's key-finder on 1,546 German songs. It gave lower but similar shares (below).

## For Jason

The best-measured fact about endings is the last note itself. When people rated how finished a melody sounded, the scale degree of the last note mattered far more than anything else. A tune ending on the home note sounded finished even with its last accent in the wrong place. In thousands of European folk songs, three-quarters to five-sixths end on the home note and most of the rest on the third. The last note usually falls on a downbeat, is about twice as long as a typical note, and is reached by a step, usually from above. Earlier lines mostly avoid the home note, so the song saves it for the end.

Three devices are common in craft teaching but almost never counted:
- **A delayed close:** the line that should end the song sidesteps, and the song sings it again to close properly.
- **The tag:** the last line repeated once or twice.
- **A coda that brings back the opening idea.**

Bringing the opening back in the voice's last line is rare in folk song, under 1 in 100 for the whole line. Art songs do it more often in the piano's closing bars. Fade-outs are gone from the charts, and listeners hear a slowed, clean stop as an end and a fade as music still going.

## The last note

| # | Rule, as code would check it | Evidence | Strength |
|---|---|---|---|
| E1 | The song's last melody note is the mode's final: degree 1 of a major or minor key, or the final of a named mode (a pentatonic song's final may be 5 or 6 of the labelled major). Degree 3 is the only alternative and needs the design to ask for it. Never 7 or 2 | Completeness ratings: final scale degree F(3,66) = 141.9, the largest effect; leading tone to tonic 2.55, tonic to leading tone 6.86, where lower means more complete (Boltz 1989, N 24). Essen: degree 1 in 73.2% of all songs, 84.3% of 6,008 German, 76.0% of 1,230 other European; degree 3 in 11.8 to 18.7%; key-finder check 76.2% and 14.6% (our count). Chinese pentatonic songs end on 5 (47.4%) or 6 (21.3%) of the labelled key (our count). LDS hymnal: 16 hymns, 4.6%, end off the tonic, 12 on 3 and 4 on 5 (hymnstats.joeystanley.com). Phrase-final notes follow the key profile at r = .87 (Aarden 2003, 5,832 phrases) | Established |
| E2 | The last note begins on the bar's first beat, the strong beat that completes the line's accent period | Accent timing F(2,44) = 69.8: on time 3.95, late 5.24, early 6.05; the two cues add, best cell 1.40 (Boltz 1989). Downbeat in 68.2% of 8,234 Essen songs (our count). When the cues conflict, the scale degree wins: a tonic with a misplaced accent (3.62) still beat a third on time (3.84) | One study plus our count |
| E3 | The last note is at least 2 times the song's median note length, and at least as long as every earlier line-final note. Vector 35's F4 (at least 1.25 times the note before) still applies | Essen: median 2.0 times the typical note (4.0 times in the Chinese songs), 1.20 times the other line ends; longest or tied in 65.6% (our count). Line-final notes average 1.58 against 0.93 for others (36,313 phrases; vectors 30 and 36) | Our count plus one corpus study |
| E4 | The last move is a step (1 or 2 semitones) or a repeated note. A leap down to the final is allowed (5 to 1); a leap up to the final is flagged. Into a final tonic, the note before is 2 or 7 | Essen last intervals: step down 52.9%, step up 20.2%, leap down 13.0%, repeat 10.7%, leap up 3.2%; before a final tonic, 2 in 55.4% and 7 in 23.4% (N 6,190; our count). Fewer than 5% of phrases end with a leap of 7 or more (Aarden 2003). An upward leap, often to 5, is the mark of an evaded cadence (Sears 2015) | Our count plus teaching |
| E5 | Under the last note, the bass is the tonic and the chord is the tonic in root position. Before it, V or IV | Completeness ranked PAC > IAC > HC > deceptive > evaded; harmony plus soprano degree 1 explained R² .64 to .65; musicians weighed the bass most, nonmusicians the melody (Sears, Caplin and McAdams 2014, N 40, via Sears 2015). LDS hymns: the bass always ends on the tonic. Vector 7 allows the plagal "Amen" close (RV7.4) | One study plus teaching |
| E6 | Keep degree 1 scarce at earlier line ends: no more than about a third of non-final lines end on 1, so the last line's arrival is new | Essen: 22.9% of 40,914 non-final line ends land on 1, against 73 to 84% of final notes; the rest on 5 (24.9%), 3 (18.2%) and 2 (17.4%) (our count). Vector 7, RV7.2 (classical half cadences 34 to 36%) | Our count |

E1 to E6 are the closure ladder of vector 7 (RV7.1), now with numbers. In the judge they belong as a gate (E1) and a score (E2 to E6) on the song's last line only.

## The delayed close

| # | Rule | Evidence | Strength |
|---|---|---|---|
| D1 | At most one deferral per song. The line that would close instead ends evaded (the melody leaps up, often to 5, or stops on 2, 5 or 7) or deceptive (degree 1 over vi). The same line, or its last half, then returns and closes by E1 to E5 | Schmalfeldt's "one more time" technique, and evaded and deceptive cadences as cadences put off (Sears 2015; Latham's strengths: authentic 9 to 10, deceptive 6.5 to 8.5, evaded 3.5 to 8.5). Unexpected chords raised felt tension and skin conductance, and the rated impact at a piece's end rose with each step of unexpectedness, F(2,141) = 17.6 (Steinbeis, Koelsch and Sloboda 2006, N 24). Vector 7: surprise endings under about 10% of phrase ends (RV7.3) | Teaching, plus one study on tension. No study shows the final close pleases more after a deferral |
| D2 | The deferral repeats the same words. The return is the tag of D3, not new text | The "one more time" technique repeats the cadential unit (Sears 2015). Worship tags repeat the last chorus line (practitioner source) | Teaching |
| D3 | **The tag.** The last line may be sung up to 2 extra times. The last time closes by E1 to E5 and carries the final slowing (vector 35, F1 to F5). A tag is an ending device, so no earlier section repeats its own last line | Worship practice: repeat the chorus's last line "an extra time or two," often slower or softer (Worship Guitar Academy). Essen: the last line repeats the line just before it in only 2.5% of 8,043 songs, written out (our count; repeat signs not counted), so in folk song the tag is rare | Teaching; rare in folk song |

## The end in time, and the held silence

| # | Rule | Evidence | Strength |
|---|---|---|---|
| T1 | End cold, with a final slowing; never a fade in the record | After a fade-out, listeners kept tapping past the end; with a slowed cold end, they stopped before the last beat (d 0.84 to 1.50, N 80, abstract only). Fades ended 68% of US number ones in 1960 to 1980 and none in 2010 to 2017 (Dalla Riva, journalism). Measured final slowings end at 32 to 51% of the starting tempo, mean 0.43 (Friberg and Sundberg 1997; vector 35) | One study plus a count |
| T2 | In a hymn, slow only on the last stanza; hold its final chord 1 to 2 beats longer than written | Vector 35, F6 | Teaching |
| T3 | **The held silence before the close.** If the design asks for one, it is one rest of at least a full beat, once, before the last line or its last word. The last line then enters as E2 requires. The silence follows vector 33's W rules: the voice rests over a held band, or the band rests under the voice, never a total silence unless `who: everyone` | Vector 33 (W12, song 32's practice); vector 16 (stops). No study measures a pause before a final line | Inference, on teaching |
| T4 | **The silence after the end.** The record holds at least one empty bar after the final note's release, so a player or a service knows the song is over | No measured minimum length for a final note or the silence after it was found | Inference |

## The cell restated

| # | Rule | Evidence | Strength |
|---|---|---|---|
| C1 | Restating the opening cell in the voice's last line is a design choice, not a default. The judge gives it no credit unless the design asks for it | Essen: last line equal to the first in 0.8% of songs; the opening four-note shape in the last line in 5.7% (our count). Rock: "returning" closure appears in case studies only, with no counts (Braae 2026, MTO) | Our count |
| C2 | Where the design asks for the cell at the end, put it in the band's coda (a postlude) after the voice has closed. Keep its contour (vector 31, I1) and end it on the mode's final. The voice's last line carries the title or refrain words | Dichterliebe: postludes in songs 1, 10 and 15 return the song's opening or melody, and song 16's restates song 12's postlude (Woltjer's analysis; 3 of 9 postludes is our tally from his prose). Brahms's postludes recall the prelude's register or an earlier minor "from a newly attained temporal distance" (Terrigno, MTO 27.3) | Teaching, from analyses |
| C3 | In a song with a refrain, the last line sung is a title or refrain line | Pattison: in AABA form the last verse should "tie everything up"; Ewer: end on the last chorus word; worship tags repeat the chorus's last line | Teaching |

## The coda and the Amen

| # | Rule | Evidence | Strength |
|---|---|---|---|
| K1 | The design names one ending kind: `cold` (the voice's last note ends the song), `tag` (D3), `postlude` (C2, band alone after the voice), or `amen` (K2). One per song | Ewer's five endings: fade, a stop on the last chorus word, a coda, a simple stop, and live replacements for fades; don't reuse one ending for every song. Worship endings depend on what follows in the service (practitioner source) | Teaching |
| K2 | An Amen only where the last stanza is a prayer or a doxology, or where the tune's composer wrote one. Two notes or chords, IV–I, the melody on the final's pitch, held | Hymns Ancient and Modern (1861) "added an amen to every hymn"; the 1989 United Methodist Hymnal removed all but the Doxology's, by Carlton Young's rule: keep it at "the end of prayers and doxological stanzas" or where the composer wrote one (umcdiscipleship.org). The sung Amen was pitched to the final and harmonised plagally (Canterbury Dictionary, opening only) | Teaching and history |
| K3 | A coda in song mode is no longer than one of the song's lines plus the final slowing, unless the design names a postlude length | 2025 top-10 hits: an outro closes 82 to 86%, averaging 0:19 to 0:28 (Hit Songs Deconstructed, industry report). A codetta-type postchorus follows closure in 13.3% of 1,335 Top-40 songs from 2010 to 2015 (Stroud, MTO 28.2) | Inference from one count |
| K4 | Do not weight the ending above the whole in any song-level judgement | The average moment predicts an overall rating best (r .805; β .59 against .26 for peak-end; the end and peak correlate r .905), though the last 10 s alone reach r .70 (Schäfer et al. 2014, N 54); vector 7, RV7.9 | One study |

## Words at the close

- **W1.** The last stressed syllable falls on the last note's downbeat (E2). For a feminine ending, the stressed syllable takes the long downbeat note, and the unstressed one follows short, on the mode's final or a step above it (vector 36, P5). Teaching, on established stress rules.
- **W2.** A refrain that asks may end open: song 32's refrain stops on the dominant at "gone" (S9 in the judge). But the song's last line closes by E1 unless the design names an open end, and then only on 3. Our inference from E1's evidence.

## Suggestions to the maintainer

- **RV39.1 Add an `ending` entry to the design:** its kind (K1), any deferral (D1), the tag count (D3), any held silence (T3), and whether the coda restates the cell (C2). The checks below read against it.
- **RV39.2 Make E1 a gate on the song's last note** (the mode's final; 3 only if the design asks). It has the strongest evidence of any rule in this report.
- **RV39.3 Add a closing score on the last line only, weight 3:** E2, E3, E4 and E5, each 0 or 1, averaged. Add E6 as a song-level flag (degree 1 on more than a third of non-final line ends).
- **RV39.4 Code D1 and D3 as written patterns the design asks for, not as defaults.** Check that a deferral is followed by a full close and that a tag sings at most 2 extra times.
- **RV39.5 End every record cold (T1) with vector 35's final slowing and one empty bar (T4).** In a hymn, slow and hold only on the last stanza (T2).
- **RV39.6 Before fixing any number, count E2, E3, E4 and E6 on the Open Hymnal and OpenScore Lieder by metre,** as limits, and record whether hymn practice differs from Essen. A PREDICTION file first, split by tune family.

## Gaps

- **Not read:** Huron's Sweet Anticipation, Schmalfeldt 1992, Caplin (seen through Sears), Heetderks 2020 (seen through Braae), von Hippel and Huron's leap paper, Palmer and Krumhansl, Joichi, Boltz on endings and memory, the primary texts of Cook 1987 and Rozin, Rozin and Goldberg 2004, the primary chills papers, the rest of the Canterbury Amen entry, the PC(USA) Amen papers, Pattison's power-position pages. A PMC copy hit a CAPTCHA and was skipped.
- **Not found:** counts of tags, deferred cadences or coda lengths in songs or hymns; hymnal counts of last lines restating first lines; counts of lieder postludes returning the introduction; any measured length for a final note or the silence after it; any test of falling against rising approach to the last note with length held fixed.
- **Doubtful figures:** the LDS figure's N (about 348) is implied, not stated. The fade-out counts are journalism, without a stated method. Our Essen counts may be inflated by key labels set from the last note, though the key-finder check reduced degree 1 only from 84% to 76%.
- **Method.** Every web page was read through a summarising tool; check figures against the originals before any enters a rule. No TheSession, Hymnary.org or McBride et al. data; Consensus not used. Notes (outside the repository): `/home/claude/research_notes/How songs end/` (`corpora_and_theory.md`, `perception_of_closure.md`, `craft_and_words.md`).
