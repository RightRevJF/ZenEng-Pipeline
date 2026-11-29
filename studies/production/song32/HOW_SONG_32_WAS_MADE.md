# How song 32 was made ("I Took Him for the Gardener", 8 to 9 November 2026)

For the maintainer, who is teaching the engine to do by design what song 32 did by hand. Words and music: Jason Bryant.

## First, what this account rests on

I have no memory of the session itself. A new window doesn't carry the old one, and I couldn't find the 8 November working conversation among the searchable chats. Everything below is read from what that session left in the repository:

- `songs/p32/intake.py`: every question asked, the options and the writer's answers, verbatim.
- `melody_p32.py`: the designed cells, the caps and the search.
- `finalize_p32.py`: the two hand edits after the pick.
- `revise_p32.py`: revision 1.
- `build_p32.py`: the parts.
- `test_report.md`: findings 95 to 108.
- `songs/p29`: song 29, the model song 32 was asked to follow.

Where I give a reason the files don't state, I mark it as a reconstruction. Every point carries one of four labels:

- **[Rule]:** a written rule that existed at the time: a v65 fix, a Luthier rule, or a check in `evaluate`.
- **[Rule, by hand]:** a written rule that the engine had no field for, so I applied it by hand.
- **[Judgment]:** a choice no rule made.
- **[Forced]:** a result a rule imposed, not one I chose.

