**Mantra: engine checked** (the joined page's first gap, variation; our A3 and D1 readings; test songs' round-2 probes, where the riff with one changing note sits at the 0th percentile with the vamp). **Goal:** a framework from the notes alone that knows the music works and writes it. **Mathematics first:** derivation only, nothing run.

# Paying variation: where held matter's foresight should be read (18 Dec, 04:20 ET)

## What the join does now
`held.phi` gives every note of a returning unit the same number: the unit's agreement with what is held, times memory. So a change anywhere in the unit lowers the foresight of the whole return, by the share of places changed. A change can therefore only cost foresight. It can pay through the store only if it also makes the journey larger, and a one-step change seldom does. That is why A3 was a small loss on 0.95 of songs, and why the riff with one changing note reads with the vamp.

## The derivation
1. **Foresight by matter is knowing that a return is coming and where it lands.** It is settled when the listener *recognises* the returning unit. In memory research (F3's partial matching), and in the gist-first encoding of GOOD_MATTER, a return is recognised from its head: its first few notes, its contour.
2. **After recognition, a change does not undo what was foreseen.** The listener already knows the unit has come back and where it will land. A change that comes after recognition is heard against the held unit: it is a departure inside a known return.
3. **So the held share at a return should be read on the head, not the whole unit:** φ_r = the agreement of the returning unit's first h notes with the held unit's, times memory. With h = 4, the chunks one hearing holds (Cowan 2001), this is the same constant GOOD_MATTER uses for one pass.
4. **What follows, by the join's existing terms (no new term):**
   - **A change late in a returning unit costs no foresight.** If it takes the tune farther from home before the landing, the store is larger and the fall pays more: (σE)^p rises. **Variation that raises a return's top, after the return is recognised, is paid.** That is the second chorus that goes higher, the last refrain with a new top note.
   - **A change early in a unit (inside its head) costs foresight**, as now: the return is not recognised as soon, so it was not foreseen. A3 changed the first free note of each second hearing, which is inside the head. So A3's loss is what this derivation also predicts.
   - **A change that leaves the journey's size alone** (a neighbour note, a passing change) costs nothing and pays nothing, once it is past the head. It is free, as ornament should be.

## Predictions, for a rule to be written before any run (the formulas window owns the module; `held.py` is ours to change, with their agreement)
- **P1:** on solver songs, in every second hearing of a unit, raise the highest note after the head by one step of the scale. Under φ on the head, Q **rises** on most songs. Under φ on the whole unit (now), it falls or stays.
- **P2:** the same change made inside the head **lowers** Q under both readings (A3 again).
- **P3:** the riff with one changing note (test songs' round-2 probe) **stays low** under both. Its changing note does not enlarge a journey, and a riff is a loop that breadth marks down.

## What would show it false
- P1 falls under φ on the head. Then a late change costs something beyond foresight, and the store does not pay a higher top.
- Or the climb, under φ on the head, fills every return with late changes to raise its top (a recipe). Read the clone test's interval part first.

## Constant
h = 4 notes: the chunks of one pass (Cowan 2001). **Borrowed**, and the same as GOOD_MATTER's one-pass hold. Not fitted.
