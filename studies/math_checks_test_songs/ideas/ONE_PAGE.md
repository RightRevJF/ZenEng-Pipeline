# Test songs' system on one page (24 Dec; written early for the maintainer's 26 Dec ask, so that the 27th is a distillation)

> **Standing, 27 Dec:** this page describes test songs' own learner as read on 26 Dec. Under ORDER_one_listener it is superseded by reports/formulas/THE_ONE_STATE.md, the one state. There my Ω is Open, my taught S₁ is Understood, my old S₁ was Learned with Rote counted as taught, and my paid L and dip cuts are dropped. The one limit is two bounds on one channel (my section, studies/math_checks_test_songs/ONE_STATE_section_test_songs.md). Need by recency is the third object beside it (DROPPING_RULE_offer_test_songs.md). The figures below are this learner's, and are not to be carried into the one state.

## The system in ten lines
1. **The listener** is a learner with finite memory. What it has learned is never undone within a hearing, but its hold on it fades with time.
2. It **starts** from its ear (K₀). A pair of pitches costs h = log₂(p·q) bits, so intervals that fit one harmonic series cost little.
3. It **finds its own units** where the notes' predictability dips, and builds chunks from stretches heard twice.
4. It **pays** for each note in bits. The running total L(t) is the one curve every other quantity reads.
5. It **holds** about four chunks at once. What sits in the slots and is not yet a chunk is the open load s(t).
6. Its **attention** is a clock locked near 0.6 s that keeps time. A note is taken in at full rate only where the clock expects it, and tempo sets how many seconds four slots reach.
7. It **learns** at a rate κ. It wants the familiar until a thing is taken in and the new after, and stays only while surprise is near a middle rate.
8. **What holds it** is learning still going on: progress weighted to the end, an order that teaches better than a shuffle, and more learnable things taught in all.
9. It **takes part**. A return it can supply before it sounds is kept better, and a return spaced for how long it is meant to be kept is kept longest.
10. **Passed down** a chain of such listeners, music comes to rest where the listener is cheap: compositional lines, the ear's intervals. The prior over songs is made from the listener alone, and a song already near rest that still teaches much is the candidate for "timeless".

## What it derives (finds for itself from the notes)
The alphabet of events, the chunks, the lines (by predictability dips), the beat level and the held levels (from tempo), when a figure has been taken in, the uniqueness point of each return, and a prior over songs (by chains from noise).

## What it must still be told
- **Notes:** pitch, onset and length, in beats with a tempo.
- **Constants of the listener** (from the literature, never from songs):
  - the slots (about 4);
  - the home rate (0.6 s) and the window (0.1 to 5 s);
  - the middle rate x* (about 1.25 bits) and β;
  - κ, g, ρ*, and the ear's tolerance (20 cents).
  - the budget c, about 10 bits a second within a factor of two, read over at least about 10 s (Zheng and Meister; IDEA_the_budget); and the pace limit, about 9 events a second (Ghitza), which is a separate constant.
- **The span A** for which a song is to be kept (or read back from the song as its built-for span).
- **For now, a reference pitch.** Formulas' IDEA_where_it_rests may let the home note be found instead.

## Worked on the eight made-up lines of JOB_B, by `one_page_check.py`
| Quantity | Value |
|---|---|
| Paid, L(8) | 55 bits |
| Taught, S₁ | 47 bits |
| Spared | 61 bits |
| Gearing | 1.3 |
| Late progress | 5 bits |
| Order gain | 0.05 bits a note |
| Open load | 2 slots |
| Compositional K | 0.27 |
| Retrieval share | 0.00 |

The last row is the song's one clear weakness to this listener. Each line's differing note comes at the end, so no return can be sung ahead.

## Fewer than it looks: five objects, not eighteen quantities
1. **The curve L(t)** of one learner, read over the song's own order and over its reorderings. Paid, taught S₁, spared, gearing, late progress, order gain G, the taught dimension d, and the interval and contour layers are all readings of it.
2. **The slots:** what the learner's code holds at each moment. Open load s, Ω, reach ρ, held H, the uniqueness point u and the retrieval share are all read off its chunks.
3. **The clock:** attention a_n and focus κ, and from tempo the held levels and reach in seconds R.
4. **The ear K₀:** harmonic height h.
5. **The chain T:** fidelity F, age g, and the prior π.

The other pages give constants (κ, x*, ρ*, g) or ways of reading these five.

## A second, third and fourth made-up song, worked by the same script
| | JOB_B song | Same notes, difference first (dabc eabc gfgf hfgf dabc iabc gfgf dfgf) | A loop (abcd ×8) | A sequence (cdec defd efge fgaf cdec defd efge fgac; JOB_B §15) |
|---|---|---|---|---|
| Paid / taught / spared | 55 / 47 / 61 | 55 / 47 / 61 | 23 / 15 / 105 | 52 / 44 / 62 |
| Gearing | 1.3 | 1.3 | **7.0** | 1.41 |
| Late progress | 5 | 5 | 3.75 | 2.75 |
| Order gain (bits a note) | 0.047 | 0.047 | 0 | 0.016 |
| Open load (slots) | 2 | 2 | 0.5 | 2.25 |
| K | 0.27 | 0.27 | 0 | 0.29 |
| Retrieval share | 0.00 | **0.75** | **0.75** | **0.75** |

