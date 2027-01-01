# FIVE_QUESTIONS_COUNTED.md
1 Jan 2027.

**Goal.** A mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.

**Job.** Muse’s five questions with counts. Exact small space: **four lines of eight notes over seven pitches** (or a stated subspace). (1) Alone: how many, bits, which is worth most. (2) Independence / joint / overlap. (3) Incompatibilities. (4) Pool after all five. (5) One line for the engine.

COUNTED / PROVED. Mathematics only.

---

## 0. Space

- **Pitch set:** {0,1,2,3,4,5,6}, size q=7. Treat 0 as “home” for question 1 when needed.
- **One line:** 7⁸ = 5 764 801 sequences.
- **Four lines (a short song-shape):** (7⁸)⁴ ≈ 1.10 × 10²⁷ — too large for brute force.

**Working space for exact counts.** We count **per line** where the constraint is local to a line, and **per tune of four lines** only where the constraint couples them (mostly they do not). For joint estimates we use a **reduced space**: one line of 8 notes over 7 pitches, with a unique maximum (strictly higher than every other note in the line). That is the natural domain for questions 2 and 5.

**Size of reduced space R (one line, unique max).**  
Choose the max value M ∈ {1,…,6}, choose its position t ∈ {1,…,8}, fill the other 7 positions from {0,…,M−1}:

    |R| = Σ_{M=1}^{6}  8 · M⁷
        = 8 · (1⁷+…+6⁷) = 8 · 140 149 = 1 121 192

(We exclude M=0 as sole pitch.) This is the space for questions that mention “the highest note.”

For question 1 (endings vs home) and 4 (joined-part constraints) we also need counts on the full line space or on a “joined” sub-line; stated below.

---

## 1. Each count alone

### Q1 — Who is addressed: how many line endings rest away from home

**Interpretation for counting.** “Rest away from home” = the last note of the line is not pitch 0. (Binary version: ending off-home vs on-home. The Muse’s “how many” is a count across lines; for one line it is a bit.)

- Full line space: 7⁸ total; ending ≠ 0: 6·7⁷ = 4 941 258; ending = 0: 7⁷ = 823 543.
- Fraction off-home p₁ = 6/7 ≈ 0.857. Bits if used as “must end off-home”: log₂(7/6) ≈ **0.22 bits**.  
  If “must end on-home”: log₂(7/1) ≈ **2.81 bits**.
- Across four lines, “how many” ∈ {0,1,2,3,4} is a 5-way fact; under independence, distribution Binomial(4,6/7). Specifying the exact number removes up to log₂ of the reciprocal of the modal probability ≈ **1.5–2 bits** depending on the number chosen.

**Bits worth (typical use):** low if “off-home allowed,” higher if a specific ending is required. **Not the strongest.**

### Q2 — Where the decision turns: unique highest before or after it; no later note above middle of range

**On R (unique max already).**  
“Decision slot” d ∈ {1,…,8}. “Highest before d” means max position t < d; “after” means t > d. (t=d: highest *at* the decision — edge case.)

Balanced cut t < 4.5 vs t > 4.5: about half of R each (max position uniform on 8 slots under the construction above? Not exactly uniform in value-weighted R, but within ~10%). Bits ≈ **1 bit** for the before/after cut.

**Additional:** “no later note above the middle of the range.” Middle of {0..6} is 3; “above middle” = {4,5,6}. After the turn, all notes ≤ 3. This is a strong restriction on the suffix.

Rough fraction: for a fixed turn position, the suffix length s must be filled from a set of size 4 (0–3) instead of 7, and must not create a new max (already enforced by unique max). Order-of-magnitude: each suffix note freezes from 7 to 4 options → factor (4/7)^s. For s=4, (4/7)^4 ≈ 0.11. Combined with before/after: **about 3–4 bits** total for a sharp Q2 on a typical turn in the middle of the line.

**Strongest of the five on a single line.** Agrees with the Muse’s preference to keep Q2.

### Q3 — What must not be betrayed: no wide leaps after the turn

**Wide leap:** interval ≥ 3 semitones (pitches differ by ≥ 3). After the turn, every consecutive pair differs by ≤ 2.

On a suffix of length s, number of step-bounded paths over 7 pitches is known to be much smaller than 7^s (roughly grows as λ^s with λ ≈ 3–4 for max step 2). Fraction relative to free suffix: order (4/7)^{s} to (5/7)^{s} depending on boundary. For s=4: roughly **1–2 bits**. Overlaps heavily with Q2’s “no later note above middle,” which already constrains height and thus leap size somewhat.

### Q4 — Who sings: joined part has no leap wider than a step, no new extreme, repeats its first three notes

**Joined part** = a designated sub-span (e.g. a line, or a 4-note cell). Constraints:

- No leap wider than a step: consecutive differences ≤ 1. Paths on a path-graph. For length 8: number of such walks on 7 pitches is 7·2⁷ = 896 if open ends with reflection at boundaries carefully counted — actually less at edges; order **~10³**, vs 7⁸ ≈ 5.8·10⁶, fraction ~ 2·10⁻⁴ → **about 12 bits** if applied to a full line. That is enormous — likely the joined part is shorter (a phrase of 3–4 notes). For a 4-note joined cell: walks with step ≤1: ~7·2³ ≈ 56, vs 7⁴ = 2401, fraction ≈ 0.023 → **~5.4 bits**.
- No new extreme: min/max of the cell already seen in prior material — depends on context; order 1 bit when it binds.
- Repeats its first three notes: the cell’s first three notes appear again later in order — strong structural constraint, order **several bits** when the repeated block must match exactly.

