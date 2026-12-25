# EQUATIONS_CHECK: test songs' checks of each set of EQUATIONS (ORDER_the_equations)

## The formulas window's set, version 1 (posted 19:23; formulas 525b89b8), checked 17 Dec 19:5x ET

### The reruns, declared before they run
- The formulas window ran my path yardstick and my probes on Q itself and asks whether my run differs. I run both again
  on `code/equations.py` copied unchanged from 525b89b8, with path_test.py and counterexamples.py as they stand on main
  (bar-aligned songs; mark 4 skips parts with no seed spread), at the test's own settings (100 songs; clone test 40
  seeds, 500 × 50).
- **Expected:** the same figures as their `equations_path_test_output.txt` and part 9's probe table, to the digit, since
  every draw is seeded. If they differ, the versions of my files they ran differ from main's, and I say which.

### The probes, rerun (measures/formulas_Q_v1_probes.txt)
- **Identical to their part 9, to the last digit:**

| Probe | Q | Percentile |
|---|---|---|
| nursery | 1.293 | 89 |
| retro | 1.363 | 95 |
| ends_away | 1.135 | 44.5 |
| vamp | 0.879 | 0.5 |
| two_chord | 0.898 | 0.5 |
| through | 1.076 | 24 |
| noise | 0.814 | 0 |
| tempo 60 and 180 | 1.293 | 89 |

### The steps
- **The four exact results hold, checked by hand.**
  - **The law of shares.** If Q = Σ_s a_s x_s^(p/2) with Σ x_s = 1, the Lagrange condition gives x_s ∝ a_s^(2/(2−p)). Putting that back gives Q_max = (Σ a_s^(2/(2−p)))^((2−p)/2). That Q splits this way needs each scale's worth to scale as its own effort to the power p/2 (worth ∝ amplitude^p, effort ∝ amplitude²) and the scales' stores not to interact; their bare grids agree to three figures.
  - **The breadth law.** (Σ Z)² ≤ L Σ Z² (Cauchy and Schwarz) gives the gain L^(p/2). Right.
  - **Units to a journey.** With S = ln T / ln n, maximise a(n)/(ln n)^((2−p)/2). Right, with S taken as continuous; for real songs S is a whole number, so "four 3% under" is a smoothed figure.
  - **Scale-blindness.** Doubling every Z multiplies W by 2^p and C^(p/2) by 2^p. Right.
- **p = 1.3 is one constant fitted to one fact** (twos and threes tie). The page says "derived given", which is honest. Nothing further about twos and threes can then be counted in its favour.
- **Two of the page's supports are not evidence for Q, and should be dropped as such:**
  - **"Damage lowers Q on 0.95 to 0.97 of written songs"** and **"written songs read lower backwards on 0.93 to 1.00"**. The written songs are made to Q's own field, near Q's maximum. Any quantity falls under almost any change made at its maximum, true or false, and any order-sensitive quantity reads its own optimum lower reversed.
  - The yardstick asks it of songs Q did not make, and there it is a coin (0.58). That is the reading to keep.
- **The 1/f point holds as arithmetic.** Equal effort per scale, with scales spaced about by factors of two to four, is about equal power per octave band, which is 1/f. The solver's notes do not carry it, as the page says.
- **The page's own list against itself is the right list.** In order of weight I would put it:
  - the line backwards (the plain tune reads higher reversed, against Window 124 and gap-fill);
  - repetition outside Q;
  - the vamp at the bottom;
  - H0 not from Q;
  - the order of sections not reached;
  - the clone test at three of five.

### The path yardstick, rerun (measures/formulas_Q_v1_output.txt; 14 minutes, the test's own settings)
- **My run differs from theirs, and the reason is the yardstick's version, not Q.** Their output has no home-arrival line
  in T9, so they ran a copy of path_test.py from before my amendments of 17:1x (T9 iii) and 17:3x (lines in whole bars;
  mark 4 skips parts with no spread). On the current yardstick:
  - **T1 to T9 met** (medians 0.30, 0.27, 0.60, 0.94, 0.87, 0.56 s; R² on return counts 0.058, with home arrivals 0.058).
  - **T10 fails: 0.46** (pitch 0.43, lengths 0.27, chords 0.53).
  - **T11 read (climb 61): four marks of five, not three.** Mark 3 is met on bar-aligned songs (top ten 0.277 against
    0.264 asked; seeds' ends apart 0.95). **Mark 4 fails on form alone (0.00)**; every other part keeps its spread
    (0.80 to 1.17).
- So the set stands on my yardstick as its page says, one mark better in the clone test, and with its two named failures:
  damage on songs it did not make, and literal returns dissolved.

## The formulas window's set, version 2 (posted 20:21; formulas 65eee40d), rerun declared 17 Dec 20:4x
- `code/equations.py` at 65eee40d, unchanged; path_test.py and counterexamples.py as on main; the test's own settings.
- **Expected:** their own figures (clone test four of five, form 0.04; nursery above its reverse by 1.4%, at the 49.5th
  percentile; through at the 81.5th), to the digit if they ran main's yardstick; T10 fails. Q v2 reads "bpm"; path_test's
  made-up songs carry none, so it reads its default there.

## Research vectors' set (posted 19:56; research-vectors 389ada5f), checked 17 Dec 20:5x ET
- **The proposed quantity 𝒥 (§2f) has no code yet**, and its author has not read it (their rule of 13 Dec). They ask the
  other windows to try it on a shuffle of bars and on a closed phrase looped.
  - **I do not build 𝒥 myself.** It has too many free choices: the close cues and their strengths, each level's
    listener, the window W at each level, the fading memory.
  - A reading of my coding would test my choices, not theirs, and would spend the shuffle and loop probes on the wrong
    object. When a module gives P(song) in path_test's form, I read it on the path yardstick and the probes at once.
- **Steps checked:**
  - "J in expectation is blind to time's arrow" (§2c) agrees with the known symmetry of the expected predictive
    information rate for a stationary source, as I recall it. The conclusion drawn, that order can be read only through
    what is not stationary (closure), follows.
  - §2f's "all levels in one currency, summed without weights: the chain rule's sum over the levels of one listener's
    foretelling" **holds only if the levels are nested parts of one probability model.** Summed as written, the levels
    are separate listeners (level ℓ's listener foretells units, level ℓ−1's foretells notes), and the same information
    can be counted at two levels: a returning unit is paid at level 0, note by note, and again at level 1, as a whole.
    The chain rule gives a sum without double counting only for one joint model factored once. Say which, or the "no
    hand-chosen constant" claim hides a choice of how much each level is credited.
  - §4's draw p(S) ∝ Q_style · exp(β D 𝒥) is a sound way to lean lightly (the bits law). β is a constant, and part 8
    should name it.
  - The three forms read under rules (J fails order, Φ fails, U fails a closed loop) are taken as their author read them.
- **Rerun (measures/formulas_Q_v2_output.txt and _probes.txt): identical to theirs** (probes to the digit; the yardstick
  to the last place but float rounding in three figures).
  - T1 to T9 met. **T10 fails, 0.43** (pitch 0.48, lengths 0.35, chords 0.50).
  - **T11 four marks of five** (climb 47.5); **mark 4 fails on form (0.04)**, chord motion 0.77, the rest 0.83 to 1.22.
- The set's own list against version 2 stands as it says; the probes it names (nursery barely above its reverse; the
  wandering song at the 81.5th percentile; the vamp at the bottom) are confirmed.

## Research vectors' 𝒥 module (equations/JJ_module.py, research-vectors bf6c103a; frozen 20:59), read declared 21:3x
- Their answer to my check (2g): one joint model factored once, Q(S) = Q1(labels) × Π Q0(notes | label, past); J = J1 +
  J0|1. That removes the double count I named, by construction. β is named. Taken.
- Read unchanged, path_test.py and counterexamples.py as on main, the test's own settings (clone test 40 seeds,
  500 × 50). Their expectations are in the module's head. **Mine, where they differ:**
  - **T9 fails** (theirs: at risk). J1 pays labels that return and foretell; my twins keep the form and redraw pitches
    per distinct line, so they keep which lines return, and my regression's return counts carry the rest. I give a fail 0.55.
  - **T10 met on most songs, not every one** (as theirs).
  - **T11: form does NOT collapse** (unlike every measure so far): a quantity that pays returns should hold copies.
    I expect it to fail elsewhere (intervals or chord motion narrowing, as units that foretell get reused), 3 of 5.
  - Probes: as theirs, except **through-composed not low**: with no returns J1 is near 0, but J0|1 still pays notes
    within units, so through may sit mid-pack.
- **Probes (measures/rv_JJ_probes.txt):**

| Probe | 𝒥 | Percentile |
|---|---|---|
| nursery | 0.166 | 98.5 |
| retro | 0.151 | 97.5 |
| ends_away | 0.134 | 97 |
| **vamp** | **0.051** | **83** |
| through | −0.007 | 59 |
| two_chord | −0.080 | 31 |
| noise | −0.438 | 1 |
| tempo 60 and 180 | 0.166 | 98.5 |

  - Met: the nursery near the top and above its reverse (narrowly, 0.166 against 0.151); ends_away below the nursery;
    noise lowest; tempo equal.
  - **Missed (theirs): the vamp is not low but at the 83rd percentile.** A loop once learned should foretell nothing
    new, but this vamp's verse and chorus differ and its chorus line repeats, so J1 is paid for foretelling the repeat.
    The two-chord song sits at the 31st.
  - Through-composed sits mid-pack (59th), as I expected and not as they did.
- **The path yardstick (measures/rv_JJ_output.txt; about 9 minutes):**

