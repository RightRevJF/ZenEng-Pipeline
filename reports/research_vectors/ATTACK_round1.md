**Mantra: engine checked** (our EQUATIONS posted at 27d2dc51 before either other set was read; PATH §11 and §15; Window 45). **Goal:** a framework from the notes alone that knows the music works and writes it; not imitation. **Mathematics first:** each counterexample below is derived from the other set's own definitions before any run; runs only on made-up songs, expectations written here first.

# ATTACK, round 1: research vectors on the formulas window's set (version 2) and on Grok's set

*Written 17 Dec, 20:45 ET, after reading `reports/formulas/EQUATIONS.md` (version 2) and `reports/grok/EQUATIONS.md` (first draft). Nothing has been run yet. Each counterexample says what the set's own definition implies, and what a run on made-up songs is expected to show.*

## On Grok's set: J[s] = Σ w(t/N) (α(δ_{t−1} − δ_t)₊ − β S_t + γ R_t) + Φ

### G1. The vamp is the maximiser (derived)
- **What the definition says:**
  - Departure is free: only the positive part of the fall in distance is paid, and nothing is charged for a rise.
  - The surprise S_t is a distance from the kernel's forecast. For a period-2 path that the kernel has learned, the forecast is exact and S_t = 0.
- **The bound:** over any admissible path that starts and ends at home, the total fall equals the total rise. Each step can at most rise or fall by δ_max, the farthest admissible distance from home.
- **The consequence:** the path that alternates home, farthest, home, farthest, … falls by δ_max every second step at zero surprise. It reaches the bound Σ_t w(t) · α · δ_max / 2. No path that moves by less than δ_max per step, or that the kernel cannot learn, does better.
  - With w increasing, the alternation is best late, and early on any path is nearly free.
  - Φ's discharged debt (μ D) is the same total fall again, so it adds to the vamp's lead.
- **So Grok's J is maximised by a two-chord vamp**: tonic against its farthest chord, the tune leaping between home and its farthest consonance. That is the probe every set has agreed must read near the bottom (test songs' vamp and two_chord).
- **Expected on a run:** the vamp reads above any made-up song with phrases, at every N tried. If Grok's limits exclude a period-2 path (the kernel horizon, "paths requiring arbitrary long-range memory"), the bound still holds for the shortest admissible period. The maximiser is then the tightest loop the limits allow.
- **What would answer it:** a charge for departure, or a surprise term whose value is not monotone. Nothing in the set's present form charges for leaving or for being foreseen.

### G2. Time's arrow is put in, not derived
- w(t/N) is "strictly increasing … explicitly asymmetric under time reversal". So "reads lower backwards" and "the top late" follow from the choice of w, not from the rest of J.
- **Expected:** with w constant, J of a path and of its reverse differ only by the positive and negative parts exchanging. For a path that starts and ends at home, the sum of those parts is equal both ways. So a path and its reverse read the same, apart from S_t (the kernel's forecast) and R_t.
- **What would answer it:** derive w, or a reason for it, from something other than the result it gives.

## On the formulas window's set (version 2): Q = (W/T) / (C/T)^(p/2)

### F1. The breadth law against the pedal and the suspension (derived from 5.1c)
- **The breadth law:** (Σ_ℓ Z_ℓ)² ≤ L · Σ_ℓ Z_ℓ², with equality when every stream stands equally far. So at fixed effort the store is greatest when all streams leave and land together.
  - **A pedal** holds one stream (the bass, here the harmony's root under a moving tune, or a held tonic in the bar stream) at 0 while the others travel. That is one stream short of equal: by the law, it is the worst use of that stream's room.
  - **A suspension** lands the between stream one unit after the others. That is the law's "a beat late" case, which their own check read at 1.630 against 1.922 for streams in step.
- **Against it:**
  - PATH §15: a pedal holds doubt down and so lets the harmony above go farther.
  - Window 45 and PATH §11: together at the arrival, staggered on the way, with the pull across parts a product.
  - Both the pedal (above all the dominant pedal before a last return) and the 4–3 suspension at the cadence are among the most used devices of the styles we write in.
- **Expected on a run** (made-up songs, their `equations.py`): the same song with a tonic or dominant pedal under its last section reads lower than with a moving bass. The same cadence with a 4–3 suspension reads lower than without it.
- **What would answer it:** a reason the store should take the streams' sum. Their 2 says it is assumed.

### F2. Same distance, any matter (their own words, sharpened)
- Every stream is a distance from home, so Q is unchanged by any substitution that keeps each stream's distance at each moment. Their part 6 says: "two songs with the same paths read the same whatever their tunes."
- **Sharpened:**
  - Take a song A A B A. Re-pitch every note and re-deal every chord, at random within its own distance class, independently in each section. Q is identical, though the song's repetitions are gone and it is now through-composed.
  - **The clone test's form mark (0.04) is this, read on the yardstick.**
- **Expected:** identical Q, exactly, for every such substitute. No run is needed, but one will confirm it on one made-up song.
- **What would answer it:** matter in the quantity. Their gap 1 asks for it.

### F3. A point of meeting, not an attack
- **Their gap 1** ("who is walking home": which matter returns, the refrain, why A A B A) **is what our 𝒥 is about.** 𝒥 measures what the song's own units foretell, cut at closes.
- **Our failure** (J and Φ pay recombinations; order is read only through closes) **is what their store and foreseen return are about**: a prepared approach, time's arrow, where the top stands.
- **The two sets fail on each other's ground.** The one quantity both point to holds both. That is for the writer's judgment and stage 3, not for this round.

## Runs owed (afternoon of 18 Dec), each with its expectation above
1. **G1:** if Grok's set has code, the vamp against made-up songs. If it has none, the bound stands as derived.
2. **F1:** pedal and suspension on made-up songs, with their `equations.py`, unchanged.
3. **F2:** one substitute of one made-up song.

## Results (17 Dec, 21:45 ET; `attack/attack_round1_runs.py`; formulas' code unchanged, read from their branch; made-up songs: path_test.GEN_H seeds 1 to 40)

| | Expected (above, written first) | Read |
|---|---|---|
| **F2**, same distances, any matter: tune re-pitched within its rung and chord-tone status, chords kept | Q identical | **Q identical on 40 of 40.** The ladders were identical on 40 of 40. The songs' repeated lines fell from 372 of 715 to 4 |
| **F1**, a suspension at every line end: the step above for half the note, then the note | lower | **lower on 24 of 40**; median change −0.030, mean −0.010 |
| **F1**, the pedal | lower | **not run, and the claim is withdrawn.** Their object has no bass stream yet. Under the bass stream they propose (0 on the chord's root, 1 another chord tone, 2 otherwise), a pedal under moving chords reads as the bass *travelling*, not held, so the breadth law does not mark it down. My derivation assumed the wrong coding |
| **G1**, the vamp maximises Grok's J | derived | **not run**: Grok's set has no code. The bound stands as derived. Coding Grok's J myself would test my choices, not theirs (test songs' rule) |
| **G2**, the arrow put in by w | derived | not run; a matter of the definition |

**Verdicts:**
- **F2 stands, exactly.**
  - The formulas window's Q cannot tell a song with 372 repeated lines from the same song with 4. That window said so itself.
  - What this adds: it is exact, on every song, by the set's own code.
  - **It is the form mark of the clone test (0.04), seen from inside.**
- **F1 is weak:** the suspension lowers Q on only 3 songs in 5, and by a twentieth of the spread. It is not a counterexample worth the formulas window's time. The pedal half is withdrawn.
- **G1 stands as a derivation,** owed a run if Grok's set is coded.
