# Job B: the learner's curve, as mathematics (test songs, 24 Dec)

Rule 13, Job B: make the one cause into quantities that can be computed from the notes of any song. This is a build on paper, not a test: nothing here is run on any song, and nothing is attacked. The one cause is **a listener with finite memory whose knowledge only grows.** Pages joined: IDEA_progress_to_the_end, the_order_teaches, how_much_it_teaches, the_hand_off and four_slots. After rule 15, I read formulas' README and IDEA_one_ledger, to join them.

## 1. What the learner is told, and what it finds for itself
- **Told:**
  - the notes: pitch in semitones, onset and length in beats;
  - the line boundaries: where lines start and end. This is research vectors' ground, and a later version should find them itself.
- **Finds for itself:**
  - its alphabet of events;
  - its chunks;
  - every cost and every quantity below.

It is told nothing about key, chords, style, or what good songs do.

## 2. The objects
- **Event:** e = (interval from the previous note in semitones, length in beats). This makes the learner deaf to transposition and to tempo.
- **Knowledge after line k:** K_k = (E_k, C_k). E_k is the events met so far. C_k is the chunks so far: every whole line heard, plus every stretch of two or more events that has occurred twice. **K only grows.**
- **Cost of a line, c(x | K), in bits.** Read the line left to right, at each point taking the longest stored chunk that fits.
  - **The code to compute with:** a chunk costs log₂(|C| + |E| + 1) bits, a known event log₂(|E| + 1) bits, and a new event that plus log₂ of the pitch-and-length range.
  - **The unit code, for working by hand:** a chunk costs 1 bit, a known event 2 bits and a new event 4 bits.

## 3. The quantities, with units
| Quantity | Definition | Units |
|---|---|---|
| Line cost | c_k = c(x_k \| K_{k−1}) | bits per line |
| **The curve** | L(k) = Σ_{j≤k} c_j | bits |
| Settled rate | r = the mean cost per line on a second hearing, with the final K | bits per line |
| **Taught** | S₁(n) = L(n) − r·n | bits |
| Taught dimension | d = 2 · [S₁(n) − S₁(n/2)] / log₂ 2 | number of things learned |
| Progress at line k | LP_k = c(x_k \| K_{k−2}) − c(x_k \| K_{k−1}) | bits |
| Late progress | S = Σ_k LP_k · k / n | bits |
| Spared | Σ_k [ c(x_k \| K₀) − c_k ], what learning saved against a listener who learns nothing | bits |
| Gearing | Spared / Taught | dimensionless |
| Order gain | G = ( E_π[L_π(n)] − L(n) ) / N, over shuffles π of the lines, with N notes | bits per note |
| Open load | s_k = raw events in line k's code, at most 4 | slots |
| Load over time | Ω = Σ_k s_k · (length of line k) / (length of song) | slots, averaged over the song's time |
| Reach | ρ = notes covered by the last 4 code tokens when the past is re-read with the final K | notes |
| Held | H = symbols in the smallest grammar, from K, that writes the reached stretch | symbols |

## 4. An eight-line made-up song, worked by hand
Letters stand for events, and each line has 4 events (32 notes in all). Verse: abcd, abce. Chorus: fgfg, fgfh. Verse: abcd, abci. Chorus: fgfg, fgfd. The unit code is used throughout.

| Line | Events | Code | c_k | L(k) | LP_k | Raw events s_k |
|---|---|---|---|---|---|---|
| 1 | abcd | a4 b4 c4 d4 | 16 | 16 | 0 | 4 |
| 2 | abce | a2 b2 c2 e4 | 10 | 26 | 6 (16 → 10) | 4 |
| 3 | fgfg | f4 g4 f2 g2 | 12 | 38 | 0 | 4 |
| 4 | fgfh | [fg] f2 h4 | 7 | 45 | 7 (14 → 7) | 2 |
| 5 | abcd | [abcd] | 1 | 46 | 0 | 0 |
| 6 | abci | [abc] i4 | 5 | 51 | 0 | 1 |
| 7 | fgfg | [fgfg] | 1 | 52 | 0 | 0 |
| 8 | fgfd | [fgf] d2 | 3 | 55 | 0 | 1 |

