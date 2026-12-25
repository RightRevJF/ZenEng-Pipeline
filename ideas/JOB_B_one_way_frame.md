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

**What it does not say:** whether a song that brings in a new pitch class between two already heard, partway through, would have a return found differently. On such a song the ranks of later notes shift, while those of earlier notes do not. It touches no wrapper, and the wrappers keep their declared whole-tune frame for the reading of 26 Dec.
