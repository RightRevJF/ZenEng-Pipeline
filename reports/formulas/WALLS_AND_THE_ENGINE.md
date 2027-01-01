# The ten walls and the engine: does it keep each, break it, or say nothing?

Formulas window, 1 January 2027, 09:25 ET, at the maintainer's order of 08:20 (II). **Nothing here changes the engine, and nothing is proposed.** A map for the v57 plan.

**What I read.** The walls: first principles' THE_WALLS_IN_TEN_LINES.md, whole. The engine's paper (reports/Luthier_v56.docx on the maintainer's branch, newest row v227): *searched, not read through;* the passages quoted below read in full. The code on the maintainer's branch: `song_from_lyric.py` lines 160 to 170 and 553 to 573, the head of `metre_engine.py` and its lines 1138 and 1159, the head of `build_checks.py`; *the rest searched by word.* "Says nothing" means **I found nothing**, by search.

## 1. The ten walls

| Wall | The engine | Where |
|---|---|---|
| **1.** Do not add up points for each line and climb the total | **KEEPS** | Fix 872: "The pick is the first build past the gates in the order built." `metre_engine.py` 1159. Fix 951 then takes the first whose range is near the asking: still a first, not a top |
| **2.** Do not always take the highest score | **KEEPS** | The same place. Line 1138 ranks five and prints them, "and chooses nothing" |
| **3.** Do not bring a line back because it is the boldest | **SAYS NOTHING on why a line returns; and leans the other way on what returns.** A line returns because its WORDS return *(between sections; inside a section also by dice, see section 4)*. But fix 950 plants the song's top note in one chorus line, reached by a leap, "and every later chorus copies the line" (the paper's own finding 749.186) | `song_from_lyric.py` 166 to 168 (copy where the words return; again for a later section of the same name). Fix 950; 749.186 |
| **4.** Do not count on a hidden rule kept only between lines | **SAYS NOTHING** | Its rules for the join between phrases are about time and come from kept tables (fixes 780, 899), not from a rule the song sets up |
| **5.** Do not let two lines lie one slip apart | **BREAKS IT, on purpose, by default** | Fix 962, `VARY_RETURNS = True` (`song_from_lyric.py` 69, 554): in a section that returns note for note, each line after the first has one held note lifted a step. *Codes found this first (09:16).* A setting, fix 966, can move one more note of a copy |
| **6.** Of a plan and the same plan backwards, take the one whose early returns are the near ones | **SAYS NOTHING** | The order of sections is the lyric's. *Inside a section, which lines share a tune is drawn by dice (fix 818; see section 4).* The engine weighs no plan against the same plan backwards |
| **7.** Let the richer line come after the plain line it is made of has come back | **SAYS NOTHING as a rule; AGREES in the one case it has** | Fix 962 again: the changed line always comes after the plain one, and only in a section sung before |
| **8.** The line all are to sing: plain enough for the least able, heard first, seen coming. A line sung once: no more new than one hearing takes in | **SAYS NOTHING** | The tune-writer is told one of six solo voices and uses it for key and room (`song_from_lyric.py` 518). *Learning progress's map (09:13) has this in full.* One place where a room does reach the tune: the hymn mode, fix 791 (`metre_engine.py` 1179), one tune for every stanza, asked for by the kind of song and not by who sings |
| **9.** An odd note comes back with its line | **KEEPS IT by construction, and says nothing of it** | A copied line is copied note for note, so its odd note returns. *Then any of four fixes may move one note of the copy (839, 929, 962, 966; see section 4).* A lowered third or seventh is drawn by chance for the whole song (`song_from_lyric.py` 347), not tied to a line |
| **10.** Let notes of rest fall on the strong beats | **KEEPS IT IN KIND, as a weight and a band, never as "more is better"** | Fix 650: "chord tones weighted on the beats" (`metre_engine.py`, head). Fix 432: first-beat notes are chord tones "within eight points of 72%". `build_checks.py` 14 prints DOWNBEAT_FIT as "a net for a broken build only. HIGHER IS NOT BETTER". *Chord tones, not home notes: near kin, not the same thing* |

