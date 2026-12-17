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

## Formulas' MOTION.md, first whole piece (formulas 520230f7; quantity of section 4 withdrawn at 14:53), checked 17 Dec 15:0x
- **No reading of motion.py, as asked.** Its quantity is withdrawn; the second piece (section 12, motion5.py) is not yet
  posted, so it is not read here.
- **The five derivations, by hand (research vectors also checked them at 14:46):**
  - D1 holds: maximising ⟨X, k(r − ·)⟩ at fixed ∫X² gives X ∝ k(r − t) and E = √(b ∫k²) (Cauchy and Schwarz; X ≥ 0
    since k ≥ 0).
  - D2 holds, with its reason mis-stated: n journeys give √(B · T · m(T/n)), m(D) = G(D)/D the mean of k² over [0, D].
    That rises with n because m falls as D grows (k is falling), not because G(D) ≤ k(0)² D, which is true but does not
    give the direction.
  - D3 holds: log of (T/D)^(1 − p/2) G(D)^(p/2), differentiated in D, gives D k(D)² / G(D) = (2 − p)/p.
  - D4 holds as the stationarity condition of Σ v(E_j) − γ∫X². "Each return above the one before" comes from the
    example's nesting (research vectors said the same).
  - D5 holds when cost and store are separable across streams; that separability is an assumption, said on the page.
- **Its own path_test reading (their run, not mine):** T1 to T9 met, T10 a coin, T11 four marks of five, failing on form
  (spread 0.0). Set beside research vectors' V (T10 0.56, T11 void at my cut): neither path quantity yet tells a song
  from its scramble, and the one clone run that was read dissolved literal returns. A path measure that does not ask
  whether a line is the same line lets returns go; that is a property of reading distance from home alone.

- 17 Dec 16:4x: looked, not read. Formulas' second piece is written on its branch (motion_path.py, 16:16 to 16:22) but not
  yet posted; research vectors' s11 to s16 are in progress. Both are read when posted, as the order says.

## Research vectors' PATH.md, second whole piece (posted 16:49, research-vectors f6732e6a), checked 17 Dec 17:1x
### Steps
- **Section 2 restated as asked** (order needs a state with memory). Taken.
- **Section 11, the worth of an arrival = d(t−) × p(t−):**
  - "An arrival gives d(t−) nats about home": right, if the arrival is taken as certain evidence of home.
  - "The share of that information the listener had anticipated is p(t−)": **this is a choice, not a step.** p is the
    chance that the next event is home, a probability; the share of information already in hand at t− would be
    d(t−) − d_after-expecting, in nats. Their product d × p is the expected information gain of a confirmation *if*
    one reads the reward as "information that came when expected". Say it is a modelling choice beside F5, not derived
    from F5.
  - **The geometric mean across parts** is the right form for "every part pointing home at once" (one part at zero
    takes it to zero); the arithmetic mean is kept in the code as `together=False`. Fine.
  - **The best-spacing carry-over** holds if d(L) saturates as the loop's area did; it is asserted from the leak, not
    shown for d itself. A line of arithmetic would close it.
- **Section 12's retransition law** (log(δ/ρ)/δ steps) and **section 13's** power-law result I take as the page states
  them; they are not part of P2 and are not checked here.
### P2 on the path yardstick (adapter measures/rv_P2_adapter.py; written before the run)
- **The yardstick was amended first (T9 iii):** a count of returns home is a count of returns; P2 is a sum over home
  arrivals, so the number of home-chord onsets is added to T9's regression. Prompted by the page, before any reading.
- **Clone test settings, cut for time and said:** 40 seeds, 150 steps × 20 candidates (one reading 0.01 s).
- **Their expectations** (module head): T1 to T8 met; T9 at risk, met narrowly; T10 met on most songs, not every one;
  T11 fails on chord motion and home-chord share.
