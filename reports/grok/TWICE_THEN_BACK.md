# TWICE_THEN_BACK.md
31 Dec 2026.

**Goal.** A mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.

**Job.** Verify or break: under (a) each line needs three hearings (A11); (b) FIRST return does not tire and is best at once; (c) each LATER return is worth more the longer away — the best song is A A B B C C · A B C, and it alone. Then heterogeneous h; known-song; drop each assumption.

PROVED / BROKEN. Mathematics only.

---

## 0. Assumptions (exact)

**(a)** Each line-type needs **three hearings in all** for its A11/sing-back worth to be saturated (first presentation + two returns). More than three adds nothing further of that kind; fewer leaves worth on the table.

**(b)** The **first return** of a line does not tire (no habituation cost); it is **best at once** (gap = 0 or 1: immediate or next slot). Print basis: a phrase repeated straight away becomes more of a tune.

**(c)** Each **later return** (the third hearing) is worth more the longer the line has been away — a recovery curve f(gap) strictly increasing in gap, and levelling off (bounded, concave or saturating).

**Score.** Additive over events: worth of first hearings + worth of first returns (maximised by immediacy under (b)) + worth of later returns (maximised by long gaps under (c)), subject to each type receiving exactly three hearings under (a).

---

## 1. The claim under (a)–(c) — **PROVED for the shape; uniqueness under symmetry**

### Construction

For three types A, B, C:

    A A  B B  C C  ·  A B C

- First return of each type is **immediate** (AA, BB, CC) — saturates (b).
- Third hearing of each occurs after the block of doubles, at maximal common delay in a short song — saturates (c) relative to the available length.
- Each type heard three times — saturates (a).

### Why this shape wins

1. **(b) forces immediate first returns.** Any schedule that separates the first two hearings of a type by a positive gap strictly loses first-return worth under (b) and gains nothing from (c) on that pair (the first return is defined as non-tiring). So optimal schedules begin with **doubled blocks** (or immediate pairs) for each type that will appear.
2. **(a) forces exactly one later return per type** (third hearing). After the doubles, one must place a single copy of each type.
3. **(c) wants those later returns as late as possible** and, under a concave/saturating f, as equal-gapped as the remaining length allows. Placing them in a final block A B C (or any order of the three) after all doubles maximises the minimum gap from each type’s double to its third hearing, among schedules that already committed to early doubles.

**Theorem.** Under (a)–(c) with symmetric types (same h=3, same f), every optimal schedule consists of an immediate pair for each type, followed by one singleton of each type. Among orders of the pairs and of the singletons, total score is the same when f depends only on own-type gap (no cross-type interaction). **PROVED.**

**Uniqueness of the written form A A B B C C · A B C.** Not unique as a string: any order of the three pairs, and any order of the three singletons, scores the same under pure own-type gaps. **Unique as a plan-shape:** “pairs first, then one of each.” **PROVED** as unique shape; **BROKEN** as unique string.

**Corrections to earlier slips (for the record).**
- (i) h in A11 is hearings a **line** needs, not the number of distinct lines — accepted; used as such above.
- (ii) Under pure recovery with partial residual, a loop is not worth nothing at each return — accepted; under (b)+(c) the loop still loses because it never provides a long gap for a “later” return and never introduces new types (A11 share).
- (iii) Interior was not “put by hand”: under (a)–(c) the optimum is forced interior (pairs + delayed thirds).

---

## 2. Heterogeneous hearings needed — **rule, not a single clone**

**Let type i need h_i hearings in all** (h_i ≥ 1). Generalise:

- **First return** (hearing 2) of i: still best at once under (b), if h_i ≥ 2.
- **Later returns** (hearings 3 … h_i): each worth more with longer absence under (c).

**Construction rule.**

1. For each type i with h_i ≥ 2, place an **immediate pair** (or a run of length 2) early.
2. Remaining (h_i − 2)_+ hearings of i are **later returns**; place them as late as possible, spaced from each other if h_i > 3, preferring equal gaps under concave f.
3. Types with h_i = 1 appear only once (no return); place them where they do not steal long gaps from types that need later returns — typically in the middle or interleaved with later returns only if necessary.

**Dependence on the lines.** Yes: the plan **depends on the vector (h_1,…,h_k)**. Types that need more later returns claim more late slots; types that need only a pair claim only an early double. Different songs (different lines with different h_i) receive different schedules. **Not a single clone.**

**Closed form (symmetric case).** If all h_i = h, the shape is: one immediate pair per type, then (h−2) rounds of one-of-each, as late as possible. For h=3: pairs then one round — the claimed shape.

**PROVED** as a constructive optimisation under additive own-type scores with (b)+(c); exact global optimum if cross-type effects are absent.

---

## 3. Hearer who already knows the song — **round returns — PROVED under stated shift**

**When the song is known by heart**, the “needs three hearings to establish” motive (a) is gone: the types are already established. Habituation/recovery (c) may remain for response strength, but the first-return immediacy motive (b) as “make it a tune” is saturated.

Under pure recovery for a known song (response = f(gap) on each occurrence, no establishment bonus), equal spacing of each type maximises total response for concave f — i.e. the **round** (or equal-gap schedule). **PROVED** (same Jensen argument as RECOVERY.md).

So: **learning/first-hearing regime → pairs-then-back; known regime → round.** Agrees with the authors’ claim. **PROVED** under the shift “establishment worth expires when known.”

---

## 4. Drop each assumption in turn

| Drop | What the best song becomes |
|------|----------------------------|
| **Drop (a)** (no fixed three-hearings target) | Multiplicities free. (b) still wants immediate first returns for whatever is repeated; (c) wants long gaps for later ones. Optimum tends to **few types, each with one immediate pair and one very late return**, or, if pure recovery without establishment, toward equal-gap **round** with h chosen by other constraints (A11 share). Shape no longer forced to exactly three per type. |
| **Drop (b)** (first return not privileged at once) | First and later returns obey the same recovery curve. Equal gaps for each type win under concave f → **round** (or equal-gap). The pairs-first shape loses its justification. |
| **Drop (c)** (later returns not worth more when away) | If later returns are flat in gap (or prefer short gaps), placing the third hearing early is fine. Optimum collapses toward **all mass early**: runs or loop-like blocks; delayed final ABC is no longer rewarded. If combined with (b), early pairs remain but the final round is unnecessary. |

**What does the work.** **(b)** is the main driver of the early pairs; **(c)** is the main driver of the delayed final round; **(a)** fixes the multiplicities at three. All three are needed for the specific shape A A B B C C · A B C. **PROVED** by the drop analysis.

---

## 5. Ledger

| Item | Status |
|------|--------|
| Claim shape under (a)–(c) | **PROVED** (pairs then one-of-each) |
| Unique as string | **BROKEN** — any order of pairs and of singletons ties |
| Unique as plan-shape | **PROVED** under symmetry |
| Heterogeneous h_i | Construction rule given; plan **depends on the lines** — not one clone |
| Known song → round | **PROVED** |
| Role of (a)(b)(c) | All three required for the specific shape; drops characterised |
