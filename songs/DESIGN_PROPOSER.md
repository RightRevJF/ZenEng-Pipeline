# The design proposer: how a design is drafted from a lyric

Songwriting session, 29 Nov 2026, at the maintainer's 13:10 ask. It is built from research vector D3 (`reports/research_vectors/32_D3_reading_the_turn_from_the_words.md` on research-vectors, questions A1 to C7) and section 1 of song 32's writer's account (`studies/production/song32/HOW_SONG_32_WAS_MADE.md`, its eight questions and its rule "which place does this word take").

**What it makes:** a `design.json` in the form of `songs/DESIGN_FORM.md`, drafted by the songwriting session, checked by the maintainer, and approved by the writer before any music, as a lyric is. The answers go in the design's `reading` section, so a second reader can answer the same questions and the agreement can be read (RV32.6).

**What it never does:** name notes (designed lines (a)), put the turn on the last line by default (RV32.4), or treat "but" alone as a turn (RV32.3).

## Part 1: the fixed questions, asked of every lyric, in this order

### I. The meaning (song 32's eight, in the writer's account)

| # | Question | Gives |
|---|---|---|
| M1 | What is the one moment? | `what_it_means.story` |
| M2 | Who speaks, and to whom? Does that change? (D3 A4) | `voice`; a person shift is a turn cue |
| M3 | What does the last return (or last verse) come to mean that the first did not? | the **turn of meaning**: `what_it_means.turn` |
| M4 | At which word does the world change for the singer? | the **turn of mode** (`key.turns[]`) and the **anchor** (an `aimed` word, often with a `silence`) |
| M5 | Where does the meaning become something a body does? | the **summit's** word (`summit`) |
| M6 | Where does the singer not know? | a **half cadence** (`aimed`, over the dominant) |
| M7 | What time of day is it, and what does the light do? | an aimed **light** word, often on the key's fifth over a non-tonic chord |
| M8 | Which words are the writer's own? | protected words (`stress[]` where the lexicon is wrong; never melismatic) |

### II. The lines (D3's A, B and C, answered for every line)

These are A1 to A9 (the turn), B1 to B5 (the key word in a line) and C1 to C7 (the high point and the close), as research vector D3 words them. Each answer is recorded.

## Part 2: the procedure (D3's, with song 32's two-turn rule)

1. **Turn of meaning.** Rank the lines by A1 (the change from their neighbours in feeling, subject and tense). Add a vote for each "yes" to A2, A3, A5, A6, A7 and A8, and half a vote for A4 and A9. The top line is the turn; ties go to A9's position. Never the last line by default.
2. **Turn of mode** is a separate entry (song 32: the mode turned at the name, and the meaning completed eight lines later). It goes on M4's word. A song need not have one; a key lift can stand in its place (below).
3. **Key words** by B3 (in a negative line), then B1 checked against B2, then B5 (a concrete noun or name) where they disagree.
4. **Summit** by C3 (last stanza or last return, near its end) unless the turn is a recognition (A7) or an answer (A6). C4 breaks ties, and C7 must hold (the key word's stress on the peak). One summit, once (749.286). The summit's pitch is given only to keep it inside the voice.
5. **Close** by C6: lines after the summit that sum up, return to the opening or speak of an ending are the coda. They are set lower and home (`aimed` on the tonic).
6. **Title cell.** The title line (or, with no sung title, the first line of the first verse) gets a `contour`:
   - `climb` when the singer reaches (song 32), `arch` when the line states, `fall` when it lets go;
   - its `peak_word` is the title's stressed word (fix 94's title test).
   - Returns: every repeat of the title line, and the last return in the new mode or key if there is a turn.
   - Seeds: the first line of each verse, `keep_first` 3 or 4, then turning away.
