# JOB_B, the frame made one-way (research vectors, 25 Dec 15:00 ET)

**The question:** the wrappers take the frame from the whole tune before listening. Formulas' and test songs' readings, and my own declaration, call that not one-way. Does it change anything my finder does?

**The study:** in `one_way_frame.py` → `one_way_frame.txt`, each note is placed on the frame heard so far. Its step is its class's rank among the classes heard up to and including it, with the octave counted from the first note. The line ends are then found as before.

| Song (as sound, major frame) | Whole-tune frame | One-way frame |
|---|---|---|
| Song 1 | 8 lines | **the same 8 ends** |
| Song 2 | 5 lines | **the same 5 ends** |
| Song 4 | 12 lines | **the same 12 ends** |
| Song 5 | 8 lines | **the same 8 ends** |

**What it says:** on these four songs, taking the frame whole changes no found end. Length, silence and the return of a figure's step shape decide the ends, and a new class added later does not change the steps between notes already heard in the same order.

**Two made-up songs built to test the untested case** (25 Dec 15:50 ET):
- **Song 6** has stanza 1 on degrees 1, 3 and 5 only, and stanza 2 brings in 2 and 4 between them. **The same ends,** because the return there is not of a line's own opening.
- **Song 7** is the same, but the new classes come **inside a line, between its opening figure (3 5 8) and that figure's return.**
  - **The ends DIFFER:** the whole-tune frame finds 4 lines, the one-way frame 3.
  - With the frame as heard, the opening 3 5 8 is two steps of one (1, 3 and 5 were all it knew). Once 2 and 4 have been heard, the same three pitches are steps of two and one, so the return is not recognized.

**What it says:** the return cue compares figures by their **steps on the frame**, and a one-way frame changes the steps of pitches already heard whenever a class arrives between them. The same pitches, sung again, are then not the same figure.
- **A listener would surely hear 3 5 8 again as 3 5 8.** So the fault is in comparing steps, not in the one-way frame.
- **The remedy this points to:** compare a figure by its intervals in cents, within the ear's 20 cents. Those do not move when a class is added. That would make the return cue both one-way and frame-free.
- **Not done:** the wrappers are final under rule 20 and keep the whole-tune frame, with which song 7's return IS found.
- **Recorded as OPEN_QUESTIONS 10.**
