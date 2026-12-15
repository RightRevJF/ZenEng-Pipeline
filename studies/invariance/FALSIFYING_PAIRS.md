# The pairs that would show I4 to I8 false (test songs, 14 Dec 2026, written before P1 is read)

**Mantra: engine checked** (the four pages as they stand: I4 and I5 as mended at 18:44, I6 at 19:17, I7 as mended at 20:22 and corrected while writing this file; I8's rows added at its posting); **goal** (know from the notes alone that music works, and an engine that writes great music by it); **mathematics first** (made-up notes only: `falsifying_pairs.py`, output in `falsifying_pairs_output.txt`). Under ORDER_never_idle, queue item 4, at the maintainer's 20:42 ask.

Each row is a choice of the kind P1 records: two settings, one kept. The law names the side it calls better, by the reading shown. **If the writer's real choices of a row's kind go the other way in most of P1's pairs of that kind, the law is false.** No P1 record has been read.

| pair | the choice | the law's side (reading) | the other side (reading) | by |
|---|---|---|---|---|
| I4-a | the setup before the title's return: as before its first arrival, or new | as before (lead 12 beats) | new (0) | lead in beats, higher |
| I4-b | the setup also used once before another line, or kept for the title alone | kept for the title (12) | also used elsewhere (2) | lead in beats, higher |
| I4-c | a longer setup returned verbatim, or a shorter one | longer (16) | shorter (12) | lead in beats, higher |
| I5-a | same words, the same notes: F♯ and C swapped between a costly verb and the next "the" (Σ T held, 1.589) | F♯ on "the" (CO 1.169) | F♯ on the verb (2.978) | CO, lower (15 Dec) |
| I5-b | same words; the out-of-key note on the costly verb, or brought into the key | reported apart: colour added, the main effect (15 Dec) | | not counted |
| I5-c | same notes; the words a subject- or an object-extracted clause | subject-extracted (AVOID −0.559) | object-extracted (−0.568) | AVOID, higher |
| I6-a | the same notes, lines drawn at the tune's seams or one note across them | at the seams (ALIGN 1.0) | across (0.255) | ALIGN, higher |
| I6-b | each line ends on its own note, or reaches for the next line's first note before the break | its own (1.0) | reaching (0.681) | ALIGN, higher |
| I7-a | the same rhythm on the beat, or pushed an eighth early throughout | on the beat (CE 0.0) | pushed (0.5) | CE at the beat, eighth unit, lower (15 Dec) |
| I7-b | a straight line, or the same with two anticipations | straight (0.0) | anticipations (0.312) | CE, lower (15 Dec) |
| I7-c | a straight line, or the tresillo (3+3+2) each bar | straight (0.0) | tresillo (0.5) | CE, lower (15 Dec) |
| I8-a | ABAB rhymes, then a closing line (left out): the third line's cadence like the first line's, or like the second's | like the first (RHYME_FIT 1.0) | like the second (−0.5 since the 10:39 mend; 0.0 before) | RHYME_FIT, higher |
| I8-b | the same A B A B cadences, then a closing line (left out): the third line's last word rhymes with the first, or does not | rhymes (1.0) | does not: **no reading** since 15 Dec 10:39 (its one rhyme pair holds a group close) | judges nothing |

## What the rows say before any reading
- **I7-c is the decisive row against the named alternative.** Witek et al.'s inverted U predicts the writer keeps moderate syncopation (the tresillo) over a straight line; I7 predicts the straight line. Where P1 holds such a choice, it tells the two apart.
- **I4-c separates the count from the share.** A share would rank the two near equal; the count ranks the longer setup. (Re-read in beats at the 22:31 self-check: lead in notes confounded with syllable count.)
- **I5-c is weak by construction:** two clauses on the same notes move AVOID by 0.009. Same-notes, different-words pairs will rarely decide I5; same-words pairs (I5-a, I5-b) carry it.
- **I6-b is the commonest kind a writer meets:** a line's last note chosen to lead into the next line, against one that closes on itself.
- Writing this file caught one more fault in I7: the bar was allowed as a clock level, which read any line with its onsets on downbeats as CE 0 (the anticipations row read 0.0). The bar is no longer a level; the page says so.


**15 Dec, early hours:** rows re-read after judging research's 02:17 checks and the mends to I5, I7 and I8 (`falsifying_pairs_output.txt` is current).

**15 Dec, 09:35:** the I7 rows are withdrawn with I7 (its page, 15 Dec). They stay in the table for the record and judge nothing.