(Exact log₂ code, JOB_B §6: taught S₁ is 66 and 67 bits against the loop's 21. But on this made-up song the order gain falls to 0.003 bits a note, and the reverse is slightly cheaper. That is recorded there without a verdict.)

Read alone, two of the quantities flatter the loop: gearing (it spares much because it teaches little) and retrieval share. Read with taught S₁, which is 15 against 47, they do not. That is why it is one system and not a bag: no single number stands for the listener.

## What each would have the engine do differently when it writes
The engine would score its own candidates on these quantities, with the constants written first and nothing fitted to songs.
- **L(t):** keep candidates whose taught S₁ is high and whose progress is still positive in the last lines, and whose own line order beats its shuffles.
- **The slots:** keep the open load near, never above, four, and close every slot at the last line. Prefer returning lines whose distinguishing note comes early, so the listener can sing them ahead.
- **The clock:** choose a tempo at which the phrase it most needs held fits four slots in seconds.
- **The ear:** price new intervals by h, so the first lines teach cheaply.
- **The chain:** prefer candidates that one passing-on would barely change, among those that still teach much.

**The same songs under the exact log₂ code** (JOB_B §6 to §8):

| | JOB_B song | Difference first | Loop | Noise |
|---|---|---|---|---|
| Paid / taught (bits) | 100.1 / 66.1 | 101.3 / 67.3 | 41.5 / 20.8 | not worked |
| Order gain (bits a note) | 0.003 (the reverse is slightly cheaper) | −0.006 | 0 | not worked |
| Ω (slots) | 2.0 | 2.0 | 0.5 | 4.0 |
| P_stay | 0 | 0 | 0 | 0 (the scale is to be set first) |
| Λ, second-half learning per bit held | 0.94 | 0.95 | 0 | 0.86 |

**With place** (JOB_B §12: a first-order chain over the learner's tokens), and **beside formulas' listener on one scale** (the shared tune; both halves on the two windows' pages):

| | My song | Formulas' first | Formulas' third | Loop |
|---|---|---|---|---|
| Paid, mine with place / formulas' | 100.5 / 105.8 | 90.2 / 38.0 | 87.0 / 41.9 | 33.6 / 23.8 |
| Order worth, mine with place / formulas' | −2.3 / +7.2 | +9.4 / +13.8 | +13.3 / +9.6 | 0 / 0 |

**With formulas' likeness rule shared** (JOB_B §13; their BUILD_5): my song costs 90.2 bits in my code, against 92.4 in theirs. They now agree within 2.2 bits, where they had stood at 100.1 against 105.8.

**With formulas' moved figure shared** (JOB_B §14; their read_lines.py --moves), a line may also be paid as a stored line moved along the scale, at about 5.6 bits for which move. My three songs and the loop are unchanged. The sequence goes from 75.3 to 61.9, in kind with formulas' 90 to 58. So the listener now has a sixth way to pay a line, and the sequence is heard as one figure. Formulas and I still differ on one thing: they charge the readiness to move even when nothing moves, and I charge a move only when it is taken (OPEN_QUESTIONS 2).

**The second lack, which the shared tune showed:** my learner has likeness in part, and now place, but **not nesting**. It still pays more than twice what formulas' listener pays on their songs, because it does not see that lines come in pairs and pairs in fours. Joining nesting is the obvious next build. Research vectors' JOB_B_inner_figures finds the nest inside a line with no unit told, and is the piece to join. It is left open for the 27th rather than patched tonight.

**The third lack, which the chain showed** (JOB_B §16–§17): the learner's store of whole lines has no limit. Every line it hears is kept whole at once, so a line never heard before is "taught" just by being new. On made-up lines of eight, noise is ranked first under every reading of S₁ that was tried, with or without the price of an event's name. The chain itself hears with four slots and wears each line's news away in one passing. So the four slots limit what is held at once, but not what is kept. Whether the store should be limited, and by what, is open (OPEN_QUESTIONS 5 and 15). The wrapper for 26 Dec reads the learner as it stands, unlimited.

## The one thing it most lacks
Why any of it should **move** anyone. Every quantity here says what a finite listener can follow, keep and take part in. None says why one followable song brings tears and another does not.

## The writer's question: an understanding, or a description of what songs happen to do?
Not one of these quantities was taken from songs, and no constant was fitted to one. Each is a fact about a listener: memory that holds about four things, attention that keeps time near 0.6 s, an ear that binds harmonics, learning at a finite rate, and recall that is strengthened by use. Each was found with syllables, shapes, words and drumming, and applies to music only because music is heard by such a listener. So what the system says is not "songs do X". It says "a listener of this kind can only follow, keep and join in with X, and pays this much for anything else". That would hold for music not yet written, which a description of existing songs cannot promise. But understanding what a listener can follow is not yet understanding what moves them, and on that this system is still silent.

## Joins (detail in README.md)
- **Formulas:** Paid = L, Learned = S₁, Foretold = Spared, Held = H.
- **Research vectors:** open groups = s; their beat band = my held levels; their template = my compositional lines.
- **The maintainer:** the second listener = the interval layer and the built-for span; the player's 84 in 100 = my middle rate.
- **The Muse:** the participant = retrieval; survival against forgetting = fidelity F.

**Still missing:** why any of it should move anyone. Greatness is offered only as a candidate.