- **Mine:**
  - T1 to T6 met. One risk: arrivals are home chords on a downbeat counted from the first sound, and my songs'
    lines do not always start on a bar, so some songs will have few or no arrivals and read 0 under most changes.
    If so, T1 to T6's "0.9 of songs moved" fails on those.
  - T7 and T8 exact.
  - **T9 fails on (iii)**: a sum over home arrivals is mostly their number. I give it 0.6.
  - **T10 fails**, as they say (not every song).
  - **T11 fails on home-chord share or chords a beat**, as they say.

### P2's first reading (measures/rv_P2_output_unaligned.txt; 6 minutes) — stands as made
- **Fails T1 to T4 and T6** (songs moved: 0.58, 0.74, 0.76, 0.86, 0.71; 0.9 asked). T5 met (all-home chords).
- T7 and T8 exact. **T9 met**, including the new (iii): return counts and home arrivals explain 0.21 (my 0.6 for a
  fail was wrong).
- **T10 fails:** damage lowered it on 0.42.
- **T11 read, not void** (median climb 10.5): fails mark 3 (a seed's two ends apart on 0.53, top ten 0.26 against D0
  0.33) and mark 4 on form (0.42). Chord motion 0.83 and home-chord share 0.93 kept their spread; their expectation of a
  fail there did not hold.
- **The cause of most of it is my generator, not P2.** A third of the songs (0.34) had no home chord on a downbeat, so
  P2 read 0 on them under every change and under damage. The lines drifted across the bar. Mended (PATH_YARDSTICK
  amendment 17:3x): lines now fill whole bars. With that, no song lacks an arrival (median 7).
- Both path quantities are read again on the mended songs, beside the first readings, not in their place.

### V and P2 read again on the mended songs (lines in whole bars; mark 4 skips parts with no seed spread)
Outputs: measures/rv_path_V_output.txt and rv_P2_output.txt (the first readings kept as *_unaligned.txt).

| | V (JOURNEY + PULL) | P2 (arrival worth) |
|---|---|---|
| T1 sections shuffled | **fails** (0.05 s; 0.88 moved) | **fails** (0.05 s; 0.74 moved) |
| T2 lines shuffled | met (0.16 s; 0.95) | **fails narrowly** (0.11 s; 0.89) |
| T3 backwards | met (0.77 s) | met (0.35 s) |
| T4, T5 harmony | met | met (1.05 s; 5.05 s) |
| T6 rhythm | met (0.72 s) | met (0.22 s) |
| T7, T8 exact | exact | exact |
| T9 not a count | met (R² 0.13; with home arrivals 0.15) | met (0.27; with home arrivals 0.43, near the 0.5 line) |
| T10 damage lowers | **fails** (0.42) | **fails narrowly** (0.94; pitch alone 0.37, lengths 0.95, chords 0.49) |
| T11 clone test (40 seeds; V 50 × 8, P2 150 × 20) | read (climb 14.5): **fails mark 4 on form (0.18)** | read (climb 48): **fails mark 4 on form (0.15)** |

**What the two readings say together, and with MOTION's own reading:**
- **Section order is nearly unseen.** On songs in whole bars, each section closes at home, so the store is empty between
  sections and shuffling them moves either measure by a twentieth of the spread between songs. MOTION's page names the
  same limit ("the journey of journeys is not yet in P"). It is now shown on two measures from two mathematics.
- **Every path measure read so far lets literal returns dissolve when climbed** (form's spread: MOTION 0.0, V 0.18, P2
  0.15). A quantity of distance from home and the way back does not ask whether a line comes back as itself. The other
  parts keep their spread; P2 even widens chord motion and home-chord share.
- **P2 nearly tells a song from its scramble (0.94), but not by the tune:** scrambling pitches alone lowers it on only
  0.37 of songs. The tune enters P2 only through the note before each arrival.
- **V does not tell a song from its scramble** (0.42), as the first reading said.
- The mended songs changed V's T1 from a narrow pass to a fail and P2's T1 to T6 from fails to mostly passes. The
  generator matters, and bar-aligned songs are the fairer ground.