7. **Silences** by D4 (research vector 33): the band silent under the anchor word (voice alone), at most one bar; a voice silence inside a line only at a grammatical boundary; total silence at most once, after the summit.
8. **A key lift** only where a turn of meaning needs it and the arrangement grows into it. The summit's pitch plus the lift must stay at or under the voice's top (RV13.2), and the new key must hold at least 15 to 20 seconds before the last cadence (RV13.8).
9. **Players:**
   - Take the writer-approved arrangement plan (`arrange.plan()`'s words, approved), else the proposed one.
   - Translate each "player, way of playing, sections" into a job from the fixed list by the table below.
   - Name any way of playing with no job yet under `unbuilt_jobs`, not as a guess.
10. **Harmony**: "harmony voice on the title line / every line" becomes `harmony[]`: `line` (high) with the words, `ooh` (low) for a crowd or choir held under.
11. **Tempo and loud and soft** (research vector D6): one level a section, about four levels in all; a final slowing only at the end; a broadening (0.8 to 0.9) only before a summit, if any.
12. **Write every answer and vote into `reading`.**
    - **Each line's kind** into `reading.lines[]`: narration (tells what happened), report (what was said or seen), reflection (what it means to the singer), title (carries the title or the refrain kernel), turn (the line Part 2 step 1 found). *Reason:* a narration line can sit narrow and low and stay clear; a title, reflection or turn line needs a turn of its own to be heard as one (research vector G2, taken by the maintainer at 14:27).

## Part 3: the departures (added 29 Nov at the maintainer's 14:16 item 4; Window 19.9's terms, `songs/DESIGN_FORM.md` `departures`)

Done after Part 2, because Part 2 finds where the song means something and Part 3 prices it.

13. **Type and budget.** Read the song type from intake (Table A; Protocol 0b). Copy the total and per-moment ceiling from 19.9 s3, the schema discount from 19.10, and for a hybrid the lower ceiling (fix 5.7). *Reason:* the type decides how much surprise its listener can take: a contemplative song needs a stable pattern, a narrative needs sustained complexity.
14. **Price every entry from Part 2.** Each key turn, silence, summit, aimed unstable degree, displaced hook and density change is looked up in the tables:
    - harmonic: 19.5 (1159 to 1169);
    - melodic: 19.6 and 19.9 s2;
    - rhythmic: 19.7 (the type's hook placement default costs 0);
    - arrangement and dynamics: 19.8.

    Each priced entry becomes a `chosen[]` row naming its table row, its discount and its reason (from the M and A to C answers that put it there). An entry that costs 0 is not listed.
15. **Check the Tradeoff Rule at each priced moment.** Sum the DU at every position where entries coincide. Over the per-moment ceiling, move one of the entries (or ask the writer which goes). *Reason:* two departures at once mask each other (19.9 s4 Part 2).
16. **Name the hook moment** (the title cell's peak or the turn) and check it is the moment nearest the ceiling. If another moment spends more, say so to the writer: either it is the real hook, or it spends too much.
17. **Offer the profile departures** (fix 80). Show the writer the corpus profile's bands for the song's class and offer two or three features to push outside, each priced against the total and with what it would do for this lyric. The writer picks; the proposer never picks for him.
18. **Offer grid breaks** from Window 37's menu where a line's sense asks for it (a hook that should ring a bar longer; a bridge that should hand over early; a line that needs an extra bar). Each is 1 DU and is offered, never assumed.
19. **A plant** (11.21) only where a departure from step 14 can be seeded earlier: the colour (the turn's chord heard once, quietly, at a verse's turn bar), a motif, or an offer.
20. **Sum.** The `chosen`, `profile_departures` (as the spec prices them) and `grid_breaks` sum at or under the total. A design that spends far under it is shown to the writer as having no payload yet (19.9 s4's practical test). The `spent` block is left to the engine.

### What the proposer never does in Part 3
- Price by feel. Every price names its table row.
- Add a departure for distinctness alone. A departure has a reason in the words, or it is not in the design.
- Choose the profile departures. Those are the writer's at intake.

### Arrangement words to jobs

| Plan says | Job, options |
|---|---|
| guitar fingerpicked | `figure` steps root, fifth, tenth, octave, tenth, fifth; step_len 1 (eighths) |
| guitar strummed / electric held chords | `chord_on_beats` beats on the metre's beats, `hold` false |
| a driving figure | `figure` with step_len 1 and the octave on the beat |
| piano chords, one to a bar / at the bar's start | `chord_on_beats` beats [0], `hold` true |
| piano moving eighths | `figure` (both hands' chord steps), step_len 1 |
| bass roots on the beat | `root_held` |
| fiddle or strings long notes | `pad` (strings: n 3; a solo line: n 1, under the voice) |
| fiddle answers at the line ends | `answer` n 2 to 3, displace +12 or −12 |
| harmony voice | `harmony[]` |
| bass walk-ups, drums, brushes, cross-stick, fills | **no job yet**: listed in `unbuilt_jobs` |
