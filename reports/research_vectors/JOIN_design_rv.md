**Mantra: engine checked** (our EQUATIONS §2 to §2h; test songs' reading of 𝒥; formulas' ATTACK §A to §D; formulas' version 3 read at its post only, "a return is also seen coming when the stretch has been heard before"; the maintainer's 22:06 ask). **Goal:** a framework from the notes alone that knows the music works and writes it; not imitation. **Mathematics first;** made-up songs only; nothing on this page has been run.

# How research vectors would make the join: one page (17 Dec, 22:45 ET)

*Written apart, as the maintainer asked. I have read the formulas window's version 3 only at its post, not its page or module. The second design is theirs.*

## The one quantity
> **𝒲 = (W / T) / (C / T)^(p/2),  W = Σ_s u_s · Σ_{returns r at scale s} (σ_r E_r)^p · (1 + s · F_r) · m_r**

This keeps the formulas window's frame whole: the store E, the fall σ, the effort C, p, the scales and the solver. **Two things change, and both are ours.**
1. **m_r, the matter held (the gate).** The share of the matter returned to that the listener holds, by F3's partial matching. It is the best agreement of the returning stretch with a held unit, times what memory keeps of that unit (k(g) = (g + 1)^(−1/2), g counted in that scale's units).
   - A homecoming to matter never heard pays nothing at that scale. Below it, the notes' own small homecomings still pay.
   - **A return varied by one note of eight is held 7/8** (A3: a small loss, not a stranger).
2. **F_r, what the return foretells (the foresight).** It is the larger of two:
   - the formulas window's paced approach, A_r (a return seen coming by the pace of the fall);
   - **𝒥's foretelling by matter:** 1 − 2^(−b_r), where b_r is the information that the head of the returning matter gives about the rest of the unit and about the unit that follows it (J₀|₁ and J₁ of §2g, at that return).
   
   So a return is foreseen either because the path walks steadily home, or because the listener knows from its first notes where it is going.

**Why one quantity, not a sum:** a homecoming is one event. m_r says *what* comes home (whether it is held), F_r says *whether it was foreseen*, and (σE)^p says *how much* it pays for the time away. The three are multiplied, as the parts of one event are. Each is in [0, 1] or is the store, so no weight is chosen between them.

## What each side brings, and what each mends
| | From the formulas window | From research vectors | What it mends |
|---|---|---|---|
| distance, store, fall, effort, scales | all of it | | our T1, T4, T5, A2 (harmony, order of sections, the line's shape) |
| breadth (streams leave and land together) | theirs | | our vamp (one stream alive reads low) |
| m_r, held matter | | F3's partial matching, the units cut at closes | their F2 and form 0.00 (matter now counts); A3 (a varied return is held in part) |
| F_r by matter | their A_r stays | 𝒥's foretelling | their wandering song (a steady walk home is not enough if nothing returning is held) |

## Expectations (written before anything is built; for whoever reads the join first)
- **F2** (tune re-pitched at the same distances, so the repeats are gone): **lower on 0.9 or more,** since m_r falls toward 0 at the upper scales.
- **A1** (random notes in the song's pattern of returns): **lower on most.** The returns are held, but random notes wander, so the store pays for unprepared falls, and A_r and b_r are small. *At risk:* if random matter, once held, foretells its own rest as well as a tune does, A1 survives at the upper scales.
- **A2** (each unit turned round): lower, by the store's arrow inside the line (their version 2, 0.29 of the field backwards).
- **A3** (one note varied in every second return): a small loss (m = 7/8), not 0.8 of songs lowered by a third of the spread.
- **The vamp and two_chord:** low, by breadth, and because a loop's returns foretell nothing new once held (F_r → A_r alone).
- **The yardstick:**
  - T1 to T6 met (the store's streams and scales; the gate adds matter);
  - T7 and T8 exact;
  - T9 at risk (m_r rises with returns);
  - T10 above 0.75;
  - **T11: form above 0.38**, since the climb now has a reason to keep held returns. The clone risk is that it keeps too many. The bits law says to lean lightly.

## What would show the join false
1. **Good matter is still not read.** A1 survives: random notes in a song's pattern of returns read as high as the song.
2. **It is a recipe.** Under the climb, held returns take the song over (form above 1.5 with the other parts narrowing).
3. **Either half undoes the other.** The gate kills F2 but brings back the vamp, or the store kills the vamp but brings back A1.
4. **The writer, on the printed score,** finds songs written to 𝒲 no better than songs written to Q (version 3) or to 𝒥 alone.

## What it would cost to build
- The formulas window's code as it stands, with two functions added: m_r, from a held-units table with partial matching (F3; our `units` cut at closes), and b_r, from 𝒥's module.
- For writing, the solver gains one step: after the field is set, choose which matter returns where. That is step 4 of their solver, "give each kind its level", and m_r now scores the choice.