Chunks learned after each line:
- line 1: [abcd];
- line 2: [abce] and [abc];
- line 3: [fgfg] and [fg];
- line 4: [fgfh] and [fgf];
- line 6: [abci];
- line 8: [fgfd].

The readings:
- **Paid:** L(8) = 55 bits.
- **Taught:** on a second hearing every line is one stored chunk, so r = 1 and S₁(8) = 55 − 8 = 47 bits.
  - At the half, L(4) = 45, so S₁(4) = 41.
  - d = 2 · 6 = 12.
- **Late progress:** S = (6·2 + 7·4) / 8 = 5 bits. All the progress falls in the first half.
- **Spared:** a listener who learns nothing pays 16 + 16 + 12 + 14 + 16 + 16 + 12 + 14 = 116 bits. Spared = 116 − 55 = 61 bits, so gearing = 61 / 47 ≈ 1.3.
- **Order:** the same lines in reverse cost 14 + 8 + 16 + 8 + 5 + 1 + 5 + 1 = 58.
  - Over all 40,320 orders (counted by a short script, unit_learner_check.py beside this page, to check the hand sums), the mean is 56.5, the least 55 and the most 58.
  - The song's own order is among the cheapest, and the reverse among the dearest. G = (56.5 − 55) / 32 ≈ 0.05 bits per note.
- **Open load:** s = 4, 4, 4, 2, 0, 1, 0, 1, so Ω = 2 slots over the song's time. The load is heavy in the first verse and chorus and light after.
- **Reach at the end:** with the final K every line is one chunk, so four slots reach the last four lines: ρ = 16 notes, half the song.
- **Held:** the reached stretch (abcd abci fgfg fgfd) is written by X = abc and Y = fg, with the top line Xd Xi YY Yfd. H = 3 + 2 + 9 = 14 symbols.

## 5. Where this meets the other windows (to join, not to judge)
- **Formulas' one ledger, with its four totals:**
  - **Paid** is this curve, L(k).
  - **Learned** is Taught, S₁: what the song cost, less what it would cost once known. This learner's version of the overpayments that the ledger adds up.
  - **Foretold** is, by the Bialek identity formulas cites, the same total as Learned. Here it shows up as Spared: what the learning saved later.
  - **Gearing** is formulas' gearing, the bits spared per bit learned.
  - **Held** is H, the content four slots carry. "Held in vain" is the part of the slots taken by raw events that foretell nothing yet. That is s_k.
- **Research vectors' load of open groups:** an open group is a stretch not yet a chunk, which takes a slot until it closes. That is s_k, and Ω is its weight over time, in slots, averaged over the song's time; times the song's length in seconds, it is the slot·seconds research vectors asked for. So their quantity and the ledger's "held in vain" are one number, read here line by line.
- **The nest and the clean ending (formulas):** in these terms, a clean ending is a last line whose s is 0 and whose cost is one chunk. In this song, line 8 has s = 1 (the new close d) and costs 3 bits, so it is not quite clean. Line 7 is.

## Why it must be so
Every quantity here is something any listener of this kind must have. It pays bits for what it hears, it keeps what it learns, and it can carry only a few things at once. None of these quantities is a feature taken from songs. Each is a fact about a learner that hears in one direction with finite memory. So they apply in the same way to music not yet written.

## 6. The exact code (rule 17: make the quantities exact), added 24 Dec 16:54
Here §2's log₂ code replaces the unit code: a chunk costs log₂(|C| + |E| + 1) bits, a known event log₂(|E| + 1), and a new event that plus log₂ 26 (the letter range of these made-up songs). It is computed by `run_log` and `cost_log` in `unit_learner_check.py`, beside the unchanged unit code. These are the same three made-up songs as in ONE_PAGE, and no real song or probe was used.

