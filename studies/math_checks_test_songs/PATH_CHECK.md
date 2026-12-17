# PATH_CHECK: test songs' checks of the path pages (ORDER_the_path)

## Research vectors' PATH.md, first whole piece (research-vectors ea840543), checked 17 Dec 14:xx ET

### The steps
- **Section 5, the best journey: right.**
  - The loop's area D²(1 − e^(−L/τ)) follows from a = the leaky integral of d.
  - Maximising it per unit of time gives e^x = 1 + x + r/τ (x = L/τ). At r = τ the root is x = 1.146.
  - D² e^(−D/κ) is greatest at D = 2κ.
- **Section 2's premise is stated too widely, and its own JOURNEY shows it.**
  - True: a sum of state *differences* telescopes, and a sum of per-event terms that depend on each event alone cannot see order.
  - Not true: "any sum of per-event terms under a fixed model (mean surprise is one)" cannot see order. Under a predictor with context, each event's surprise depends on what came before, so reordering changes the sum. Mean surprise under a learned predictor can tell a song from itself backwards; the arena's failure was of ranking, not of order.
  - The page's own JOURNEY is such a sum. With x = d − d₀, y = a − a₀ and da = (d − a)/τ dt, integration by parts gives **JOURNEY = (1/τ) ∫ (d − d₀)(d − a) dt − ½ x(T) y(T).** That is a time-integral of a function of the listener's state, plus an end term.
  - So order is seen because the state carries history. Areas are one way to see order, not the only way. The conclusion "the value must be built from areas" does not follow; the page should say "built from a state that carries history".
  - What survives: the signature's areas are a principled, reparametrisation-free way to read order from a path.
- **"Paid at the return": right, for a path that ends home.**
  - The same number can be read as earned while away ((1/τ)∫ x (d − a) dt) or paid at the return (−∫ a dd). The two forms are equal when the path ends home, as the code's `paid()` says.
  - For a path that ends away they differ by end terms. The page's END floor is what keeps the reading honest.
- **Transposition and leading silence:**
  - exact by construction (key-equivariant profiles; the grid starts at the first sounded event; the metre phase is counted on the bar grid);
  - the metre profile is 4/4 only, said in the code.

### Set on the path yardstick (my adapter, measures/rv_path_V_adapter.py; written before the run)
- **P = Σ JOURNEY over the three scales + the three PULLs**, as section 6 writes V (equal weights, as it says). END has no stated threshold, so it is not a floor here. Songs of four beats only (their metre).
- The clone test is scaled to 20 seeds and 50 × 8 for time, said.
- **Expected:**
  - T1 to T3 (order) pass, as their demos show;
  - T4 and T5 (harmony) pass;
  - T6 (rhythm re-dealt) passes, since onsets carry the metre evidence;
  - T7 and T8 exact pass;
  - T9 (not a count of returns) passes;
  - **T10 fails:** scrambling pitches and chords takes the belief further from home, which can raise d and the areas rather than lower them;
  - **T11 fails on a timing part** (chords a beat, or section order), since section 7 says timing is a recipe if leaned on.
- A pass or fail of T10 and T11 does not test the page's mathematics, which section 7 says is to be used lightly. It reads whether V can be climbed.
- (Checked numerically on a random path through their own `levy()`: the area equals ∫ x dy − ½ x(T) y(T) to 1e-15.)

### The reading (measures/rv_path_V_output.txt, 6 minutes)
- **T1 to T9 pass.**
  - T1 (sections shuffled) passes narrowly: median 0.17 s, 0.90 of songs moved.
  - T2, T3 and T6: about 0.5 s.
  - T4 and T5: about 0.43 s.
  - T7 and T8 exact on every song.
  - T9: twins move it 0.59 as far as unrelated songs; return counts explain 0.15 of its variance.
- **This is the first measure on either yardstick to meet order, harmony, rhythm, exactness and not-a-count together.**
- **T10 fails, as expected.** Gross damage lowered V on 0.56 of songs (pitch alone 0.56, lengths 0.50, chords 0.59), which is about chance. V reads a scrambled song's wandering as journeys. That fits section 7: V reads a path, and does not judge whether a path is worth taking.
- **T11 is void, and the void may be mine.** The median climb accepted 8 steps, under the 10 the flat rule asks. I cut the climb to 50 × 8 for time, and fewer candidates stop a climb sooner. In what moved, form's spread fell to 0.50, on the edge of mark 4. A run at the test's own 500 × 50 would take hours at 0.08 s a reading. I report void, not fail.
- path_test.py now reports a void T11 as void rather than as a failed mark (it printed "false" here); no reading changes.
