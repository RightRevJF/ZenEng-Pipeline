# Test songs' system on one page (24 Dec; written early for the maintainer's 26 Dec ask, so that the 27th is a distillation)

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

## Joins (detail in README.md)
- **Formulas:** Paid = L, Learned = S₁, Foretold = Spared, Held = H.
- **Research vectors:** open groups = s; their beat band = my held levels; their template = my compositional lines.
- **The maintainer:** the second listener = the interval layer and the built-for span; the player's 84 in 100 = my middle rate.
- **The Muse:** the participant = retrieval; survival against forgetting = fidelity F.

**Still missing:** why any of it should move anyone. Greatness is offered only as a candidate.