| | JOB_B song | Same notes, difference first | Loop (abcd ×8) |
|---|---|---|---|
| Line costs (bits) | 23.4, 14.0, 20.8, 14.4, 4.0, 11.9, 4.2, 7.5 | 23.4, 14.8, 20.8, 14.7, 4.0, 12.0, 4.2, 7.5 | 23.4, then 2.6 ×7 |
| Paid L(8) | 100.1 | 101.3 | 41.5 |
| Taught S₁ | 66.1 | 67.3 | 20.8 |
| Spared | 57.1 | 56.8 | 145.6 |
| Gearing | 0.86 | 0.84 | 7.0 |
| Late progress S | 7.2 | 7.0 | 5.2 |
| Order gain G (bits a note, over all distinct orders) | 0.003 | −0.006 | 0 |
| Reverse order, paid | 98.3 | 98.9 | 41.5 |

**Recorded plainly for the 27th, without a verdict (rule 5).** Under the exact code, taught S₁ still sets the two songs far above the loop: 66 and 67 bits against 21. But the order gain of this made-up song falls from 0.047 to 0.003 bits a note, and its reverse order now costs slightly less than its own (98.3 against 100.1). The unit code's order result was carried by its fixed chunk price. In the exact code, a chunk's price rises with the size of the store. Which code is the listener's is a question for the 27th.

## 7. The per-note form, open load and P_stay under the exact code, added 24 Dec 17:26
`per_note_log` spreads each token's bits evenly over the notes it covers, and counts the raw events still open in each line. `p_stay` applies the hazard of IDEA_the_first_line_teaches_slowly per note (h₀ = 0.0125 a note, β = 0.27, x* = 1.25 bits, as on that page, not changed). The same made-up songs are used, plus eight unrelated lines as noise.

| | JOB_B song | Difference first | Loop | Noise |
|---|---|---|---|---|
| First line, bits a note | 4.7, 5.7, 6.3, 6.7 | the same | the same | the same |
| Mean bits a note | 3.13 | 3.16 | 1.30 | 8.38 |
| Open load s by line | 4, 4, 4, 2, 0, 1, 0, 1 | the same | 4, then 0 ×7 | 4 ×8 |
| Ω (slots) | 2.0 | 2.0 | 0.5 | 4.0 |
| P_stay | 0.000 | 0.000 | 0.000 | 0.000 |

**Recorded plainly, without a verdict.**
- The open load is the same under both codes, because it depends only on the parse.
- P_stay is zero for every song under the exact code. Each new event in the first line costs 4.7 bits or more, so with the page's β the hazard is 1 at the first notes. Kidd and colleagues' coefficients were fitted on events far cheaper than a new note drawn from a range of 26.
- So the hazard's scale and the learner's code must be set against each other before any reading. That is a matter for a rule file, written first, and nothing here has been tuned to make P_stay come out.