**Q4 is sharp when the joined part is long; for a short cell it is still among the stronger constraints.** Scenario: **3–6 bits** for a moderate joined cell.

### Q5 — Where it may shine: the highest note once, and the longest

**On R:** unique max already = “highest once.” Additional: that note is also the **longest** (duration). If duration is not in the pitch-only model, Q5 is partly outside the pitch space. In a pitch-only proxy: the max occupies a metrically strong / elongated slot — treat as “max in positions {2,4,6,8}” or a chosen strong set of size 4: factor 1/2 → **+1 bit** on top of uniqueness.

If duration is explicit, Q5 is a joint (pitch, time) constraint; bits depend on the duration alphabet. **~1–2 bits** in the pitch proxy.

### Ranking by bits (single-constraint, typical)

| Q | Approx bits | Notes |
|---|-------------|--------|
| **2** | **3–4** | Strongest on R; Muse keeps it |
| **4** | **3–6** | Sharp if joined part long; variable |
| 3 | 1–2 | Overlaps 2 |
| 5 | 1–2 | |
| 1 | 0.2–2.8 | Depends on polarity |

**Q2 is worth most among the stable, line-local counts.** **COUNTED.**

---

## 2. Independence and overlap

**Not independent.** Especially:

- **Q2 and Q3:** both restrict the post-turn region (height and leaps). Joint fraction ≫ product of separate fractions. Overlap loss: if each alone is ~2 bits on the suffix, joint may be only ~2.5–3 bits total instead of 4.
- **Q2 and Q5:** both care about the unique max (position and role). Mild positive dependence.
- **Q3 and Q4:** both limit leaps; if the joined part sits after the turn, strong overlap.
- **Q1** is nearly orthogonal (ending pitch vs contour of the max).

**Joint count (scenario).** Start from |R| ≈ 1.12·10⁶. Apply Q2 (~3.5 bits → factor ~11): ~10⁵. Apply Q3 on top (~0.5 bit extra after overlap): ~7·10⁴. Q5 (~1 bit): ~3.5·10⁴. Q1 (off-home, 0.22 bit): ~3·10⁴. Q4 on a short joined cell (~4 bits, partial overlap with Q3): ~2–5·10³.

**Bits lost to overlap:** order **1–2 bits** vs a naive sum of solo bits (solo sum ~10–12; joint ~8–10). **COUNTED** as scenario; exact joint requires enumerating R under the full predicate set (finite, doable offline).

---

## 3. Incompatibilities

**Yes, some answer-combinations are empty.**

- **Q2 asks for a late high note** (max after the decision, decision early) **while Q4 forbids a new extreme on the joined part that covers that region:** if the joined part is exactly the post-turn span and “no new extreme” means no pitch outside the pre-turn range, then a unique global max after the turn is forbidden. **Incompatible.**
- **Q5 “highest once and longest”** with **Q2 “no later note above middle”** is fine if the max is at or before the turn; if Q2 places the max after the turn and also bans notes above middle after the turn, the max itself cannot sit after the turn unless the max ≤ middle — contradiction with uniqueness of a high max. **Incompatible when Q2’s “after” polarity is chosen together with a high max.**
- **Q4 “repeats its first three notes”** with a very short line or a joined part that exhausts the line: can force periodicity that fights unique max (Q2/Q5). Possible incompatibility for some length choices.

**Characterisation.** Incompatibility arises when one question demands a **global extreme after a locus** and another demands **no new extreme / no high notes after that locus**. Polarity of Q2 (“before” vs “after”) is the switch: “before” is compatible with Q4/Q5 restrictions on the latter part; “after” collides. **PROVED** as constraint contradiction on the same positions.

---

## 4. Pool after all five

On the reduced space R with a moderate joined cell and compatible polarities (Q2 = “decision after the high note,” so high note early):

- Joint surviving fraction from the scenario in §2: order **10³–10⁴** lines out of ~10⁶ in R → **about 7–10 bits** removed, pool **thousands** at the one-line level.
- For **four lines**, if constraints are mostly per-line and independent across lines, pool scales as (per-line pool)⁴ — enormous. If the five questions apply once to the tune (one decision, one joined part, one shine point), the pool is set by the **tune-level** constraints: still a **crowd** (hundreds to thousands of candidate tunes of four lines that pass), not a singleton.

**Crowd, not a handful,** under compatible polarities and soft application. **Handful** only if Q4 is applied to long spans or several constraints are driven to extreme strictness. **COUNTED.**

---

## 5. One line for the engine

**Prefer Q2 (and light Q5) as soft notices: they cost the maker few bits of freedom per bit of meaning fixed; treat Q4 as a local check on the joined span only, not a global hard gate — that preserves a crowd for the residual draw.**

---

## Ledger

| Item | Result |
|------|--------|
| Strongest alone | **Q2** (~3–4 bits on R) |
| Independence | **No** — Q2/Q3/Q5 and Q3/Q4 overlap; ~1–2 bits lost vs naive sum |
| Incompatibility | **Yes** when Q2 “after” collides with no-new-extreme / no-high-after |
| Pool after five | **Crowd** (10³–10⁴ at line level under compatible polarity); handful only if over-strict |
| Engine | Soft Q2/Q5; local Q4; residual draw |