The single most important fact for the engine comes first. **Most of song 32's design was not invented for song 32.** It is song 29's design ("The Breath That Made the World", the writer's model: "an Easter solo in a similar vein") moved onto new words. Song 29's own findings had already been written up as v65 fixes:

| Fix | What it asks for |
|---|---|
| 67 | anchors |
| 89 | the seed |
| 90 | the instrument's answer |
| 91 | one note changed |
| 92 | editions |
| 93 | a coda that returns |
| 94 | the title test |

Song 32 applied all seven by hand. What was new in song 32 was reading which words of this lyric fill each place.

## 1. Finding the turn, the key word and the summit

### Where each came from

**The turn: asked at intake, chosen by the writer.** [Judgment: his]

- Question 3 of the intake asked, in so many words, what the last refrain comes to mean. I offered three readings:
  - (A) "do not hold on to me": she lets go and is sent.
  - (B) "the gardener was right": "I took him for the gardener, and he was".
  - (C) her name as a new creation.
- I recommended B. He chose B.
- So the turn was settled as a meaning before any lyric existed. The lyric was then written toward it: the last refrain's last line is the only place the title line gets its extra three words.

**The harmonic arc: asked at intake.** [Judgment: mine to propose, his to choose]

- Question 5 offered three arcs:
  - (A) minor while she weeps, turning to major on the word "Mary";
  - (B) major throughout, with one borrowed chord under the name;
  - (C) minor until "and he was".
- I recommended A, because the gospel's own image is "while it was still dark" turning to morning. The name is the moment she recognises him, so the name is the sunrise. He chose A.
- Note the difference: **the turn of meaning (the last line) and the turn of mode (the name) are in different places.** The mode turns at recognition. The meaning completes eight lines later. The engine should keep them as two entries.

**The key word (the name): given by the story, protected by the writer.** [Judgment, then rule]

- John 20:16 turns on one word. The writer's own phrases were "i took him for the gardener", "and he was", "rabboni" and "mary" (`WRITER_PHRASES`).
- Song 29 had already set the pattern: the bridge's last line designed, the key word as an anchor, the band silent around it (fix 67). Song 32's name took exactly that place, the last line of the bridge ("The Name").

**The summit: "earth".** [Judgment, in song 29's slot]

- The summit's place was song 29's: one top note in the whole song, in the last refrain, on line 3. Song 29 put it on WORLD (B♭5); song 32 put it on EARTH (A5). I chose the word.
- **Reconstruction:** "his hands in the earth again" is where the turn's meaning becomes physical. A gardener's hands in soil is the burial reversed, which is how the writer's draft-3 note was logged. It is also the line where "and he was" is earned. The summit belongs on the word that carries the meaning in the body, not on the title.

**Where she doesn't know: "gone".** [Judgment, in song 29's slot]

- Song 29's refrain ended on a half cadence (RESTS on A♭4 over A♭). Song 32's refrain ends "just tell me where he's gone", and GONE sits on A4 over A, the dominant. She doesn't know where he is, so the line stops on the chord that asks.

**The time of day: "dawn".** [Judgment]

- DAWN is aimed at A4 on the downbeat of the line's second bar, over F.
- A correction to `PLAN_design_layer.md`: A over F is the *third* of the F chord. A is the fifth *of the key* (D minor). The design wanted the key's fifth, a bright, unresolved degree, under the relative major's chord: light without arrival.

### The questions I asked of the words

The files show these questions being answered. The order is mine.

1. What is the one moment? (intake 1)
2. Who speaks, and to whom? (intake 2)
3. What does the last refrain come to mean that the first one didn't? This gives the turn of meaning. (intake 3)
4. At which word does the world change for the singer? This gives the turn of mode and the anchor. (intake 5)
5. Where does the meaning become something a body does? This gives the summit's word.
6. Where does the singer not know? This gives the half cadence.
7. What time of day is it, and what does the light do? This gives the aimed note on DAWN.
8. Which words did the writer give as his own? These are protected and set plainly, never sung over.

Then, for every answer, a second question: **which place in the model song does this word take?** The places were the refrain's first line, the refrain's last line, the bridge's last line and the last refrain's third line. The words were judgment. The places were a template.

## 2. The title cell: i F4 | TOOK A4 him G4 for A4 the C5 | GAR-den-er D5 D5 D5

### What the files hold

The rhythm is in eighths, in 6/8, over Dm | B♭:

- "i": a one-eighth pickup;
- TOOK: a quarter on the downbeat;
- "him": an eighth;
- "for": a quarter on the second beat;
- "the": an eighth;
- GAR: the next downbeat;
- "-den-er": two eighths, both on D5. **[Rule: 21.7a, the feminine tail repeats its stress's pitch]**

The cell's two forms are designed in `melody_p32.py` as data:

- `TITLE_CELL` is the minor form.
- The major form maps F→F♯, C→C♯ and B♭→B. **[Rule, by hand: finding 99, no modal map in the refit]**
- In degrees from the first note it is [0, 2, 1, 2, 4, 5, 5, 5]: a climb by step and a third, peaking and held.

### What I tried and rejected

There is no record. Only the kept cell survives. If I tried others that day, they weren't saved, and I won't invent a list. What I can give is what the cell has to satisfy, read from the files, and which obvious alternatives those requirements rule out. That part is reconstruction.

### What it had to satisfy

1. **The title's stressed word on the refrain's top note.** [Rule: fix 94's title test]
   - The refrain's cap was D5 (74). GAR is D5, the first time the song reaches it.
   - That rules out any cell that peaks before the title word, or on "took".
2. **Climb, don't leap, to the peak.** [Judgment]
   - The verses live in D4 to B♭4, which is the dark. The refrain starts on F4, inside that world, and climbs out of it in the space of six syllables.
   - The engine's first reading (E E D E C5 | D5) reaches the peak by a leap of a sixth. That is what this cell avoids. A step-and-third climb sounds like reaching. A leap sounds like arriving, and she hasn't arrived: she's mistaken.
3. **The first four notes must work alone.** [Rule, by hand: fix 89, the seed]
   - F A G A is the part the verses borrow. Each verse's first line sings F A G A and then turns down (G B♭ A F) where the title climbs.
   - So the opening had to be a complete gesture made of the D minor chord's tones (F, A) with one neighbour note (G). That is why there's a neighbour figure, A–G–A, rather than a straight scale.
4. **Six syllables, two stresses, a lilt.** [Judgment, within the stress rules]
   - TOOK and GAR sit on two consecutive downbeats. The second beat takes "for", a weak word held a quarter.
   - That is the 6/8 rock of the walk-in-the-garden tempo the writer chose ("a walking pace in the garden at dawn").
   - A rule to state: in 6/8, a line with two stresses puts them on consecutive downbeats, and the middle beat may hold a weak word.
5. **The cell must survive the mode change.** [Judgment]
   - In D major the same shape reads F♯ A G A C♯ D: degrees 3–5–4–5–7–8, ending on the tonic note.
   - The same climb that is a question in minor becomes a homecoming in major.
6. **The peak note stays off the tonic chord until the last word.** [Visible in the files; I can't confirm I intended it, so take it as a candidate rule]
   - GAR's D5 sounds over B♭ in refrains 1 and 2, and over G in refrain 3 (`REF`, `LASTC`).
   - The only time D5 sounds over D is "and he WAS", the song's last sung note.
   - The cell never resolves until the line that resolves the turn.

### Obvious cells these requirements rule out (reconstruction)

- **Starting on the tonic D4:** an octave's climb in six syllables. That is too much reach for the low verse world, and the tune would sound like an answer.
- **Starting on A4:** only a fourth to D5, so no climb at all.
- **Ending the cell on A:** fails the title test.
- **A straight scale F G A B♭ C D:** no gesture the verses could borrow and turn away from.

## 3. Choosing between candidate tunes

### The search [Rule]

Only the designed lines were fixed. The rest was searched:

- refrain 1, lines 2 to 4;
- verses 1 to 3, lines 2 to 4;
- the Name, lines 1 to 3;
- refrain 3, line 4.

The search built 500 tunes from 1,007 attempts, and 348 survived `evaluate`. The pick was the top of the composite:

- 0.25 realness;
- 0.15 each for spectral, CMP, fit and surprise;
- 0.10 memory horizon;
- a 0.05 constant.

`evaluate` also carried song 32's own design checks, each written as a death:

- A5 once, and only on EARTH;
- no F♯ in the voice before MARY;
- verse 4 reaches E5;
- each section inside its cap, with the two designed exceptions (F♯5 on MARY, A5 on EARTH).

**Those design checks are the part of `evaluate` the engine should keep for every designed song.**

### What made one tune better than another

The composite chose 0313b36ca953. Then I printed every line (`look_p32.py`) and changed two. Each edit came from seeing something, which was judgment. Each was then made rule-shaped: chosen among the variants that still pass `evaluate`, by the composite. `finalize_p32.py` records both.

**Edit 1: a line that sits still under a designed title is wrong.**

- The search's refrain line 4 was G4 G4 G4 A4 G4 A4, flat.
- It became G4 | A4 C5 D5 A4 | A4: "just TELL me WHERE he's gone".
- WHERE, the question word and newly stressed, climbs to the title's own D5, then falls to GONE on A4.
- Rules:
  - (a) In a refrain under a designed title, at least one walked line reaches within a step of the title's top. Finding 102: the walked lines centred G4 to B♭4 and sagged.
  - (b) A stressed question word may take the line's peak.
  - (c) No line holds one pitch for more than three notes. The search's line passed this test and was still wrong, so the stricter reading is: no line whose pitches stay within a tone.

**Edit 2: a line's last stress goes on a beat, even if it means taking an eighth from the next line.**

- TREES moved one eighth later, onto the second beat of bar 48. The Name's pickup "he" shortened to an eighth to make room.
- Rule: the song-25 rule ("a line's last stressed syllable lands on a beat") outranks the next line's pickup length. [Rule, applied after the search because the search had preferred it, not required it]

### Rules the search already enforced, worth keeping

- The line before the refrain's midpoint stays open: no tonic at the end of line 2.
- A repeated cell keeps its opening's direction with new pitches (v63/v64).
- No leap over a fifth; no tritone.
- No unstressed syllable on a line's peak unless it is designed. THROUGH is the logged exception.

### What I didn't do, and the engine shouldn't think I did

I didn't weigh candidates by how well they served the design. The design was in the fixed cells and the deaths. Among the survivors, the old composite chose. The design layer's open question, judging builds by the design, wasn't answered by song 32. It was dodged by designing the important lines outright.

## 4. Setting "Mary" and the silences

### The bridge's line 3: "And then he only said my name." (bars 53–54) [Judgment, in song 29's slot]

- NAME is aimed at A4 and walked to land on the line's second bar (eighth 6 or 9).
- The second bar is `TACET`: the whole band is silent (N.C.) and the voice is alone on "name". The build asserts that nothing sounds in that bar.
- The silence comes *before* the name, under the word "name". The listener hears the room empty just before he speaks.

### The bridge's line 4: "Mary. And I said, Rabboni." (bars 55–58, four bars where every other line has two) [Judgment]

| Eighth | What happens |
|---|---|
| 0 | MA on F♯5, four eighths, held into the second beat. It is the first F♯ in the song and the first note of D major. |
| 4 | "-ry" on F♯5, one eighth, off the beat. |
| 5–12 | Silence for the voice: the rest of bar 55, all of bar 56 and bar 57's first eighth. |
| 13, 14 | "and", "I": eighths on B4. |
| 15 | SAID on D5, the second beat of bar 57. |
| 17 | "rab-": an eighth pickup on A4. |
| 18–19 | BO on E5, the downbeat of bar 58, a quarter, over A. |
| 20 | "-ni" on E5. |

What was chosen and what wasn't:

- **Both syllables of "Mary" on one pitch.** [Forced, rule 21.7a] Finding 105 says what I'd do now: a designed anchor should be able to exempt itself, so "Ma-ry" falls like a spoken call (a third, as song 29's "Ab-ba" did).
- **"and" on B4.** [Forced: finding 100] The leap rule read across the rest and killed every lower answer to F♯5. B4 is the rule's choice, not mine.
- **The silence after "Mary".** [Judgment] She hears her name and can't answer at once. The band holds one soft D major chord a bar, with no figure, and the strings add A4, so the room isn't empty: it's full and still. The silence after the name is the voice's only.
- **RABBONI's stress on a downbeat over A.** [Judgment] It is the dominant, not the tonic. She has recognised him, but the song isn't over.

### The last refrain's line 5: "I took him for the gardener, and he was." (bars 75–78, four bars) [Judgment, in song 29's slot]

- The cell in major fills bar 75 and the first half of bar 76.
- The voice then rests seven eighths.
- Bar 77 is held by the strings alone on A, with the voice and piano silent. Revision 2 made it strictly the strings: the writer chose A after another reviewer caught a stray low piano A.
- "and he" falls on the last two eighths of bar 77, and WAS lands on bar 78's downbeat: D5 over D, held five eighths, closed.
- The idea: the title line, then a held breath on the dominant, then the three words that change its meaning, on the only tonic resolution of the cell's peak in the song.

### Rules from these lines

- A designed anchor line may take twice the normal length (four bars where the rest have two), so its silence fits inside the line.
- The silence is placed by meaning:
  - *before* a word that must be heard alone (the band out, under "name");
  - *after* a word that must sink in (the voice out, the band held, after "Mary" and after "gardener").
- Silence for the band and silence for the voice are separate entries.

## 5. The piano, cello and strings: their jobs, and how they stayed off the voice

The ensemble was song 29's (piano, cello, strings), chosen at intake. The jobs follow the meaning section by section. The jobs were judgment, and three of them were v65 fixes applied by hand.

### The piano: walks, and stays out of the tune's rhythm [Judgment]

- The left hand rocks in eighths: root, fifth, tenth | octave, tenth, fifth.
- Verse 1 is bare: only the root and fifth, in dotted quarters. That is the dark, before anything moves.
- From refrain 1, the right hand plays one chord per bar, struck on the downbeat and held. In verse 4 and the last refrain it strikes both beats, voiced from F♯4.
- Under MARY there is no figure, just one held chord a bar.
- Bar 77 is silent.
- In the coda the right hand alone states the title cell in major, refrain 3's own notes (fix 93), then the open D chord with an added E and A4 on top, left to ring. The build asserts that the coda's first note comes after the voice's last.

### The cello: Mary's second voice

- From verse 2 it holds the bar's root.
- In verses 2 and 3 it **answers** each line (fix 90, by hand): the line's last three notes an octave below, in eighths. It starts one eighth after the singer's last note begins and stops by the next line's downbeat.
- Only 4 of 9 lines had room (finding 101). The seed lines end late, and verse 3's lines run long.
- In the **interlude** (bars 37–40), with the voice silent, it sings the refrain's first two lines an octave below, with **one note changed** (fix 91, by hand): DAWN's A3 rises to C♯4 over A.
  - C♯ is the leading tone. It belongs to D minor's harmony as well as D major, so it doesn't break "nothing of D major before Mary".
  - **Reconstruction:** it is the first lean toward the light, given to an instrument, a whole section before the voice turns.

### The strings: pad and swell

- They play under the refrains, swell through the interlude's last two bars, build through the Name's first two lines (velocity rising per bar), and are full from verse 4.
- At MARY they add an A4. They are the one part left sounding in bar 77.

### Loudness by section [Judgment]

| Section | Level |
|---|---|
| Verse 1 | 44 |
| Refrain 1 | 56 |
| Verse 2 | 52 |
| Refrain 2 | 62 |
| Interlude | 52 |
| Verse 3 | 56 |
| The Name | 52, rising 2 a bar |
| MARY | +6 |
| Verse 4 | 72 |
| Last refrain | 82 |
| Coda | 48 |

The test report's energy reading confirmed each refrain above its verse and the last refrain as the top.

### Keeping off the voice

Mostly by **time**, partly by **register**, and not fully. Plainly:

- **Cello: by register and by time.** It sits an octave below the voice. Its answers start only after the singer's last note and stop before the next line. Its interlude restatement plays while the voice is silent. This part is clean.
- **Piano: by time, not by register.** The right hand's chords are voiced from D4 (F♯4 later), the same register as the refrains' tune (F4 to D5). With the A chord (E4 A4 C♯5), the piano's top note sits above the voice whenever she sings F4 or G4.
  - What kept it off the voice is that the chords are struck once and held, never moving with the tune, and played softer than the section's level.
  - That is a judgment that works for held chords and would fail for anything melodic.
- **Strings: by register, mostly.** The pad's three notes stay at A3 to G4, under the refrain tune.
  - But in the last refrain the build adds a top note voiced from D5 (D5 or E5). That sits above the voice while the cell starts on F♯4 and A4.
  - I don't find that checked anywhere. Treat it as unverified, not as design.
- **Nothing measured this.** Song 32 predates the perception checks (749.21: the accompaniment above the sung tune at most 2% of the time). The engine should run that check on the parts it ports from song 32, not assume song 32 passed it.

## 6. What the engine must know that isn't in `melody_p32.py` or `build_p32.py`

1. **The design is a template plus a reading.** The places come from song 29:
   - the title cell on the refrain's first line;
   - the half cadence on the refrain's last line;
   - the anchor on the bridge's last line, with silence;
   - the summit on the last refrain's third line;
   - a closing line twice the length, with a held breath before its last words;
   - the coda returning to the cell.

   The words that fill them come from questions 1 to 8 in section 1. The design file can carry the places as defaults and ask only the questions.
2. **Seven of the "designed events" were v65 fixes** (67 and 89 to 94) that the engine had no fields for. That list is the design layer's minimum field set.
3. **The turn has two parts:** the mode turns at recognition ("Mary"); the meaning completes at the last line ("and he was"). Give them separate entries.
4. **Caps rise in a staircase, and only after the turn:**

   | Section | Range |
   |---|---|
   | Verses | D4 to B♭4 |
   | Refrains | up to D5 |
   | The Name | up to E5, plus the one F♯5 |
   | Verse 4 | up to F♯5 |
   | Last refrain | up to G5, plus the one A5 |

   The verses' search centres sat low on purpose ("the verses low: the dark"). This is in `CAP` and the centres, but the reason isn't: register is the song's light.
5. **The cell's peak avoids the tonic chord until the last word.** This is a candidate rule, not confirmed as intended (section 2, point 6).
6. **Hand edits and revisions happened after the search,** in `finalize_p32.py` and `revise_p32.py`, not in the melody script:
   - two edits (section 3);
   - revision 1: verse 3 line 2's new words took the old notes syllable for syllable;
   - revision 2: the piano was cut from bar 77.

   The frozen pick (`melody_final.pkl`) was never committed. That is why 18 of the 33 lines can't be read back today (`song32_notes.json`).
7. **The stress port matters to the tune:** RAB-BO-ni with the stress on BO; line-final WHERE, OWN and WAS stressed; in-STEAD, it-SELF and SOME-one; a wh-word after its object pronoun stressed. This is finding 95, in `phrasestress48.py` and the song's pass. Without it, Edit 1 has no stressed WHERE to climb to, and "Rabboni" lands wrong (the 749.287 reading put its stress on "rab").
8. **Verse 4 was designed outright because the search couldn't set it** (finding 97). Its ten-syllable first line had no pickup after RABBONI, and the search couldn't keep the climb. That is an engine failure worked around, not a design choice. The engine should be able to write verse 4 from a climb entry ("EVE on D5, MADE and CALLED on E5, AN- on F♯5, NAME on C♯5 over A").
9. **Some events were forced by rules and shouldn't be copied as intent:**
   - both syllables of "Mary" on F♯5 (21.7a);
   - "and" on B4 after the silence (the leap rule read across a rest);
   - the cello's missing answers (the window was too tight).

   Findings 100, 101 and 105 say what I'd change.
10. **Calibration was read in F, the relative major** (`TCAL = 5`), as song 28 read C minor in E♭. A minor-key song judged against major-key pop statistics needs this, or the minor verses read as wrong.
11. **The writer's ear overruled the rules twice:**
    - "the stone between them clean" passed every lyric test and confused listeners (finding 107);
    - bar 77's prose didn't match the notes (finding 108).

    A design the engine honours can still be wrong. The writer's approval of the design file, before any music, is the check that matters.

## Judgment and rule, in one table

| Event | What made it |
|---|---|
| Ensemble, 6/8, tempo, form shape | Intake, his choices; the form was song 29's |
| The turn (meaning) | Intake 3, his choice of my three readings |
| The mode turn on "Mary" | Intake 5, his choice of my three arcs |
| Summit on EARTH, half cadence on GONE, aimed DAWN | My reading, in song 29's places |
| The title cell's shape | My judgment, inside fix 94 (title on top), fix 89 (seed) and rule 21.7a (tail) |
| The seed on verses 1–3 | Fix 89, by hand |
| The anchors and their silences | Fix 67, by hand; placing them by meaning was judgment |
| The search's lines and the pick | Rule (the search and the composite) |
| The two edits | Judgment, chosen among passing variants by the composite |
| "Ma-ry" on one pitch; "and" on B4 | Forced by rules |
| Verse 4 designed outright | A workaround (finding 97) |
| Piano, cello and string jobs | Judgment; the answers, the changed note and the coda's return were fixes 90, 91 and 93, by hand |
| Keeping parts off the voice | Judgment, by time more than register; never measured |
| Dynamics and tempo by section | Judgment |