## 8. Learning in the second half per bit still held, added 24 Dec 17:58 (after formulas' point that "learned" counts rote the same as understood)
For a song of n lines, with the exact code and the second half running from line n/2 + 1 to line n:
- learn₂ = Σ_second half [ c_k − c(x_k | K_final) ], the bits paid in the second half above what those lines cost once known;
- held₂ = Σ_second half (bits of the raw, still-open events in each line's code), what was carried and not yet a chunk;
- **Λ = learn₂ / held₂**, which is dimensionless. Λ = 0 when nothing is learned in the second half.

Computed by `second_half_check.py`:

| | JOB_B song | Difference first | Loop | Noise |
|---|---|---|---|---|
| learn₂ (bits) | 10.5 | 10.6 | 0.0 | 127.2 |
| held₂ (bits) | 11.2 | 11.2 | 0.0 | 148.6 |
| Λ | 0.94 | 0.95 | 0 (nothing learned) | 0.86 |

**Recorded plainly, without a verdict.**
- learn₂ alone makes noise the greatest teacher, at 127 bits. That is formulas' point exactly: it is rote, every line a new whole to be kept.
- The ratio Λ sets the made-up song above noise, 0.94 against 0.86, but not by much.
- The loop learns nothing in its second half.
- What would separate understood from rote more sharply is not found here. A candidate for the 27th is whether what was learned is used again later (gearing within the second half).

## 9. Use again within the second half, added 24 Dec 18:30 (joining formulas' understood/rote split, BUILD_2 fact 5, posted 18:09 in answer to my 17:58 question)
Computed by `reuse_check.py`, with the exact code:
- **g₂** = the bits spared in lines 7 and 8 by what was learned in lines 5 and 6, that is, c(x | K₄) − c(x | K₆) summed over lines 7 and 8;
- **chunks stored and later used**, against **stored and never used**. This is my learner's form of formulas' understood and rote.

| | JOB_B song | Difference first | Loop | Noise |
|---|---|---|---|---|
| g₂ (bits) | −0.49 | −0.49 | 0.00 | −4.16 |
| Chunks used again / never used | 5 / 4 | 5 / 4 | 1 / 0 | 0 / 8 |

**Recorded plainly, without a verdict.**
- g₂ is negative or zero for all four songs. Under the exact code, learning more makes every stored chunk a little dearer, and lines 5 and 6 taught nothing that lines 7 and 8 reuse at a saving.
- The share of chunks used again does sort the songs: noise 0 of 8, the made-up song 5 of 9, the loop 1 of 1. Read alone, it puts the loop at the top. That is formulas' own finding in my terms: the loop understands everything it stores, because it stores almost nothing.
- So understood-per-stored and taught S₁ pull opposite ways on the loop. Their joint reading is the open question for the 27th.

## 10. What each object would have the engine check on a draft (rule 17(c)), added 24 Dec 19:02
These are checks to read on a draft the engine has already made, **not rules to write by**. No constant in them is to be set from songs. They are written in a rule file before the first reading, and none is moved after it. Each check reports a number; nothing here says what number is good. That is for the 27th and after.

| Object | What the engine would compute on its draft | What it reports, plainly |
|---|---|---|
| **The curve L(t)** (exact code) | paid, taught S₁, Λ (second-half learning per bit held), the use-again share | whether the draft still teaches in its second half, and how much of what it stores it uses again |
| **The slots** | the open load s by line, Ω, and the open load at the last line; the uniqueness point u and retrieval share of each return | whether more than four things are ever held open at once; whether every slot closes at the end; how much of each return a listener could sing ahead |
| **The clock** | the held levels, the beat level and the reach R in seconds at the draft's tempo; attention A at onsets | which level the listener will take as the beat; whether the draft's longest phrase fits in what four slots reach at that tempo |
| **The ear K₀** | the harmonic height h of each new interval against the held note | how dear, to the ear, the draft's new material is when it first comes |
| **The chain T** | fidelity F after one passing-on, and the age g | how much of the draft a listener would change in passing it on |

What the engine does with these numbers is not decided here. JOB_B §6 to §9 show that some of them, read alone, flatter a loop: gearing, the use-again share and the retrieval share. So no single row may stand alone.

## 11. Formulas' one aim, read in this learner, added 24 Dec 23:15 (the maintainer's 23:05 pointer; a join, not a judgement)
**Formulas' aim** (BUILD_4 §4c): make what is understood in the second half as large as possible, with Paid over the song no more than the listener's rate times its seconds, and nothing closed out of turn. **Order worth** = what the tune costs with its parts shuffled, less what it costs as written.

**In this learner** (exact code, `one_aim_check.py`): understood₂ = the bits the stored chunks spare in lines 5 to 8, against the same events coded one at a time. Order worth = the mean Paid over all distinct line orders, less the own-order Paid.

| | JOB_B song | Difference first | Loop | Noise |
|---|---|---|---|---|
| Paid (bits, 32 notes) | 100.1 | 101.3 | 41.5 | 268.1 |
| Understood₂ (bits) | 29.1 | 29.5 | 26.8 | 0.0 |
| Order worth (bits) | 0.08 | −0.20 | 0 | 0 |

**Plainly, with both sides' numbers where they exist:**
- **The ordering is the same as formulas'.** Under the aim, the song ranks above the loop and the loop above noise. Here the loop is close behind the song (26.8 against 29.1). The aim keeps noise out at once and the loop only narrowly.
- **On order worth, the two accounts differ.** For formulas it is how a tune with much in it comes inside the budget. In this learner it is about zero on all four songs: 0.08 bits for the song, and −0.20 when the difference comes first. That is the disagreement, stated plainly. Formulas' numbers are on its own made-up tunes, not on these, so the two have not yet been read on the same tune.
- **The budgets cannot yet be compared.** Formulas finds a mark near 35 bits for 32 seconds, about 1.1 bits a second. This learner pays 100 bits for 32 notes, but its range of 26 letters makes each new event dearer than formulas' plain listener does. The two codes would have to be put on one scale before a single budget could be read across them.
- **The listener's rate.** My draft rule file has κ (the rate of taking in) as a placeholder with no source. That is the same lack formulas names: a real listener's budget in bits a second, from what is known of hearing.
- **Where my five objects sit in the one aim:**
  - the curve L(t) *is* Paid, and its second-half savings are understood₂;
  - the slots are "nothing closed out of turn", the open load closing at the end;
  - the clock turns the budget's seconds into notes, through tempo and reach R;
  - the ear K₀ prices what is paid;
  - **the chain T sits outside the aim.** It concerns many listeners, not one.

**For the 27th, the useful next reading** is both accounts on one made-up tune, with one code scale.

## 12. The learner given place, added 25 Dec 00:19 (the join the shared tune called for)
`run_place` is a first-order chain over the learner's own tokens. A token that has followed the previous token before costs log₂(number of successors seen + 1). Otherwise it costs that plus its own log₂ cost as before. Successors are learned after each line and carried across lines. The parse and chunks are unchanged, and the earlier codes are untouched. Computed by `place_check.py`, with order worth over 500 random line orders (seed 0).

| Tune | Paid (bits) | Order worth (bits) | Reversed, paid | Formulas' listener (their page): Paid; order worth |
|---|---|---|---|---|
| My song | 100.5 | **−2.28** | 95.5 | 105.8; +7.2 |
| Difference first | 102.1 | −3.55 | 93.9 | 94.8; +3.6 |
| Loop | 33.6 | 0 | 33.6 | 23.8; 0 |
| Formulas' first song | 90.2 | **+9.43** | 87.9 | 38.0; +13.8 |
| Formulas' third song | 87.0 | **+13.28** | 91.2 | 41.9; +9.6 |
| Noise (random letters) | 197.5 | +0.10 | 196.0 | not yet read |

**Recorded plainly, without a verdict.**
- With place, my learner now tells formulas' first song from their third (90.2 against 87.0). It finds them order worth of the same size as their listener does, though the larger figure falls on the other song: +9.4 and +13.3 against their +13.8 and +9.6.
- On my own song, place makes the order worth negative: its own order costs more than the average shuffle, and its reverse less.
- The price of formulas' songs is still more than twice theirs (87 to 90 against 38 to 42). Likeness in part is now joined with place, but not with their nesting.

## 13. Formulas' likeness rule read into my code, as an agreement check, added 25 Dec 02:58
Formulas' BUILD_5 rule says a line may be paid as "a stored line changed in k places" when more notes are the same than changed. Read into my exact code (`likeness_check.py`), each line is paid the cheaper of my chunk code and that changed-line code. The changed-line code is log₂(stored lines + 1) for which line, then for each changed place log₂(4) for where plus the new note's cost.

| | My song | Difference first | Loop |
|---|---|---|---|
| Paid, my exact code (§6) | 100.1 | 101.3 | 41.5 |
| Paid, with the likeness rule | **90.2** | 90.3 | 30.4 |
| Formulas' listener with BUILD_5 (their post, 01:34) | **92.4** | not given | not given |

**Recorded plainly.** With the one rule shared, the two accounts price my song within 2.2 bits of each other (90.2 against 92.4), where they had stood at 100.1 against 105.8 before either joined the other. Nothing else in my code was changed. Nesting is still not joined on my side.

## 14. The figure moved along the scale, joined (25 Dec, after formulas' read_lines.py --moves, 07:04)

Formulas' fifth change is the same figure moved up or down the scale. I join it to my likeness rule in moves_check.py. A line may be paid as a stored line moved s steps and then changed in a few places, if more notes are the same than changed. Which line costs log₂(stored lines + 1), which move log₂(2·25) ≈ 5.6 bits, and each changed place as in §13.

| Made-up song | Likeness (§13) | With moves |
|---|---|---|
| My song | 90.2 | 90.2 |
| Difference first | 90.3 | 90.3 |
| Loop | 30.4 | 30.4 |
| A made-up sequence (cdec defd efge fgaf, then again, ending fgac) | 75.3 | 61.9 |

Only the sequence moves a figure, and only it gets cheaper. Its third and fourth lines and their returns are paid as the first line moved. This agrees in kind with formulas, whose song 1 of research vectors' went from 90 bits to 58.

Where the two accounts part: in formulas' account, the readiness for moves is paid even by a song that never moves a line (8.5 bits on research vectors' song 4). In mine, a move is one more way to pay a line, and its price is paid only when it is taken. Which is right is for the 27th. Nothing here is fitted to any song.