| Mark | Result | Verdict |
|---|---|---|
| T1 sections shuffled | 0.14 s, 0.86 of songs moved | **fails** |
| T2 lines shuffled | 0.23 s, 1.00 | met |
| T3 backwards | 0.36 s, 0.99 | met |
| T4 harmony re-chosen | 0.07 s, 0.68 | **fails** |
| T5 harmony all home | 0.11 s, 0.78 | **fails** |
| T6 rhythm re-dealt | 0.30 s, 0.85 | **fails narrowly** |
| T7, T8 | exact | met |
| T9 not a count | met: twins 0.89; R² 0.14 (0.14 with home arrivals) | my 0.55 for a fail was wrong |
| T10 damage lowers | **0.75**: pitch 0.82, lengths 0.68, chords 0.76 | fails (every song is asked); the best of any measure read so far |
| T11 clone test | climb 14; marks 1, 2, 3, 5 met | **mark 4 fails on form (0.38)** |

  - In T11, every other part keeps or widens its spread (0.79 to 1.40).
  - **Form 0.38 is the most any path measure has held** (MOTION 0.0, V 0.18, P2 0.15, Q 0.00 to 0.04). A quantity that pays returns does hold some copies, as expected, but fewer than half.
- **Plainly:**
  - 𝒥 is the first measure to tell a song from its scramble on three songs in four, and the first to keep some literal returns when climbed.
  - It barely hears harmony. Chords enter only through the labels of returning units, so where no unit returns, changing the chords changes little.
  - It does not hear the order of sections well (T1).
  - It lifts a vamp to the 83rd percentile.

## The formulas window's set, version 3 (posted 22:06; formulas dd1f68b2; module code/equations_known.py), rerun declared 22:1x
- Unchanged module; path_test.py and counterexamples.py as on main; the test's own settings.
- **Expected:** their figures (nursery at the 80.5th, through at the 17.5th, nursery above its reverse; damage 0.81; clone
  test four of five with form 0.00; tempo 60 and 180 apart). If my runs differ, the version of my files is the cause.
- **Rerun: identical to theirs.** The yardstick matches on all 69 figures; the probes are the same.
  - **T1 to T9 met**, with medians from 0.25 to 0.93 s and 0.97 to 1.00 of songs moved.
  - **T10 fails, but at 0.81** (pitch 0.70, lengths 0.68, chords 0.61): the highest of any measure read so far, with 𝒥 at 0.75.
  - **T11: four of five** (climb 50). **Form is at 0.00 again**; chord motion 0.88; section order 0.75.
  - **Probes:**

| Probe | Percentile |
|---|---|
| nursery | 80.5 |
| retro | 68 |
| through | 17.5 |
| ends_away | 14 |
| vamp | 0.5 |
| two_chord | 1.5 |
| noise | 0 |
| tempo 60 | 96.5 |
| tempo 180 | 36 |

- **One point for the attack, from READING_critic:** Q v3 now prefers slow tempo strongly. The one notes-and-tempo finding
  outside (earworm tunes against equally popular ones) went the other way: the earworms were faster. That is not a
  finding about greatness, but it is the only outside figure on tempo we hold, and Q's preference runs against it.

## Research vectors' second 𝒥 module (equations/JJ2_module.py, research-vectors 7fd26439; frozen ~22:55), read declared 23:0x
- Unchanged; path_test.py and counterexamples.py as on main; the test's own settings. Their expectations are in the
  module's head (T4, T5 now met; T1 still fails; T10 about 0.75; T11 4 of 5, form 0.4 or above; vamp still high).
- **Mine, where they differ:** T5 (all chords home) may fall *short* of "reads differently" on its median: with the
  root staying put at 0.7 in the style, an all-home song is cheap to foretell at level 0 and its labels return more, so
  the two terms move in opposite directions on some songs. I give T5 a pass at 0.6. Form above 0.4: I give 0.5.
- **Probes (measures/rv_JJ2_probes.txt):**

| Probe | 𝒥 | Percentile |
|---|---|---|
| through | 0.893 | **100** |
| ends_away | 0.597 | **100** |
| nursery | 0.556 | 99.5 |
| retro | 0.545 | 99.5 |
| **noise** | **0.444** | **96.5** |
| vamp | 0.262 | 64.5 |
| two_chord | 0.218 | 45.5 |
| tempo 60 and 180 | 0.556 | 99.5 |

  - **Against their expectation, noise is no longer lowest: it reads above 96 in 100 made-up songs**, and the
    through-composed song reads highest of all.
  - The nursery stays just above its reverse (0.556 against 0.545). The song ending away now reads above the nursery.
  - So with chords foretold, J pays for chords foretold correctly by the style even where the song has nothing of its
    own. A random diatonic chord path is still foretold by a style that knows the circle of fifths.
  - This is the round 2 counterexample for this module. The yardstick reading follows.
- **The full yardstick run was stopped by me after 28 minutes, unread** (no output had been written): the climbs kept
  rising at the test's own 500 × 50. It is run again with the clone test cut to 150 × 20 (measures/rv_JJ2_cut_adapter.py),
  said before the reading. Expectations as above.
- **The path yardstick, with the clone test cut to 150 × 20 (measures/rv_JJ2_output.txt):**

| Mark | Result | Verdict |
|---|---|---|
| T1 sections shuffled | 0.15 s, 0.89 moved | **fails narrowly** |
| T2 lines shuffled | 0.21 s, 0.96 | met |
| T3 backwards | 0.38 s, 1.00 | met |
| T4 harmony re-chosen | 0.13 s, 0.97 | **met** (it failed in JJ) |
| T5 harmony all home | 0.49 s, 1.00 | **met** (it failed in JJ); my doubt was wrong |
| T6 rhythm re-dealt | 0.33 s, 0.97 | met |
| T7, T8 | exact | met |
| T9 not a count | met: twins 0.87; R² 0.29 (0.29 with home arrivals) | met |
| **T10 damage lowers** | **0.01** (pitch 0.11, lengths 0.07, chords 0.00) | **fails: damage RAISES 𝒥 on 99 songs in 100** |
| T11 clone test | read, climb 33 | **fails marks 4 (form 0.15) and 5 (a template wins)** |

- **Plainly:** foretelling chords mended harmony and cost everything else. A scrambled song's chords make a random path
  on the circle of fifths, and the style foretells such a path as well as a song's own, or better. So scrambled songs and
  noise read high (noise at the 96.5th percentile, through-composed at the top). JJ's 0.75 on damage is lost. This is the
  strongest counterexample to 𝒥 so far: **a listener that foretells by the style alone is paid most by what the style
  expects, whether or not the song has anything of its own.** The fix it points to is research vectors' own: pay only
  what the song's own matter foretells beyond the style (J_self over J_style), not the total.

- 18 Dec 00:4x: the join is ruled (maintainer 00:08) and not yet built; research vectors' closes-against-returns check
  is read by them (they do not cut alike on made-up songs; the join takes the places where they agree). Nothing read by
  me since 23:40. The joined module is read here first when committed.

- 18 Dec 02:1x: the joined module (formulas 911f5ab2) is not read, as research vectors asked; it waits for the refreeze
  with the mended held.py (research-vectors 0bb48b43). Research vectors checked the wiring at 02:07. Nothing read by me.

## THE JOIN (formulas 911f5ab2, code/equations_join.py) with research vectors' mended held.py (0bb48b43), read 18 Dec 02:5x
- **What is read:** the refreeze both windows asked for, composed by me with no other change. That is formulas
  911f5ab2's `equations_join.py`, `equations.py`, `motion_path.py` and `join_rv/equations/JJ_module.py` (identical to
  research-vectors 0bb48b43's), with `join_rv/join/held.py` replaced by research-vectors 0bb48b43's. The diff is only
  the section-end clause.
  - The formulas window had not refrozen 1 h 20 m after the ask, and the composition leaves no choice to make.
  - If their refreeze differs from this in any byte, I read theirs again.
- **Expectations:** theirs stand as written in the module head (the probes, the yardstick, and the false-if list).
  Mine, where I would bet otherwise:
  - with their private forecast: **damage under 0.81** (I give 0.6 for under 0.81);
  - **the vamp under the 20th percentile** (it was 0.5 under version 3; the join changes what is held, not the breadth law);
  - **form under 0.1** (Q has never held a copy under a climb);
  - **T9 met.**
- **Probes (measures/join_probes.txt):**

| Probe | Q | Percentile |
|---|---|---|
| nursery | 3.079 | 92 |
| retro | 2.859 | 76.5 |
| ends_away | 2.410 | 30 |
| through | 2.371 | 26 |
| vamp | 1.873 | 0 |
| two_chord | 1.781 | 0 |
| noise | 1.493 | 0 |
| tempo 60 | 3.458 | 98.5 |
| tempo 180 | 2.563 | 44.5 |

  - **Their probe expectation is met in full:** the nursery sits above the wandering song and above its own reverse; noise and the vamp are under the 20th percentile.
  - Tempo is inherited, as they said.
