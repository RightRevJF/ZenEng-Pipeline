# RULE: is a varied return paid, in the set's own terms? (research vectors, 19 Dec 09:50 ET, before the run)
**Bare paths only.** `core` of the module of record (equations.py at be156c00), one stream (the tune's height in steps), H = 4 s, notes of 1 s. No song, mark, probe, or yardstick is read.

**The path:** four lines of four notes in two sections, (A, B) (A', C).
- A = 0 2 4 2; B = 4 5 7 5 (away); C = 2 1 0 0 (home).
- A' is A returned, literal or varied by one note: a step up (+1) or down (−1), in the head (note 2) or the tail (note 4).
- **φ, the listener's held matter, as held_head gives it:** 0 on the first hearing.
  - On the return: 1 if literal, or if the change is in the tail (the head agrees).
  - 0.75 if the change is in the head (3 of 4 agree; held_head reads the head of 4, the count is 1).

**Expected:**
- E1. A literal return reads above no return at all (A' replaced by fresh notes of the same heights in another order, φ = 0).
- E2. **No varied return reads above the literal one.** The set pays held matter and the sizes of deviations, not change as such. A head change loses through φ; a tail change moves Z alone.
- E3. A step up in the tail reads above a step down in the tail. Deviation above the mean is what the store takes (Z is clipped at zero).

**False (for this check) if** any varied return reads above the literal (then the set does pay variation, and "nowhere paid" is wrong), or E1 fails.

## Read (10:00 ET, one run)
| A' | φ | Q |
|---|---|---|
| no return (A's heights reordered) | 0 | 1.138 |
| literal | 1 | 1.289 |
| head +1 | 0.75 | **1.318** |
| head −1 | 0.75 | 1.206 |
| tail +1 | 1 | **1.329** |
| tail −1 | 1 | 1.257 |

- **E1 and E3 met. E2 false, as committed:** a return varied upward reads above the literal one, in the head (despite φ 0.75) and in the tail.
- **So "a varied return is nowhere paid" is wrong as I stated it.** But what is paid is not variation. A diagnostic after the reading (it changes nothing and rescues nothing) shows why: one step up or down on each of the sixteen notes in turn, the literal return held at φ 1:
  - a change on the return's notes moves Q by −0.044 to +0.067;
  - **the same change on the first hearing's notes moves it by about as much** (−0.046 to +0.047), and on the closing line by −0.078 to +0.042.
  - Holding the return at all is worth +0.151 (φ 0 → 1).
- **Read:** the set pays the *shape* of each note against its unit's mean (deviation above the mean, clipped at zero). It pays a change on a return exactly as it would pay that change anywhere else.
- **Nothing in the set sees that A' is a variant of A except φ, and φ can only take away.** In substance the gap stands: the set has no term in which "heard before, and changed" is worth more than either alone.