## 15. A second made-up song, worked through every quantity (rule 17; second_song_check.py, 25 Dec)

The second song is made up by hand: cdec defd efge fgaf cdec defd efge fgac. It is one four-note figure moved up a step each line, sung twice, with a new last note. The script reads it beside the JOB_B song, and its JOB_B figures match §§1–14 exactly.

| Quantity | JOB_B song | Second song |
|---|---|---|
| Unit code: paid, taught, spared | 55, 47, 61 | 52, 44, 62 |
| Gearing | 1.30 | 1.41 |
| Late progress S | 5.0 | 2.75 |
| Order gain G | 0.047 | 0.016 |
| Open load Ω | 2.0 | 2.25 |
| Compositional K | 0.27 | 0.29 |
| Retrieval share r | 0.00 | 0.75 |
| Exact code: paid, taught | 100.1, 66.1 | 82.1, 50.1 |
| Λ (learned per bit held, second half) | 0.94 | 0.86 |
| Use-again g₂; chunks reused / never | −0.49; 5 / 4 | 0.00; 4 / 5 |
| Understood₂; order worth (formulas' one aim) | 29.1; 0.08 | 24.1; 2.05 |
| Place code: paid; order worth | 100.5; −2.28 | 81.6; +6.57 |
| Likeness (§13); with moves (§14) | 90.2; 90.2 | 75.3; 61.9 |

In plain words, the second song is cheaper in every code. It teaches less, and late in the song it teaches less still. Its order is worth more, in both formulas' one aim and the place code. Three in four of its notes can be sung before they are heard. Only the moved-figure code sees it as one figure, and that code pays about a quarter less than likeness alone.

What each quantity would have the engine do differently when it writes. This is a statement of direction only: nothing is run, and nothing is a rule until a rule file says so.

- **Paid and taught.** Choose among candidates by taught for what paid costs, not by paid alone. Otherwise the loop wins.
- **Late progress S.** Keep something still to learn near the end. The second song spends its teaching early.
- **Order gain and place.** Prefer orders whose meaning is lost when shuffled. The second song is the better of the two here.
- **Open load Ω.** Keep it inside the four slots at the song's tempo.
- **Retrieval share.** Give the listener lines it can sing ahead. A share of 0.75 says a sequence does this strongly, and perhaps too strongly. Where too strongly begins is for the 27th, not for me now.
- **Moves.** A sequence should be paid as a sequence. A judge that does not know moves overprices it by about 13 bits here.

## 16. The chain made exact: age, fidelity and Timeless with no toy rule (chain_check.py, 25 Dec; the maintainer's 10:25 job)

IDEA_as_if_it_had_always_been used a toy passing-on: keep the four commonest events. Here one generation T is built only from the listener's own parts:

- **Hearing.** Each line is parsed with the chunks known so far. The slots hold at most four tokens, so if a line needs more, only the span of its first four tokens is held. Only what is held is learned.
- **Singing back.** Each line is sung as its held span. It is then filled out to its length by the place chain's best guess, which is the event that most often followed the previous one in what was held.
- **The quantities.** The age g is the number of passings until T changes nothing. The fidelity F is the share of events that survive one passing. Timeless = S₁ / (1 + g).

With lines of four events the slots never bind, so T changes nothing and every song has g = 0. The bottom row shows this. So the made-up songs are read here with lines of eight.

| Made-up song (lines of 8) | F | g | Where it comes to rest | S₁, exact code | Timeless | S₁ by the slot-bound learner | Timeless by it |
|---|---|---|---|---|---|---|---|
| JOB_B song (abcdabce fgfgfgfh abcdabci fgfgfgfd) | 0.906 | 1 | abcdabcd fgfgfgfg abcdabcd fgfgfgfd | 91.3 | 45.6 | 77.3 | 38.6 |
| The sequence | 0.875 | 1 | cdecdefg efgefgef cdecdefg efgefgaa | 62.4 | 31.2 | 64.7 | 32.4 |
| Four events only | 0.844 | 1 | abcdcdcd dcdcdcdc abcdabcd dcdcdcdb | 59.1 | 29.6 | 48.4 | 24.2 |
| Loop | 1.000 | 0 | itself | 29.9 | 29.9 | 32.2 | 32.2 |
| Noise (32 different events) | 0.500 | 1 | abcddddd ijklllll qrsttttt yzABBBBB | 247.2 | 123.6 | 166.5 | 83.3 |
| JOB_B song, lines of 4 | 1.000 | 0 | itself | 66.1 | 66.1 | 66.1 | 66.1 |

What it shows, said plainly and without a verdict:

- **What the chain wears away.** In one passing it wears away the notes that carry each line's news: e, h and i in the JOB_B song. The lines come to rest on what four slots and a guess can carry. Nobody told it to do that; it follows from the slots and the place chain.
- **Age is too coarse at this size.** Every song but the loop comes to rest in one passing.
- **Fidelity parts the songs where age does not.** It runs from the loop (1.0) through the JOB_B song (0.91) down to noise (0.50).
- **Timeless, as the page defined it, ranks noise first** under both learners. The cause is plain in the code: S₁ counts learning a new event's name, log₂ 26 bits each, as teaching. So a song of 32 new events teaches its alphabet and little else.
- **I saw the first table before I added the slot-bound S₁.** I added it because T and S₁ were read by two different learners, which rule 11 does not allow. Both columns stand, and the second is not put in place of the first.
- **No rescue is made.** Whether greatness should be read through F, through S₁ at rest, or through S₁ without the price of an event's name is for the 27th. It goes on OPEN_QUESTIONS as item 15.

*Dated note, 28 Dec (after ledger A16 as amended at 14:08; no count, nothing re-run):* this chain's singer **picks**. Past its held span it sings the single likeliest next event, and it does not draw. A16 as amended records that pickers exaggerate their habits, where singers who draw end on them (Kirby, Dowman and Griffiths 2007, as the ledger cites it; I have not re-read the paper). That fits the table above. Every song but the loop came to rest in one passing on the place chain's commonest follow-on, made regular: abcdabcd, fgfgfgfg. So this chain is the picking case, not the drawing case that A16 (i) and (ii) treat. How its F would move under drawing is not worked out here. The finding in the table is not changed.

What it would have the engine do, as a direction only: prefer lines whose news survives a passing. Each line should carry its news within the first four tokens it needs, where the slots can hold it, and not in a fifth that is sung back as a guess.

## 17. The three readings of greatness through the chain, side by side (chain_readings_check.py, 25 Dec; OPEN_QUESTIONS 15)

These are the three readings named in OPEN_QUESTIONS 15. They are read on the made-up songs of §16, with no verdict and no choice between them.

| Made-up song (lines of 8 unless said) | F | S₁ at rest (exact code) | S₁ without the name's price (RANGE = 1) | The same, at rest |
|---|---|---|---|---|
| JOB_B song | 0.906 | 67.2 | 49.0 | 39.0 |
| The sequence | 0.875 | 62.3 | 34.2 | 34.1 |
| Four events only | 0.844 | 60.8 | 40.3 | 42.0 |
| Loop | **1.000** | 29.9 | 11.1 | 11.1 |
| Noise | 0.500 | **154.0** | **96.8** | **78.8** |
| JOB_B song, lines of 4 | 1.000 | 66.1 | 23.8 | 23.8 |

What it shows, without a verdict:

- **No reading tried here puts a song first.** F alone puts the loop first. Both S₁ readings put noise first, even with the price of an event's name taken out.
- **The cause is plain in the code.** The exact-code learner that S₁ uses stores every line it hears whole, at once, with no limit. A line never heard before is "taught" just by being new, and noise is all new lines.
- **The chain's own hearing does not store that way.** It holds four tokens a line. So the two halves of Timeless still rest on two learners, and §16's slot-bound S₁ joined them only at hearing, not at singing back.
- **For the 27th:** whether the listener's store of whole lines should be limited at all, and by what, is the question under OPEN_QUESTIONS 5 and 15. The answer is not chosen here.
- **One more reading was tried and dropped, unrecorded as a candidate.** Fidelity times S₁ without the name was computed while writing this section, outside the three planned readings. It also put noise first. It is named here so that it cannot be brought back later as if it were new.

## 18. The mend of the third lack, on paper: a store that keeps only what is met again while held (store_limit_check.py, 26 Dec; the maintainer's 12:15 job)

**Nothing here touches the wrapper read on the instruments, nor anything it imports.** This file only imports the exact code.

**The rule.** It comes from the one cause, a learner with finite memory, and needs no new constant: a thing is kept only if it is met again while it is still held.

- "Still held" is the four slots. A unit met for the first time waits.
- The unit is kept if it is met again before four other new units of its kind have arrived. Otherwise it is pushed out and lost.
- Events and chunks each obey this, each in their own four.
- Stretches that recur are sought only in the four lines still held, not in everything ever heard.
- A stretch that recurs has been met twice, so it is kept.

The rule was written before it was run, and was run once. Two of its parts are my choices and are marked as such: "of its kind", and the treatment of a stretch that recurs within a line.

| Made-up song | Unlimited store (JOB_B §6): paid / again / S₁ | Limited store: paid / again / S₁ | Kept by the limited store: events, chunks |
|---|---|---|---|
| JOB_B song | 100.1 / 34.0 / 66.1 | 112.6 / 54.0 / 58.6 | 6, 5 |
| The sequence | 82.1 / 32.0 / 50.1 | 116.6 / 36.1 / 80.5 | 6, 7 |
| Difference first | 101.3 / 34.0 / 67.3 | 117.8 / 54.4 / 63.4 | 6, 5 |
| Loop | 41.5 / 20.7 / 20.8 | 62.3 / 20.7 / 41.6 | 4, 1 |
| Noise | 268.1 / 42.9 / 225.2 | 187.1 / 187.1 / **0.0** | 0, 0 |

What the limited learner says, without a verdict:

- **Noise now teaches nothing.** No event and no line of it is met again while held, so nothing is kept, and a second hearing costs as much as the first.
- **The loop teaches half as much as the songs, or less.** Every unit is met again at once and kept, but there are few of them.
- **The songs lie between, with the sequence highest.** Its moved figure is met again within the slots line after line.
- **The JOB_B song keeps fewer events than it heard (6 of 9).** The notes that carry each line's news (e, h and i) come once each, and are let go. That is the same thing the chain did to it in §16, now done by one learner in one hearing.
- **The mend costs something.** The songs now pay more on first hearing (112.6 against 100.1), because an event is paid as new until it is met a second time.
- **What it does not settle:**
  - whether a once-heard note that carries a line's news should be lost (here it is);
  - whether noise of lines that recur once, far apart, would be kept (here it would not, past four new lines);
  - whether this limit, put into the wrapper's learner after the reading, would change any forecast.

None of that is decided here. Mending the wrapper is for after the writer has seen the reading (rule 22).