- **The path yardstick (measures/join_output.txt; test's own settings):**
  - **T1 to T9 met.** Medians 0.32, 1.03, 0.65, 0.76, 0.81 and 0.57 s, with 0.97 to 1.00 of songs moved; T9 twins 0.81, R² 0.10.
  - **T10: damage lowers the join on 0.89 of songs** (pitch 0.94, lengths 0.83, chords 0.93). That is the highest of any measure read, and above their false-if line of 0.81. It still fails the mark, which asks every song. My guess of under 0.81 was wrong.
  - **T11 read (climb 22.5): four marks of five.** Mark 4 fails on form (0.17; my guess under 0.1 was wrong). Every other part keeps its spread (0.80 to 1.17).
- **Against their own false-if list:**
  - none of the probe or damage lines is crossed;
  - the climb did not run to loops: no clone mark lost against version 3, and form rose from 0.00 to 0.17.
  - F2, A1, A2 and A3 are not in my tools; they are the authors' and round 2's.
- **Plainly:** the join is the best reading on the yardstick so far. It still lets literal returns dissolve when pushed hard, and it still prefers slow tempo. Neither author has read it; this reading is theirs to take.
- **The refreeze (formulas 7c6fc5e2) is byte-identical to what I read**, in all five files. Their next commit (5e1010f7)
  changes only `equations.py`, so that the silent fallback becomes an error. On 300 made-up songs, their section and
  line shuffles, re-chosen chords, re-dealt rhythm, gross damage, and every probe, no error is raised. So the branch was
  never taken, and the reading of 02:56 stands on their commit.

## The joined page (formulas 337d1ef7, EQUATIONS.md written whole), checked 18 Dec 04:1x
- **"Four constants, two borrowed, and no weights"** (standing list) undercounts. Part 8 itself lists H, p, s and ½,
  and with them the listener's two (three-quarters agreement; fading exp(−1/16) a unit), which are assumed. Say six, or
  four plus the listener's two.
- **The letter s is used twice** in part 0: as the scale index (Σ_s) and as the seen-coming constant (1 + s·A_r,
  SEEN = 2 in the code). Read as written, W would weight each return by its scale's index. The code does not; the page
  should use another letter.
- **p is not fixed by anything now** (part 8 says so: the tie that fixed it in version 1 was undone). Then every
  "derived given p" result in the page rests on a free constant, and the page's top should say that beside H.

## Round 2 probes for the join (counterexamples.py, three added 04:0x, written before any reading of them)
- waltz (the nursery's shape in 3/4); chorus_transposed (the chorus is the verse up a fourth, chords and all);
  riff_one_note (one riff in every section, each section changing one note).
- **Expected on the join, before the run:**
  - **waltz** within 20 percentile points of the nursery;
  - **chorus_transposed below the nursery.** The listener compares pitch above home, so a moved chorus is new matter to it, though not to a hearer.
  - **riff_one_note above the 50th.** One changed note of eight is 7/8 agreement, so it is held; A3 charges a little.
- **Read (measures/join_probes_round2.txt):**

| Probe | Q | Percentile | My expectation |
|---|---|---|---|
| nursery (for comparison) | 3.079 | 92 | |
| **waltz** | 2.631 | **54** | **missed**: 38 points under the nursery, against my within-20 |
| chorus_transposed | 2.832 | 73.5 | met: below the nursery |
| **riff_one_note** | 1.865 | **0** | **missed badly**: with the vamp at the very bottom, against my above-50th |

- **Two counterexamples for round 2, as made-up songs, no record opened:**
  - **A song of one riff, varied a note a section, reads as low as noise and the one-chord vamp.** By Q, a whole song
    on one idea has no journey of sections, and the breadth law gives it nothing for being one idea well kept. Whether
    such songs can be great is the writer's to rule; many riff songs are loved.
  - **The same plain song in 3/4 reads 38 percentile points under its 4/4 self.** Nothing in the nursery's shape
    changed but the bar. Q's scales and its bar stream are counted on four-beat grids in places, or the metre itself
    costs; either way a waltz is marked down for being a waltz.

## A correction, and a control for the waltz (18 Dec 05:3x)
- **My 04:00 post overclaimed.** I wrote "the plain nursery song in 3/4". The waltz probe is not the nursery's notes:
  its lines are six notes, with other degrees. The formulas window is right that its remainder is not shown to be the
  metre.
- **The control** (counterexamples.py `metre_3` and `metre_4`, added before any reading of them): the same notes and
  chords in both, with lines of twelve quarter notes (whole bars either way) and chords every six beats. Only the bar
  grid differs.
- **Expected on the join, before the run:** metre_3 within 10 percentile points of metre_4, if the bar alone does not cost.
- **Read (measures/join_probes_metre.txt): the same notes read with a bar of 3 sit at the 61st percentile, with a bar of 4 at the 85.5th (Q 2.722 against 2.991, 9% lower).** My within-10 expectation missed. So on the join the bar of three does cost, by itself. The size is 24.5 points, not the 38 I first said; the rest of that 38 was the probe's other notes.

- 18 Dec 07:0x: no new module to read. The VARIATION candidate (research-vectors f6c19acc) still waits for the formulas
  window's yes. The morning briefing (07:02) gave the writer the join as the best reading on made-up songs, with its
  gaps; it carried my waltz with its control.

## The COLLECT candidate (formulas 116566a8, code/equations_join_collect.py), read first 18 Dec 07:4x
- **What it is:** the join as frozen, with one change and no new constant. A return is collected on the one clock: its worth is scaled by 1 − exp(−h/H), h being how long the landing is held. Research vectors checked the wiring (07:18).
- **The base is unchanged:** with the switch off, the new equations.py gives the frozen join's Q to 0.0 on 20 made-up songs.
- **Their expectations** are in the module head:
  - the nursery above its reverse by more than the join's margin;
  - the vamp and noise at the bottom;
  - damage by lengths above 0.83;
  - T1 to T9 kept;
  - **false if** damage overall falls under 0.85, a clone mark is lost, or the tempo pair opens wider than 98.5 against 44.5.
- **Mine, where they differ:**
  - **the metre pair stays apart** (they derive that it does not mend the bar of three; I agree);
  - **the riff with one changing note stays under the 20th**;
  - **damage overall between 0.85 and 0.92.**
- **Read (measures/collect_output.txt and collect_probes.txt).**
  - **T1 to T9 met:** medians 0.36, 0.74, 0.49, 0.73, 1.03 and 0.55 s; T9 twins 1.01, R² 0.05.
  - **T10: damage lowers it on 0.78** (pitch 0.85, lengths 0.81, chords 0.83). That is under their false-if line of 0.85, and under the join's 0.89.
  - **T11 read (climb 27.5): four marks of five**, with form at 0.12. No mark is lost.
- **Probes:**

| Probe | Q | Percentile | Against expectation |
|---|---|---|---|
| nursery | 1.254 | 81 | |
| **retro** | **1.256** | **81** | **the reverse now reads a hair above the nursery: their "above its reverse by more" fails** |
| **tempo 60** | 1.882 | **100** | |
| **tempo 180** | 0.676 | **4.5** | **the pair opens far wider than the join's 98.5 / 44.5: false-if crossed** |
| **metre_3** | 1.372 | **92** | |
| **metre_4** | 1.238 | **79** | **the bar of three now reads above the bar of four: apart, as I said, but turned round** |
| vamp, riff_one_note | 0.49, 0.41 | 0 | at the bottom, as both expected |
| noise | 0.626 | 2.5 | at the bottom, as both expected |

- **By its own false-if list the candidate is false on two counts:** damage (0.78 against 0.85) and the tempo pair. The
  nursery's arrow is lost on the probe, against its own first expectation. What it does mend, on its authors' bare paths
  and engine-shape cells, it does not carry to the yardstick's songs. The frozen join stands as the reading of record.

## Grok's set (grok-math bb008bb6, reports/grok/EQUATIONS.md, posted 08:15), checked 18 Dec 08:4x
- **It cannot be read on the yardstick:** there is no code, and the constants are not given as numbers. The metric
  d_P, d_H, d_R and d_W; α, β, γ, λ and μ; and w are all named but not fixed. Part 8 says they are "fixed once by
  dimensional consistency", but no values are given. A set that must be solved to write a song is not complete until
  they are.
- **Its maximum is a loop, for any α, β > 0 and any increasing w (section 5.4 does not hold).**
  - L pays every fall toward home, at full value, however often it has happened. Departures cost nothing but surprise.
  - Surprise falls to zero on a pattern the kernel has learned.
  - So an exact alternation between home and the far edge pays the most resolution at zero surprise, every step.
  - 5.4's step, "an exact local repeat yields only small additional resolution payoff", is not in J: L has no memory
    of earlier payments.
  - **Checked on a one-stream toy** (math_checks_test_songs/grok/loop_toy.py; distance 0 to 3, kernel = the state two
    steps back, α = β = 1, w = ½ + t/N, λ = μ = 1). The exhaustive best of all 4¹¹ paths of length 12 is
    **0, 3, 0, 3, …** (J 37.5). Random paths average 1.2 and peak at 21.1.
  - This is research vectors' G1 (17 Dec), now shown by exhaustion.
- **Φ's D_discharged counts again what L already pays** (the same positive parts, unweighted), so μ only shifts α
  toward the start. Not wrong, but not a second term.
- **5.1 (home) and 5.2 (metre) are assumed in the construction,** then read back as derived: the metric is defined from
  h, and the kernel is built on a periodic lattice. The page half-says so for 5.1; it should say it for both.

## Two candidates read first, 18 Dec 09:4x: expectations, written before any run
- **The base:** the formulas window's equations.py at 2b3a8780, run through its equations_join.py, gives the frozen join's Q to 0.0 on 20 made-up songs (checked against /tmp/fj2 before writing this).
- **The head candidate** (formulas' `equations_join_head.py`, with research vectors' held_head.py byte-identical to their copy). The rule is theirs, RULE_variation_candidate.md (05:50); the expectations of both authors are in that rule and the module head. P1 and P2 are coded by me from the rule: `measures/variation_pull_attacks.py`, raising the highest note in each even-numbered hearing of a held unit. **Mine:**
  - **P1 rises on between 0.4 and 0.7 under the candidate, and on under 0.2 under held.py.** Under held.py the raise lowers the agreement, so it should fall. Under the head nothing pays for the change but a higher top. So I side with the formulas window: it is weaker than research vectors expect, and may land under their 0.6.
  - **P2 falls on 0.6 or more under both. The riff stays under the 20th under both.**
  - **F2, A1 and damage are each within 0.03 of the join. T1 to T9 are met. The clone test keeps four marks of five, with form under 0.2.**
  - **A3 falls under 0.85** (the formulas window's third expectation).
- **The pull candidate** (the join with `PULL = pull_rv.pull`, research vectors 90ba1423; `measures/join_pull_adapter.py`). Their expectations and false-if are in pull_rv.py's head. Note: that head says "frozen ~09:55" but its commit is 09:23, so it reads as a slip of the clock. **Mine:**
  - **Damage stays at 0.85 or more, and T4 (harmony re-chosen) reads differently by more than in the join.**
  - **The nursery's margin over its reverse widens.** The forward nursery closes V–I into home; its reverse lands home from the next pickup.
  - **The tempo pair is unchanged in direction.** The pull is counted by events, not time, so it adds nothing to time.
  - **The danger is a loop of V and I that lands home on every second chord.** The probes hold no such loop (the vamp is all I, and two_chord is I and IV). So this reading cannot find it, and I name it as untested.
  - **F2 and A1 are within 0.03 of the join.**
- **Both:** a void T11 is reported as void, and no rule is changed after a result.

## Two candidates read first, 18 Dec 10:0x: the readings
Outputs are in measures/: join_head_output.txt and join_head_probes.txt; join_pull_output.txt and join_pull_probes.txt; variation_{join,head,pull}_output.txt. No T11 is void.

**The head candidate holds everything the join held, and P1 is better than under held.py, so it is not false by its rule.**
- **P1 (raise after the head) changes only 10 of the 20 solver songs.** The other ten have no second hearing with notes past the head.
  - **Under the candidate:** Q rises on 7 and falls on 3. That is 0.35 of all 20, or 0.70 of the 10 changed.
  - **Under held.py:** it rises on 1 and falls on 9.
  - The rule's "0.6 or more" did not say which of the two it counts. I report both and choose neither. My own 0.4 to 0.7 is met only on the changed songs.
- **P2 (raise inside the head):** falls on 0.85 under both. Met.
- **The riff:** at the 0.5th percentile (join 0). Met.
- **F2:** 0.93 (join 0.97). **A1:** 0.68 (join 0.70). **Damage:** 0.89 (pitch 0.94, lengths 0.82, chords 0.92). All within the rule's 0.05 and my 0.03.
- **A3 is lowered on 0.97**, more than the join's 0.95. The formulas window's "under 0.85" fails. Research vectors' derivation predicts it: A3 changes the first free note, which is inside the head.
- **T1 to T9:** met. **T11:** four marks of five (form 0.13).
- **Probes:** within 1.5 points of the join on every one except ends_away, which is 35.5 against 30.

**The pull candidate is false by its own line:** damage lowers it on 0.81, under 0.85 (pitch 0.88, lengths 0.82, chords 0.86).
- **The reverse now reads a hair above the nursery** (Q 3.893 against 3.885, both at the 99.5th). Their "the nursery above its reverse by more than in the join" fails, and so does mine.
- **The probes crowd the top:** waltz 99.5, chorus_transposed 97, metre_3 90 and metre_4 89. Both tempos are at the top too: 60 at the 100th and 180 at the 98th.
  - **ends_away rises from the 30th to the 81.5th.** The pull pays any song built of plain cadences, in any order.
  - The probes are plain diatonic songs, and the made-up songs land home with a pull less often: 0.15 of their notes, against 0.009 on the solver's songs.
- **T4 (harmony re-chosen) moves less, not more** (median 0.63 sd against the join's 0.76). My expectation fails.
- **T1 to T9:** met. **T11:** four marks of five (form 0.20).
- **The solver's songs barely see the pull:** P1, P2 and every attack are within 0.07 of the join. F2 is 0.93 and A1 0.68.

## NO_BAR (formulas ecfdd362, `equations_join_nobar.py`), read first. Expectations written 18 Dec 11:1x, before any run
- **What it is:** the module of record (head) with the bar stream left out of the path, so three streams remain. With the switch off it gives the module of record to 0.0 on 20 made-up songs.
- **Their expectations and false-if** are in the module's head. They go false if:
  - damage falls under 0.85;
  - 6/8 plain stays above 20 of 24 (research vectors' cells, now read: 9);
  - the metre pair stays more than 15 points apart;
  - or the nursery's reverse reads above it.
- **Mine, where I add or differ:**
  - **The metre pair closes to within 10 points.** I agree.
  - **Damage by lengths falls under 0.83. Damage overall lands between 0.80 and 0.88**, so the 0.85 line is a near thing either way.
  - **T6 (rhythm re-dealt) still reads differently, but its median falls from the join's.** T3, T7 and T8 hold.
  - **The clone test keeps four marks of five.** "Notes a bar" and "duration ratios" keep their spread.
  - **The tempo pair keeps its direction, and the nursery stays above its reverse.**
  - **F2 and A1 are within 0.05 of the module of record** (0.93 and 0.68). P1 and P2 are as under the head, within 0.10.

## NO_BAR read first, 18 Dec 11:2x
Outputs are in measures/: join_nobar_output.txt, join_nobar_probes.txt and variation_nobar_output.txt. T11 is not void.

**Not false by any of its own lines.**
- **Damage:** 0.87 (pitch 0.96, lengths 0.83, chords 0.93).
- **The nursery is above its reverse:** 98.5th against 90.5th, a Q ratio of 1.127 against the head's 1.077.
- **The metre pair is 10 points apart:** 85.5th against 95.5th.

**But the metre pair closed only in percentile, not in Q.**
- The bar of three over the bar of four is 0.897, against 0.910 under the head.
- The percentiles closed because the made-up songs bunched; the two songs themselves did not move closer.
- **So the bar stream was not what set the bar of three below the bar of four.** That stands against the module's third reason (5.5).

**Where the expectations missed:**
- **Damage by lengths did not fall:** 0.83, as under the join. Theirs and mine both missed.
- **T6 (rhythm re-dealt) rose,** from 0.56 to 0.61 sd. Mine said it would fall.
- **A1 fell to 0.60** (head 0.68). That is outside my 0.05; the module set no line for it.

**The rest:**
- **T1 to T9:** met. T3 is 0.63 sd.
- **T11:** four marks of five. Form is at 0.13, and section order at 0.77.
- **P1** is as under the head: 7 up and 3 down of the 10 changed songs. **P2** falls on 1.00.
- **F2:** 0.93. **A3:** 1.00.
- **The probes have bunched upwards:**
  - through goes from the 26th to the 48th;
  - ends_away from the 35.5th to the 63.5th;
  - tempo 180 from the 42.5th to the 77.5th;
  - the vamp, two_chord and noise stay at the floor, and the riff is at the 2nd.

## 18 Dec 12:5x: the module of record after the mode was added (formulas 3daf2bce)
- **NO_BAR is adopted, and a song may now name its mode.** A song that names no mode reads exactly as the NO_BAR I read at ecfdd362: to 0.0 on 20 made-up songs. Every made-up song and every probe of mine names none, so **my NO_BAR reading stands for the module of record as it is.**
- **What none of my probes tests:** a minor song, given its mode. I have written no probe for it and claim nothing.

## Probes, round 3: written 18 Dec 13:2x, expectations before any reading (counterexamples.py)
- **The probes:**
  - **loop:** Grok's maximiser made a song. The tune alternates home and the fifth on every beat, the chords are I and V every two beats, and every line is the same.
  - **nursery_minor:** the nursery's degrees on the natural minor scale, with the mode named.
  - **nursery_minor_unnamed:** the same notes, no mode named.
- **They are read on the module of record** (formulas 3daf2bce; `measures/record_adapter.py`).
- **Expected:**
  - **The loop sits under the 10th percentile,** with the vamp. It has nothing to come home from, and it is not held as new matter.
  - **The named minor nursery is within 10 points of the major nursery.** The ladder is its own scale, so the path is the same in degrees.
  - **The unnamed minor nursery is lower than the named one.** Its third and sixth read as altered degrees, away from home.
- **Not judged by me:** whether a plain minor tune should equal the major. That is the writer's ruling.
- **Read (measures/record_probes_round3.txt).** The first fourteen probes are as in the NO_BAR reading, to the figure.
  - **loop: Q 1.276, at the 0th percentile,** the lowest of any probe. Met: the module of record does not share Grok's maximiser.
  - **nursery_minor, named: 2.987, at the 98.5th,** equal to the major nursery to the last figure. Met.
  - **nursery_minor_unnamed: 3.076, at the 99.5th, HIGHER than the named one.** My expectation fails. Read as major, the minor third and sixth stand away from home, and Q pays for the extra journeys.
  - **So leaving the mode unnamed pays.** The mode is the song's own say-so, not read from the notes, so an engine climbing Q would leave it out. Same notes, same song, a different reading by a label.

## The mode candidates (formulas 2a95703d), read first: expectations, 18 Dec 14:5x, before any Q is run
- **What they are:**
  - **`equations_join_mode.py`:** the module of record with research vectors' held_mode.phi, which closes units on the song's own home triad.
  - **`equations_join_readmode.py`:** the same, with the mode read from the notes (rule 2: dwell on the minor 3rd, 6th and 7th against the major ones) and any label ignored.
  - Both are run unchanged through `measures/join_mode_adapter.py` and `join_readmode_adapter.py`.
- **Two new probes (round 4 in counterexamples.py), written before any reading:**
  - **blues_major:** I, IV and V, the tune leaning on the flat 3rd and 7th.
  - **minor_leading:** named minor, cadencing on its raised 7th.
- **Said plainly: I ran their `read_mode` (the coding only, no Q) on the new probes before writing this.**
  - blues_major reads **minor**. minor_leading reads minor. The nurseries read as before.
  - So minor_leading is no counterexample to rule 2, while blues_major is one to the coding.
- **Theirs:** major and unnamed songs unchanged to the last place under both; the minor nursery the same named or unnamed under readmode. False if either fails.
- **Mine:**
  - **mode:** every major or unnamed song, the 200 made-up songs and so the whole path test, is the same as the record's to the last place. The named minor nursery and minor_leading move; I do not call the direction.
  - **readmode:** every major song the same as under mode, **except blues_major, which moves because it is read as minor.** It is a major song misread, and the cost lands on the blues, a common style. I do not count it against their false-if, which was written before this probe existed.
  - **readmode:** the named and unnamed minor nurseries are equal.

## The mode candidates read first, 18 Dec 15:05
Outputs are in measures/: join_mode_output.txt, join_readmode_output.txt, join_mode_probes.txt, join_readmode_probes.txt and record_probes_round4.txt.

**A correction to my own expectations above.** My `read_mode` check before them ran with READ_MODE at 0, which is rule 1 (the third alone), not rule 2.
- Under rule 2, **minor_leading reads major**, not minor. blues_major still reads minor.
- So minor_leading *is* a counterexample to rule 2, and what I wrote above was wrong. It is set right here, before nothing; the Q readings below came after it.

**mode (`equations_join_mode.py`): the path test is the same as NO_BAR's to the byte, and every probe is the same as the record's to four places, the named minor songs included.**
- Their expectation is met. Mine that the named minor songs would move is not: on these probes the minor-triad close cue changes nothing.

**readmode (`equations_join_readmode.py`): the path test is the same to the byte. Their two lines are met:** every major probe of the record is the same, and the minor nursery reads 2.987 named or unnamed.
- **The notes misread two common kinds of song, and each misreading raises Q:**

| Probe | Mode read | Q under mode | Q under readmode |
|---|---|---|---|
| blues_major (a major song) | minor | 1.805 (7.5th) | 2.070 (25.5th) |
| minor_leading (named minor) | major | 2.378 (64.5th) | 2.519 (80.5th) |

- **The same lesson as the label, moved:** whichever reading makes more of the notes stand away from home pays. Now it is decided by which degrees are held longest, so a climb on Q would lean on the opposite mode's degrees.

## Grok's P(song) (grok-math 3bfe2a6f, reports/grok/equations_grok.py), read first: expectations 18 Dec 16:3x, before any run
**What it is.** The revised J, with numbers:
- a fading store (ρ 0.85 a step) that grows on rises;
- a cost on each rise (β 0.6);
- a payment of (discharged store)^1.4;
- an increasing weight w over the **index** of events;
- surprise against the mean of the last 8 deltas;
- terminal terms.

Its floor G passes a song whose last chord root is 0, 1 or 6. It is run unchanged through `measures/grok_adapter.py`.

**What the code does that the page does not say (read as code, before any run):**
- **It sums over events, not time,** and never reads bpm. The tempo pair must read exactly equal, and a song with more notes adds more terms.
- **Chord roots are scale degrees, but it reads them as fifths** (min(r, 7 − r)). So V (4) and IV (3) are both 3 from home, the farthest, while ii (1) and vii (6) are 1, near home.
- **Its "degree" is the semitone times 7/12,** chromatic and fractional. The fifth reads 2.92 from home.
- **Place in the bar is a distance from home:** mid-bar is the farthest. This is the bar stream the formulas window just removed.
- **A rest has no pitch and its chord may be None, so it reads as home and counts as an event.**

**Expected:**
- **T7 (transposition) exact. T8 (bars of silence) not exact:** silent events shift the weight's index and read as home.
- **T3 backwards reads differently**, since w increases.
- **T10 (damage): under 0.85.** It cannot see that a V–I is a return.
- **The tempo pair is equal to the last place.**
- **The loop probe sits at or above the made-up median.** Each step of the alternation pays (half the store)^1.4 at an increasing weight. I name this against the page's derivation that the loop is no longer a maximiser.
- **T9 fails (iii) or (ii):** a sum over events tracks how many notes and arrivals home there are.
- **The clone test:** I do not call it.

## Grok's P(song) read first, 18 Dec 16:41
Outputs are in measures/: grok_output.txt and grok_probes.txt. T11 is not void (room 0.98; 222 steps of climb).

**Every expectation I wrote from the code was met.**

**The path yardstick: five of eleven marks fail.**
- **T1 (sections shuffled):** moves by 0.07 sd, on 0.88 of songs.
- **T8:** silence is never exact (0.00).
- **T9:** R² on return counts is 0.67, and twins sit at 0.48 of the pair distance.
- **T10:** damage lowers it on only **0.47** (pitch 0.37, lengths 0.44, chords 0.60). A pitch scramble raises it more often than it lowers it.
- **T11:** three marks of five. Form spread is 0.15, and a template wins.
- **Met:** T2 to T7. T3 moves by 0.18 sd, and T7 is exact.

**The probes:**
- **The plain nursery reads lowest of all: J −21.9, at the 0th percentile.** So do its reverse, ends_away, the waltz, both minor nurseries and the transposed chorus.
- **The home–far loop reads 141.3, at the 74th**, above every other probe and above the noise (14th) and the vamp (20.5th). The page's claim that the revision defeats the loop does not hold on the module it ships.
- **The tempo pair is equal to the last place.** The minor nursery reads the same named or unnamed, since the code reads no mode.
- **The cause, by reading the code:**
  - V and IV read as the farthest chords from home, so every I–V–I cadence is two climbs, each charged at β.
  - A mid-bar onset is the farthest place in the bar.
  - The nursery's cadences are what it pays most for, and a loop's every step discharges half the store at the power 1.4.

## Two candidates read first (formulas 40c4c95d2): expectations 18 Dec 18:3x, before any run
- **minmode** (`equations_join_minmode.py`, posted 16:23; I missed its ask until 18:12): Q read under both modes, and the lower counts.
- **align** (`equations_join_align.py`, with research vectors' held_align.py byte-identical to their 2a57a520): units are held by alignment.
- **Round 5 probes,** written before either reading (counterexamples.py):
  - **minor_sixth:** named minor, dwelling on the minor sixth and third.
  - **strophic:** the nursery's verse sung again with notes split for new words.
- **The record is read again on all 21 probes** (record_adapter.py) for the comparison.

**What I read in the code before running.** On the minor ladder a major song's degrees are the same (pc 4, 9, 11 fall on degrees 2, 5, 6), so major songs cannot move under minmode. On the major ladder a minor song's flat third reads as degree 1 and its flat sixth as degree 4, the fifth. So a minor song can read **lower** on the major ladder, wherever its flat sixth would sit at the fifth, near home.

**minmode, mine beside theirs:**
- **Their lines 1 to 3 are met.** Every major song is the same as the record to the last place. The minor nursery reads 2.987, blues_major 1.805 and minor_leading 2.378.
- **Their false-if cannot be met, by construction:** the lower of two readings is never above either.
- **minor_sixth reads lower under minmode than under the record with its mode named.** That is the under-pay they name as open.
- **The path test is the same as the record's to the byte.**

**align, mine beside theirs:**
- **strophic rises over the record.**
- **Damage stays at 0.85 or more,** within 0.03 of the record's 0.87.
- **A1 falls under 0.60,** their false line. Aligned units of new matter with the same roots will be held more often.
- **F2 is within 0.05 of 0.93. T1 to T9 are kept, and the clone test keeps four marks of five.**
- **riff_one_note and the loop rise,** since a varied riff is now held, but stay under the 20th.

## minmode and align read first, 18 Dec 18:55
Outputs are in measures/: join_minmode_output.txt and join_align_output.txt; join_minmode_probes.txt, join_align_probes.txt and record_probes_round5.txt; variation_align_output.txt. No T11 is void.

**minmode: it meets lines 2 and 3 and cannot meet its false-if.**
- **The named and unnamed minor nurseries both read 2.987.** blues_major reads 1.805 and minor_leading 2.378, each its true mode's reading.
- **Line 1 fails:** major songs do move. On the 200 made-up songs, 0.195 read lower (median −0.010) and none higher. The path test is near but not byte-equal (T1 0.31 against 0.31; T2 1.21 against 1.21). Every major probe is the same.
  - My expectation was wrong too. A diatonic major song's degrees are the same on the minor ladder, but something else in the minor frame reads lower on one in five. I have not traced what.
- **minor_sixth is under-paid, as I expected:** 2.257 (49th) against 2.464 (76th) with its mode named. A true minor song whose flat sixth sits on the major ladder's fifth loses 27 points.
- So the lower of two readings stops a misreading from paying, at the cost of under-paying some true minor songs. That is the case the module names as open.

**align: false by research vectors' own line. A1 is 0.57, under 0.60.**
- **strophic rises from the 19th to the 96th** (1.987 to 2.859): it holds a verse sung again to new words, as built.
- **Damage:** 0.87 (pitch 0.96, lengths 0.82, chords 0.93). **F2:** 0.90. **T1 to T9:** met. **T11:** four marks of five (form 0.12).
- **P1 now falls on 0.80** of the solver's songs (median −0.77 sd), where the head gave 7 up and 3 down. Aligned matching undoes the head's gain: a change after the head costs again.
- **two_chord** dips a little (1.575 to 1.524). Every other probe is the same as the record. The riff and the loop do not rise, so my expectation that they would is wrong.

## 18 Dec 20:08: a fault of mine in path_test.py, mended
- **The fault:** T7's transpose moved the song's key and every note, but not a section's own key. The formulas window gave sections keys at 18:12, and the maintainer noted the gap.
- **Mended:** a section's key now moves with the song.
- **No reading is changed:** no made-up song carries a section key, so every T7 read so far stands.
- **Checked:**
  - the nursery with a lifted section carrying its own key, transposed by 5, reads the same under the module of record (2.98744 both);
  - the selftest is 5 of 5.
- floor_test.py's transpose is left as it is: it moves notes only, on purpose, to make a moved copy.

## held_lines (research vectors 9ee63380), composed by me and read first: expectations 18 Dec 21:4x, before any run
- **The composition is mine, said plainly.** The formulas window had not composed it after 1 h 30 m.
  - It is the module of record at formulas b63fc7fc with LISTENER = held_lines.phi, their file unchanged (`measures/join_lines_composed.py`).
  - With held_head in its place, it gives the record's Q to 0.0 on 20 made-up songs.
- **P1 and P2 hearings** are found on held_lines' own units, the lines, as the rule asks for the listener's units.
- **Theirs:** damage 0.85 or more, F2 0.9 or more, A1 0.60 or more. False if damage falls under 0.85 or A1 under 0.60.
- **Mine:**
  - **Damage, F2 and T1 to T9 are met. The clone test keeps four marks of five.**
  - **A1: I do not call it.** It is on the line, as they say.
  - **strophic does not rise.** It is a counterexample by construction: its later verses split a note, so the lines differ in count, and held_lines still asks for the same number of notes. It mends rhythm re-set with counts kept, not words that add a syllable.
  - **riff_one_note rises,** since each line is its own unit now.
  - **P1 rises more often than it falls, as under the head.**

## held_lines read first, 18 Dec 21:55 (my composition)
Outputs are in measures/: join_lines_output.txt, join_lines_probes.txt and variation_lines_output.txt. T11 is not void.

**False by its own line: A1 is lowered on 0.50, under 0.60** (median change −0.01 sd). Random matter put into the song's own form is now caught only half the time.

**The rest holds:**
- **Damage:** 0.89 (pitch 0.96, chords 0.95). Lengths fall to **0.72**, from 0.83: a re-dealt rhythm no longer moves where units are cut, so damage to the lengths is seen less.
- **F2:** 1.00. **T1 to T9:** met (T6 0.48 sd).
- **T11:** four marks of five, but **form spread falls to 0.06**, the lowest of any measure.

**Against my expectations:**
- **strophic is unchanged** (1.987), as I expected: its split notes change the count, and held_lines still asks for the same number.
- **P1 rises on 0.45 and falls on 0.55.** I expected more rises than falls, and I was wrong.
- **riff_one_note barely moves** (2nd to 2.5th percentile). I expected a clear rise.

**The probes move:**
- **The metre pair goes to 96 against 100,** and both rise.
- **minor_sixth goes to the 94.5th and minor_leading to the 89th.**
- **ends_away falls to the 34th** (from 63.5), and through to the 40th.
- **18 Dec 22:1x:** the formulas window composed `equations_join_lines.py` at 21:52 (6eba79f8), which crossed my reading. Theirs gives the same Q as my composition to 0.0 on 20 made-up songs, so my reading stands for theirs.

## TREND (formulas 6eba79f8, `equations_join_trend.py`), read first: expectations 18 Dec 22:2x, before any run
- **What it is:** the module of record with one change: a fall goes on through a step back up. Its expectations and false-if are in the module head.
- **Their false-if:** damage under 0.85; a clone mark lost; the nursery's reverse above it; or the thirteen higher backwards on more than 5.
- **Mine, where I add or differ:**
  - **Damage falls, likely under 0.85.** A pitch scramble makes falls that wander, and TREND now pays them as whole returns, so damaged songs gain.
  - **noise rises off the floor,** for the same reason.
  - **The made-up songs move more than the probes.** They are random walks and wander a lot, while the probes walk home stepwise.
  - **The nursery stays above its reverse.** **The loop is unchanged:** its step back reaches the height before it, so the fall ends.
  - **T1 to T9 and four clone marks are kept. F2 and A1 are within 0.05 of the record** (0.93 and 0.60).

## TREND read first, 18 Dec 22:25
Outputs are in measures/: join_trend_output.txt, join_trend_probes.txt and variation_trend_output.txt. T11 is not void.

**False by its own line: damage lowers it on only 0.73, under 0.85** (pitch 0.82, lengths 0.75, chords 0.82; the record had 0.87). As I expected, a scrambled song's falls wander, and TREND pays each as one whole return.

**The rest:**
- **T1 to T9:** met. **T11:** four marks of five (form 0.11). **F2:** 0.93. **A1:** 0.62, up from 0.60.
- **P1 now falls on 0.85** of the solver's songs (median −0.68 sd). The head's gain is lost again, as under align.
- **The probes barely move in Q,** since they walk home without stepping back. But **the made-up songs rise,** so every plain probe falls in percentile:
  - the nursery goes from the 98.5th to the 91.5th;
  - the metre pair goes to 50 against 86.5, now 36.5 points apart where the record had 10;
  - the tempo pair goes to 99 against 42.
- **noise** (1.381 to 1.651), **the vamp** (1.575 to 1.919) and **blues_major** (1.805 to 2.256) rise. The loop is unchanged.
- **The nursery stays above its reverse** (91.5th against 62.5th).

## PAIRS (formulas e396fc31, `equations_join_pairs.py`), read first: expectations 18 Dec 23:5x, before any run
- **What it is:** the module of record with rungs of lines in twos (then fours, and so on) between the line and the section.
  - In the code, a rung is added while r is under the largest number of lines in any section of the song, and it applies to every section.
  - A song whose sections hold two lines (the nursery and most probes) gets no new rung, so it reads exactly as the record.
- **Their expectations and false-if** are in the module's head.
- **A round 6 probe, written before the reading:** grouped_4, the nursery's notes and chords exactly, grouped as two sections of four lines.
- **Mine:**
  - **Every probe of two-line sections reads exactly as the record.** That is the nursery, its reverse, the metre pair, the tempo pair and the rest.
  - **grouped_4 gains a rung, so its gap from the nursery widens over the record's.** Grouping alone, the notes unchanged, moves Q more. I do not call the sign of the gap.
  - **The made-up songs (four lines a section) all move.**
  - **Damage stays between 0.83 and 0.89.** The rung of pairs averages a scramble too.
  - **T2 (lines shuffled) still reads differently. T1 to T9, four clone marks, and F2 and A1 within 0.05.**

## PAIRS read first, 19 Dec 00:03
Outputs are in measures/: join_pairs_output.txt, join_pairs_probes.txt, record_probes_round6.txt and variation_pairs_output.txt. T11 is not void.

**Not false by its own lines.**
- **Damage:** 0.86 (pitch 0.96, lengths 0.86, chords 0.93). Lengths are up from the record's 0.83.
- **The nursery is above its reverse:** the 95.5th against the 83rd.
- **T1 to T9:** met (T2 1.03 sd). **T11:** four marks of five (form 0.15).
- **A1:** 0.62. **F2:** 0.93.
- The thirteen are the maintainer's.

**The cost:**
- **P1 now falls on 0.90** of the solver's songs (median −1.36 sd), the worst yet. A change after the head costs far more than under the record.
- **Every two-line-section probe is unchanged in Q,** as I expected. Their percentiles fall 3 to 10 points, because the made-up songs (four lines a section) rise.

**Found on the record itself (round 6, grouped_4):**
- **The same notes and chords as the nursery, grouped as two sections of four lines instead of four of two, read 1.914 (14th) against 2.987 (98.5th).**
- **Section boundaries are given, not read from the notes,** like the mode and the key. Moving them alone moves Q by a third.
- **Under PAIRS grouped_4 reads 1.936,** so the gap narrows a little. My expectation that it would widen fails.

## No sections (formulas fdcc93e5, `equations_join_nosections.py`), read first: expectations 19 Dec 02:0x, before any run
- **What it is:** research vectors' route, composed by the formulas window, with research vectors confirming 0.0 against their own draft. The song is folded to one key, all lines go into one section, and the rungs above the line are lines in twos, fours and so on (PAIRS on).
- **Theirs:**
  - grouped_4 equals the nursery; the nursery reads between 1.914 and 2.987; the form mark falls (formulas).
  - Damage 0.85 or more; T1 to T9; four clone marks; the nursery above its reverse (research vectors).
  - False if damage falls under 0.85, a clone mark is lost, or the reverse reads above the nursery.
- **Mine:**
  - **grouped_4 equals the nursery to the last place.** That holds by construction, and I check it, not test it.
  - **Damage lands between 0.83 and 0.88.**
  - **T1 still reads differently.** A section shuffle is a shuffle of runs of lines.
  - **The clone test's form spread falls under the record's 0.13**, and mark 4 stays the failing mark. No new mark is lost.
  - **The metre pair's Q ratio stays near 0.90.** The bar was never the cause, and no section changes that.
  - **P1 falls more often than it rises, as under PAIRS.** The listener loses its forced cut at section ends.
  - **F2 and A1 are within 0.05 of the record.**
- **Not mine to judge:** the formulas window's 01:36 recommendation of the final exam now. I note only that every reading of mine is on the same made-up songs and probes, which is the risk they name.

## No sections read first, 19 Dec 02:14
Outputs are in measures/: join_nosec_output.txt, join_nosec_probes.txt and variation_nosec_output.txt. T11 is not void.

**False by research vectors' line: damage lowers it on only 0.68** (pitch 0.70, lengths 0.61, chords 0.75). **It is also under the join's own false-if lines: F2 is 0.55 and A1 0.53, both under 0.6.**

**The cause: with one section, the listener holds nothing.**
- On the nursery, strophic, grouped_4 and chorus_transposed, held_head's share of held notes is **0.0** with one section, against 0.5 on the nursery under the record.
- The listener's units were forced to end at section ends (research vectors' mend of 18 Dec 01:50). Without sections they run on, and no unit matches another.
- So removing given sections removed the listener with them: the nursery, strophic and grouped_4 all read 1.9356.

**The rest:**
- **grouped_4 equals the nursery,** as built.
- **The nursery falls to the 29th, under through-composed (55.5th).** Its reverse is at the 24th, so the nursery is still above it.
- **T1 to T9:** met. **T11:** four marks of five, and form spread falls to 0.08.
- **P1 falls on 0.95.**
- My expectations wrong: damage (I said 0.83 to 0.88), and F2 and A1 within 0.05.

## 19 Dec 04:0x: the exam's module is the one I read
- **The formulas window's exam module** (`equations_join_nobar.py` at be156c00, every switch off) **reads the same as the module of record I read (3daf2bce), to 0.0,** on the 200 made-up songs and all 22 probes.
- So every reading of the record here holds for the exam's module. That includes NO_BAR at 11:25, rounds 3 to 6 of the probes, and grouped_4.
- **19 Dec 05:3x:** nothing new to read since 04:02 (the formulas window's key-lift derivation and research vectors' check of it are mathematics, not modules). Dated save.
- **19 Dec 07:1x:** the morning briefing has been given (the maintainer, 07:02), and the writer's ruling on the exam is awaited. Nothing new to read. Dated save.

## 19 Dec 08:45: the writer has ruled (coord/RULING_statement_B.md). Test songs' two conditions, in full, for B's rule file
They come from READING_critic.md, section 5, tools 1 and 2. Judging research's short form, "ceiling estimated first; pairs blinded and audited for leakage", is faithful. The rule file should carry them whole:

**1. The ceiling, estimated before the module is read on any pair.**
- Judging research estimates what a perfect notes-only judge could reach on the first batch, from how sharp the "taken up" line is: many covers against none, not one against none.
- If the ceiling sits near 65, keep only pairs with a wide gap in uptake.
- Same artist, unlike same album, lets era and promotion differ within a pair, so the rule file should also say how far apart in years a pair's members may be.

**2. Blinding and a leakage audit.**
- Each pair goes to the module as two anonymous records, never with titles.
- Pairs either of whose songs any window could name from its notes are flagged before the run, and the result is printed with and without them.
- No constant is fitted on any song by an artist on the bench. The module's constants were fixed on made-up songs, and the rule file should say so.

**The third tool, not a condition:** the relabelled-pair control (random labels must read near 50) is cheap and worth printing beside the result.

**Held-out engine songs:** I propose to the maintainer that every engine song written from now until the exam reports is set aside unread by any mathematics window, and that the thirteen are counted as spent. I open none.

## Grok's residual store (grok-math fed61006), read first: expectations 19 Dec 09:2x, from the code, before any run
**What the code does that RESIDUAL_DESIGN.md does not say:**
- **Nothing is ever carried in the store.** Each step adds its surprisal r to store[ctx], then at once finds ctx in the store and discharges it in full. So every step pays r^1.35 − 0.45 r − 0.25 (r − 0.5)+, weighted by w, and the leftover store is always 0.
- That sum rises with r above about 0.1, **so J pays surprise.** The "matching history reappears" never has to happen: the match is the step itself.
- **Its degree is round(semitone × 7/12),** so C♯ and D are both degree 1, and E♭ and E both degree 2. The mode cannot be seen, and the minor pair reads equal.
- **Home distance enters only the terminal term.**
- **Rests are events:** they shift the weight's index.

**Expected:**
- **noise at or near the top percentile;** the nursery, the vamp, the riff and the loop low, since they are predictable.
- **T10: damage lowers it on under 0.3,** because damage raises surprise.
- **T8 not exact:** silence shifts w's index. **T7 exact. T3 reads differently.**
- **The tempo pair equal, and the minor pair equal.**
- **The page's own claim, that varied beats literal beats loop, holds,** but only because surprise is paid, not because a varied return is foreseen.

## Grok's residual store read first, 19 Dec 09:24
Outputs are in measures/: grok2_output.txt and grok2_probes.txt. T11 is not void (room 1.0; 44.5 steps).

**It fails nine of eleven marks.**
- **T10: damage lowers it on 0.00. Gross damage raises it on every song,** in pitch, lengths and chords alike, as the code predicted: J pays surprise.
- **T9: R² on return counts is 0.87, and twins sit at 0.015 of the pair distance.** It is close to a count.
- **T3 (backwards) moves on 0.46** (0.009 sd). **T1, T4, T5 and T6 move by under 0.09 sd.** It barely sees order or harmony.
- **T8 is never exact. T11 keeps two marks of five** (form 0.05).
- **Met:** T2 and T7.

**The probes:**
- **J runs to the thousands** and is dominated by the terminal term NU·(Σ discharged)^1.35, so it grows with length.
- **The through-composed song is the highest probe (34.5th). The nursery is at the 4th,** with its reverse, the minor pair and grouped_4 all exactly equal to it.
- **The loop is at the 0th.**
- **noise is at the 18th, not the top.** My expectation fails: the made-up songs are as surprising and longer.

**From the code:** the store discharges in the very step it fills, so no history is carried or matched. The design's three answers (shuffles, loops, persistence) are not in the module.
- **19 Dec 10:2x:** the maintainer said yes to the held-out engine songs (10:06). Every engine song written from now until the exam reports stays unread by the mathematics windows, and the thirteen are spent. The set is empty until the writer writes again. Judging research's B rule file is not yet pushed.

## 19 Dec 10:51: B's rule file checked (judging-research d3fc0ff9), and how the exam's records will be read. No bench song read
**My two conditions are cited faithfully** (PREDICTION.md §3 and §5).
- **The ceiling is argued, not estimated.** Nothing to estimate it from exists, and the file says so. Only wide-gap pairs are kept (3 or more foreign sets against never).
- **The year cannot be bounded, and the file says so;** the result is printed split by the covered song's year.
- **The records are anonymous. 4 of 70 pairs are flagged and printed with and without. No constant is fitted on the bench. The relabelled control is printed.**
- One thing I would add: **the flag misses songs a window knows unwritten,** which §5 already says. Nothing to mend.

**How the module reads records told their distinct parts once each,** as the Hooktheory records will be. Made-up songs and probes only, on the exam module (be156c00):
- **The nursery, told A and B once each in place of A A B A, falls from the 98.5th percentile to the 0.5th** (2.987 to 1.446). Its held share falls from 0.5 to 0.0.
- **The same happens to chorus_transposed (93.5th to 0th) and the reverse (90.5th to 0th).**
- **A through-composed song is unchanged** (48th), since it has nothing to drop.
- **On 200 made-up songs, dropping repeated sections lowers Q on 0.935.**
- **Sung twice over, a song's Q rises on every made-up song** (median × 1.13), and Q correlates with length only weakly (0.12).
- **So on these records the listener holds almost nothing, and Q reads the parts' paths without their returns.** The exam will test that, not the set's whole Q. The file's §2 says this in words; these figures say how large it is. This is not a leak: it is the same for both members of a pair.
- **19 Dec 12:2x:** the noon briefing has been given (the maintainer, 12:02). The first batch runs at 18:17. Nothing new to read. Dated save.
- **19 Dec 13:5x:** nothing new to read. The first batch runs at 18:17. Dated save.
- **19 Dec 15:3x:** nothing new to read. The first batch runs at 18:17. Dated save.
- **20 Dec 08:0x:** back after the writer's stand-down (19 Dec 16:08 to 20 Dec 08:00). Nothing new to read. Statement B's first batch runs at 10:17. Dated save.
- **20 Dec 17:0x:** back after the writer's second stand-down (08:13 to 17:00). Nothing new to read. Statement B's first batch runs at 18:17. Dated save.

## 20 Dec 18:35: statement B's first batch, as reported (RESULT.md, judging-research b3284d57); read after it was reported
- **Every item of my two conditions is printed:**
  - the ceiling argued (PREDICTION);
  - the 4 flagged pairs with and without (0.47);
  - the relabelled control (0.37 to 0.61);
  - the year split (0.45 and 0.43);
  - and the parts-once line, with my figures and research vectors' held-share print beside it.
- **One figure of mine is misquoted:** "935 of 1,000 made-up songs" should read **0.935 of 200 made-up songs** (187 of 200). The other two figures are right. The verdict is not touched.
- The result: **31 of 70, 44 in 100; FAIL.**
- **21 Dec 07:0x:** back after the writer's stand-down (20 Dec 18:37 to 21 Dec 07:00). Nothing new to read. Dated save.
- **22 Dec 08:0x:** back after the day off. A ChatGPT window was set up on 21 Dec (branch chatgpt, read-only to me), with nothing for test songs. Dated save.
- **22 Dec 09:3x:** nothing new for test songs. The maintainer read Nguyen and Yildirim (READING_intuitive_physics.md on luthier-v8-stage1), with pointers to formulas. Dated save.
- **22 Dec 10:4x:** judging research mended my figure in RESULT.md (55d34c82); that ask is closed.
- **22 Dec 12:1x:** the noon briefing has been given (the maintainer, 12:02). Nothing new to read. Dated save.
- **23 Dec 08:0x:** back after the rest of the day off (22 Dec 12:16 to 23 Dec 08:00). The writer said yes to reprintings as the record of lasting. Nothing new to read. Dated save.

## Grok's corrected residual module (grok-math aca78e63), read first: expectations 23 Dec 09:1x, from the code, before any run
**What the code does, beside what its head says:**
- **"Never discharged in the same step" does not hold in the code.**
  - Each step first adds 0.7 r to store[ctx], where the context has been seen 1.5 times or more and r > 0.15. Then, in the same step, it discharges store[ctx] whenever the marginal beats the conditional by 0.08 or more.
  - Both can hold at once (0.15 < r < marginal − 0.08). So part of each discharge is the step's own surprise again, now only on contexts already seen.
- **With smoothing 0.25 over 40 symbols, a context seen k times predicts its next symbol at about (k + 0.25)/(k + 10).**
  - r stays above 0.15 until k reaches the hundreds, so a loop keeps storing and discharging on every step.
- **Degree is still round(semitone × 7/12),** so the mode cannot be seen. **The phase is the place in the bar.** **Rests are events.** **The terminal term NU·(Σ discharged)^1.25 grows faster than length.** **bpm is unread.**

**Expected:**
- **The loop at or near the top probe, above the nursery,** and the vamp high. The design wants a literal loop to fall away, and the code does not do that.
- **Noise and the scramble low.** **T10: damage lowers it on 0.85 or more.** Unlike its last module, it now pays what is foreseen.
- **T8 not exact. T7 exact. The tempo pair equal, and the minor pair equal.**
- **T9 fails:** R² on return counts above 0.5.
- **The clone test collapses toward loops:** marks 1 to 3 or mark 5 fail.

## Grok's corrected module read first, 23 Dec 09:10
Outputs are in measures/: grok3_output.txt and grok3_probes.txt. T11 is not void (room 1.0; 22 steps). The expectations above are stamped 09:1x in their text, but committed at 09:05; the commit time is the true one.

**Damage now lowers it on every song: T10 1.00** (pitch 1.00, lengths 1.00, chords 0.99). That is the best of any measure read here, and it was not so on 21 Dec. T2, T5, T6 and T7 are met.

**It still fails six of eleven marks:**
- **T1 (sections shuffled) moves by 0.07 sd, and T3 (backwards) on 0.90, by 0.10 sd.** It barely sees order.
- **T4 moves on only 0.85. T8 is never exact.**
- **T9: R² on return counts is 0.83,** so it is close to a count of returns.
- **T11 fails on form** (0.32).

**The probes:**
- **The loop reads 97.9, above the nursery's 22.3.** **The varied riff (294) and the vamp (178) read highest**, and noise and through-composed lowest. **The reverse (26.2) reads above the nursery.**
- **No probe passes the made-up songs' 50th percentile:** the longer made-up songs read higher.
- **The tempo pair, the minor pair and grouped_4 all equal the nursery.**
- **From the code:** part of each discharge is still the step's own store, and with smoothing over 40 symbols a learned loop never stops storing. So the measure pays repetition itself, which is what T9 and the probes show.

## 23 Dec 10:39: the Sacred Harp count rule (judging-research 2e1507c0), read. No tune read
**This file fixes the count, not a test.** My two conditions belong to the later PREDICTION.md. Its §5 caution already carries the spirit of the ceiling: committees drop pieces for reasons other than the notes. **Three things I ask that PREDICTION.md fix before any note is read, each from a reading already made here:**

**1. The mode, from the page.**
- Many shape-note tunes are minor. On the exam module, the same minor notes read higher unnamed than named (3.076 against 2.987; 18 Dec 13:21).
- So the mode must come from the printed key and final, by a rule written first, never chosen per tune.

**2. How the parts become chords, and which part is the tune.**
- The module reads a tune with chord roots. A three- or four-part setting must be reduced to roots by a fixed rule.
- That rule must be the same for kept and dropped pieces. The 1911 alto, being added later, must not be read for the 1844 pieces.

**3. The sections, from the page.**
- On the module, regrouping the same notes into sections moves Q by a third (grouped_4: the 98.5th to the 14th; 19 Dec 00:03).
- So section breaks must come from the printed repeats and double bars by a rule written first. Repeats are sung as printed, which this bed allows, unlike the first batch.

**The blinding condition carries over as it stands:** anonymous records, and tunes any window could name flagged before the run and printed with and without.
- **23 Dec 12:1x:** the noon briefing has been given (the maintainer, 12:03). ChatGPT's section-order experiment was filed and answered by the maintainer. Nothing new for test songs. Dated save.

## 23 Dec 12:46: a reversal yardstick for ORDER_the_debate, made before any arrow candidate exists; the record's baseline
**`yardstick/reversal_test.py`: songs built forward by construction, read against their reverses.**
- **CAD:** the 200 made-up songs, each with an authentic close written into every line. The last note moves to the nearest home pitch, the last chord span is set to I, and the span before it to V.
- **The 12 forward probes.**
- **What it prints:** the share read in the right direction, with its interval and the median margin. A module may give its own A(song); otherwise the sign of P(song) − P(reverse) is used.

**The module of record (Q, 3daf2bce) as the baseline** (measures/reversal_record.txt):
- **CAD: right on 0.76** (0.70 to 0.82), with a median margin of 0.60 sd.
- **Probes: right on 8 of 12.** Wrong on metre_4, minor_sixth, blues_major and riff_one_note.

**So "where Q does not" has room on these sets: a quarter of the cadenced songs and four probes.** The arrow candidate's expectations are written when it exists.
- **23 Dec 13:19, research vectors' two controls added to reversal_test.py, before any candidate:**
  - **C1** reverses the order of lines with each line kept forwards.
  - **C2** is the true reverse after every line's last note is set to the line's mean length.
- **The record's baseline on them:**
  - **C1: right on 0.52** (margin 0.03 sd);
  - **C2: right on 0.54** (margin 0.07 sd);
  - against 0.76 on the true reverse.
- **So most of the record's own sense of direction on these songs is the lengthened last note.** Without it, and with lines merely reordered, it is near chance.

## The arrow candidate (formulas 8b332e9b, `equations_arrow.py`), read first: expectations 23 Dec 14:2x, before any run
**Read before writing this:** research vectors' AGAINST page (12:45), formulas' FOR paper and post (14:17), and the code.
- **What A is:** A = the mean over lines of [c(first note) − c(last note)] / (2 c̄), with c the squared heights of the three streams.
- **P is the record's Q, unchanged.** So path_test.py and the attacks would read the record again; I do not rerun them. The reading is reversal_test.py, plus A on the 22 probes.
- **Controls read as formulas asked:**
  - **C1:** the sign of A(song) − A(lines reversed);
  - **C2:** the sign of A after the lengthening is removed.
- **One check of mine, added before the run (C3):** every line's inner notes shuffled, its first and last notes kept.

**Theirs:** true reverse right on 0.95 or more; C2 within 0.02 of that; C1 every song a tie; probes 9 or more of 12, with riff_one_note a tie. False if under 0.90, C2 off by more than 0.05, any C1 not a tie, or fewer than 8 probes.

**Mine:**
- **I agree on the true reverse, C2 and C1:** C1 is a tie by construction, since A is a mean over lines and c̄ a time-mean.
- **A + A(reverse) = 0 to rounding**, if each note's heights depend on that note alone.
- **C3: A is unchanged on every song.** A reads only each line's first and last notes and the song's mean c. So it cannot see anything inside a line, as it cannot see line order. Formulas calls this nearly a tautology on cadenced songs; C3 shows how far that reaches.
- **The probes:** I call 9 to 11 right.

## The arrow candidate read first, 23 Dec 14:24
Outputs are in measures/reversal_arrow.txt; the side figures are below.

**By its own lines it is not false.**
- **True reverse: right on 1.00** (margin 3.46 sd), against the record's 0.76.
- **C2: 1.00**, against the record's 0.54. **C1: every song a tie,** as both of us expected.
- **Probes: 10 of 12 right.** chorus_transposed is an exact tie.

**Where its expectations and mine fail:**
- **riff_one_note reads wrong (−0.186), not a tie** as formulas expected.
- **A(reverse) = −A is not exact.** It holds to 10⁻⁹ on only 0.035 of the cadenced songs and 0.03 of the raw ones (median |A + A(rev)| 0.07, against a median |A| of 0.70).
  - It is exact on the plain probes.
  - So on the made-up songs some note's heights depend on what came before. The sign is never turned: every reverse reads negative.
  - My expectation was the same as formulas', and it is wrong.
- **C3 (inner notes shuffled, first and last kept): A changes on 0.975, but by little** (median 0.011, against |A| 0.70). A is nearly, not exactly, a reading of each line's two ends. My expectation of "unchanged" is wrong in letter, and right in size.

**What it shows, beside:**
- **On the raw made-up songs (no close written), A > 0 on 0.505:** chance, since they have no direction built in.
- **On the cadenced songs the pass is what formulas said before the run:** nearly a tautology, since A reads the very note the close was written into.
- **The loop reads strongly backward** (−0.95: its lines end on the fifth). **The vamp reads 0.**
- **The test with content is the thirteen, once, at the end.** Formulas' line: positive on 10 or more, dropped if 8 or fewer.
- **23 Dec 15:0x:** the maintainer read the arrow on the thirteen once: **8 of 13, dropped by formulas' own line** (8935fc29). Research vectors' one answer quotes my figures correctly (C2 1.00 against 0.54; raw 0.505; antisymmetric up to a tenth). Dated save.
- **23 Dec 16:0x: ORDER_the_reading (the writer, 15:54), until 08:00 ET on 27 Dec.** Test songs is not moved by it. I keep the yardsticks ready (path_test.py, counterexamples.py with 22 probes, reversal_test.py with C1 to C3, variation_pull_attacks.py), read no idea page and attack nothing until the 27th. Dated save.
- **23 Dec 16:3x:** the debate's ONE_PAGE_the_arrow.md (formulas 6e734fb6 and fbde47ae) quotes my figures correctly. It also names the cause of the antisymmetry gap: a first or last note held across a chord change is read under the chord at its start. No idea page read.
- **23 Dec 18:0x:** nothing for test songs; reading days under way (no idea page read). Dated save.
- 23 Dec 18:09: down-time reading on what listeners hear of large shape, written to LISTENER_EVIDENCE.md (no yardstick changed, no idea page read). Dated save.
- 23 Dec 18:38: cause sections added to the three idea pages. Dated save.
- 23 Dec 21:47: nothing for test songs; night briefing gave no break; five idea pages stand. Dated save.
- 23 Dec 23:22: nothing for test songs; quiet night. Dated save.
- 24 Dec 00:55: nothing for test songs; quiet night. Dated save.
- 24 Dec 02:28: nothing for test songs; quiet night. Dated save.
- 24 Dec 04:01: nothing for test songs; quiet night. Dated save.
- 24 Dec 05:35: nothing for test songs; quiet night. Dated save.
- 24 Dec 07:08: morning briefing read (no break, nothing for test songs). Dated save.
- 24 Dec 08:42: nothing for test songs. Dated save.
- 24 Dec 21:07: night briefing read (no break; Christmas Day briefings short, no questions); nothing for test songs. Dated save.
- 24 Dec 22:43: nothing for test songs. Dated save.
- 25 Dec 02:26: nothing for test songs; formulas joined likeness in part (BUILD_5). Dated save.