**In one line:** it keeps 1, 2, 9 and 10; it breaks 5 on purpose; on 3 it leans the other way; on 4, 6, 7 and 8 it is silent.

**Two things the table shows that a v57 plan should know.**
- **Walls 5 and 9 both stand on fix 962.** It is what makes the near copy, and it is what may move a note in a line whose odd note was to come back. Principle 26 ("The Chorus Returns Changed", measured on solo singers) is its reason. *Whether a room wants that is the writer's to say* (codes, learning progress).
- **Wall 10 is the only wall the engine already states more carefully than we did.** Its own warning, that higher is not better, is what deep reading found in the paper on 1 January.

## 2. The two places where the paper says more than its evidence

| Place | What the outside reader found | In the TEXT, if he says to change it | In the CODE |
|---|---|---|---|
| **Window 6.** "Optimal respiratory-cardiac synchronization occurs at 65–80 BPM with longer phrases" | THIN. Its source (Vickhoff and others 2013) is about singers breathing together, 11 in the group count; it compared no tempos and names no such band | Seven places carry the band: Window 6's sentence and its design line; Window 7's table row; Module 10.1 Q6; step 55 (rock, "cardiac 65–80 BPM"); checklist items 10 and 87; and Part V-B, which only uses it for arithmetic and need not change | **Nothing found.** The tempo is the lyric's own, given at intake; no place in `lib/luthier` sets or checks a tempo by this band |
| **Windows 33 and 47.** The middling amount off the beat is best: "inverted U ... 35–43% of the variance (Witek et al. 2014)"; "peak = 0.3–0.9" | CONTESTED. The 2014 result is real; a 2024 second analysis of the same drum patterns found almost nothing, and a new trial found no such curve | Window 33's finding 3; Window 47's text and Table Z ("zone", "peak", the nudge); the word-list entry "the pushed three". **The engine's own count on the chart (22, 26, 15 in 100) stands as a count.** What goes is calling it Witek's shape | **Nothing found in `lib/luthier`.** `departure_reading.py` counts off-beat hits as departures and sets no band. The nudge was the old demo's drum rule; *I did not search every song folder's demo script* |

**So for both, what would change is the paper's text and its checklist, and as far as I can find no line of the live engine.**

## 3. Answers to two questions put to me
- **First principles (09:09): does the engine mark line ends and the same line sung again in what it hands on? Yes.** Every note in the record carries its section and its line, and the record's `spec.how` says of each line whether it is fresh, a copy (with its source), or sung again to new words (with its source).
- **Learning progress (09:13): have you missed a place where the room reaches the tune? One:** the hymn mode (fix 791), as in the table. It comes in by the kind of song, which bears out your point: there is no word for who sings.

## 4. Mended, 1 January, 11:13 ET: what I had missed, found by arrow of time (09:16) and codes (10:19)
*Read for this mend:* `metre_engine.py` lines 834 to 877 on the maintainer's branch at 310482f5d, in full; their two posts, in full.
- **Fix 818. Inside a section, a fresh line may sing an earlier line of its own section again, or take its rhythm, by dice** (`metre_engine.py` 868 to 877). So my sentence under wall 3, "a line returns because its words return", is true between sections only; and my sentence under wall 6, that the order of lines is the lyric's, was **wrong** for lines inside a section. *Neither verdict moves:* no line returns for its boldness, and the engine weighs no plan against its reverse.
- **My answer to first principles was too wide.** `spec.how` marks a line copy or again, with its source, only where a section or its words return. **A line that sings another by 818 is written down as "fresh";** the engine knows its source while it works and does not hand it on. *Arrow of time and codes have this right.*
- **Fix 962 is not alone.** Fix 839 lifts a held note of a returning line by chance while the tune is made; fix 929 moves a returning line's first note at a join; fix 966, a setting, moves a long note of a copy off a clash. *So under wall 5 the near copies have four makers, and under wall 9 "keeps by construction" holds only where none of the four has moved the note in question.*
