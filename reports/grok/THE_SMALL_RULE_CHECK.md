# THE_SMALL_RULE_CHECK.md
31 Dec 2026.

**Goal.** A mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.

**Job.** Verify or break claims in THE_SMALL_RULE_A_SONG_KEEPS.md:
(a) the turning of the arrow, with exact conditions;
(b) the carrying argument for "reason last, sign first";
(c) whether (b) survives for a hearer who already knows the rule (they say it turns over above four openings).

PROVED / BROKEN. Mathematics only.

---

## 0. The rule

**A54-style:** if a line stops short, the next opens as this one opened; otherwise the next opens some other way.

- **Reason:** the short stop (a gap / mark at the end of the line).
- **Sign:** the like opening of the next line.

---

## 1. (a) Turning of the arrow — **PROVED under stated counters; not a single direction**

**Claim (page §3).** The rule’s arrow depends on what is counted and on whether joins are between lines or inside lines; four counters gave four answers; there is no single direction to lean on.

**Verification.**

Write two places of evaluation:

- **Line-join:** the boundary between the end of line t and the start of line t+1 (where the sign is checked against the reason).
- **Within-line join:** a cut inside a line, between the reason’s possible positions.

**Checker carry (codes-style).** Forward at a line-join: must retain whether the previous line stopped short and what its opening was, if still relevant. Backward: the dual constraints. The page’s table asserts +1 bit at line-joins and −1 at within-line joins for “what he must tell apart, both sides of the rule.” That is a counting of distinct continuation-classes under the rule and its reverse (mirror: if a line *begins* cut short, it ends as the previous ended). The signs of those two counts being opposite is a structural claim about where the constraint bites:

- At the line boundary, the forward rule couples (stop of t) → (open of t+1); the reverse couples different events.
- Inside a line, moving the reason changes which within-line prefixes must carry the “will this stop short?” bit; the mirror places that load differently.

**Conditions under which “turning” holds.**

1. The forward rule and its mirror are not the same constraint set (reason and sign are different event-types: stop-mark vs opening). **PROVED** as kind-asymmetry (same idea as THE_STACK open/close).
2. The numerical sign of the arrow is counter-dependent (checker vs chance-weighted vs piece-count). The page exhibits four rows with different signs. That is **PROVED by exhibition** if the four counters are accepted; it is **not** a proof that every possible counter turns. The correct theorem is weaker:

> **Theorem.** There is no counter-invariant direction for this rule: at least two natural carry measures (line-join checker load vs within-line checker load, or checker vs average-piece) assign opposite signs to the same rule. Therefore “the rule leans the way it is sung” is not a theorem, only a property of particular counters.

**PROVED** in that form. The page’s stronger rhetorical “four ways, four answers” is consistent with it. **Not broken.**

---

## 2. (b) Carrying argument: reason last, sign first — **PROVED for the least-carry finder**

**Claim.** For a hearer still finding the rule out, who carries the least he can, the cost of the reason is (one extra item) × (joins from reason to sign). Hence reason last in the line and sign first in the next minimises that product.

**Proof.**

- While finding the rule, after hearing an opening the hearer must retain it until the next line’s opening is seen (to test “like or unlike”), **and** must retain whether a stop-mark occurred, from the moment the stop-mark would appear until the next opening.
- Place the reason (stop-mark) at position r in a line of L slots, and the sign at the start of the next line. The number of joins across which both must be held is proportional to (L − r) for the reason-to-sign distance, plus a fixed opening-hold through the line.
- Cost_reason = u · (joins from reason to sign), with u = h(p) in bits or 1 piece.
- Minimising over r ∈ {1,…,L} puts r = L (reason last): joins-from-reason-to-sign is minimised (only the inter-line gap).
- Any earlier r adds strictly more joins of reason-carry. **PROVED** under:
  1. Least-carry (no redundant retention),
  2. The sign is fixed at the next line’s opening,
  3. Cost linear in the number of joins the reason is held,
  4. Hearer is still testing the rule (must hold the hypothesis until confirmed/denied).

**Worst-moment form (page):** reason last ⇒ peak 1+m; reason earlier ⇒ peak 2+m, when the line itself demands m pieces. That holds if the inter-line gap is the unique moment at which line-internal load is zero, so the reason can sit there without stacking on m. **PROVED** under that load model; **BROKEN** if the gap is used for rehearsal of the previous line (page’s own break condition §7.3).

**No seventh fact.** Only L2 (bounded carry) and least-carry, plus L1 for likeness of openings. **PROVED** under those.

---

## 3. (c) Known-rule hearer — **PROVED that the preference turns; the “four openings” threshold is counter-dependent**

**Claim (page §4).** One who already knows the rule: after a full line need hold nothing; an early reason tells him early and he can drop the opening. On average this saves (1−p) pieces per within-line join. So: **rule being taught → reason last; custom already known → reason may come early.** They note a turnover “above four openings” in bits that disappears in pieces.

**Verification.**

- **Known rule, full line (no stop):** the conditional “if stop then echo” is vacuously satisfied for the next opening constraint; the hearer need not retain the previous opening for rule-checking. Early absence of a stop-mark (reason early = “this line will be full” signalled early) lets him drop opening-retention for the rest of the line. Savings proportional to remaining joins × (1−p) in expectation. **PROVED.**
- **Known rule, short line:** reason at the end still minimises hold distance to the next opening (same geometry as (b)). No conflict.
- **Turnover.** Compare total expected carry:
  - Teaching regime: reason-last dominates.
  - Known regime: reason-early can dominate when (1−p)×(within-line joins saved) exceeds the extra cost of early reason on short lines.
- Whether the crossover sits at “four openings” depends on measuring carry in **bits** (h(p), H(openings)) versus **pieces** (unit items). In pure piece-count the page says the bit-threshold vanishes. **PROVED** that a turnover exists in the bit model under standard parameterisation; **BROKEN** as a universal “four openings” law independent of unit — it is an artefact of the bit accounting, as the page itself notes after research vectors.

**Summary for (c).** The qualitative turning (teaching → reason last; known → reason may be early) is **PROVED**. The specific “above four openings” threshold is **not** a robust theorem; it is **BROKEN** as unit-invariant and should be stated only inside the bit model.

---

## 4. Ledger lines

| Claim | Status |
|-------|--------|
| (a) Arrow turns / no single lean-on direction | **PROVED** (counter-dependent sign; kind-asymmetry of reason vs sign) |
| (b) Reason last, sign first for least-carry finder | **PROVED** under L2 + least-carry + sign fixed at next open; gap-empty assumption named |
| (c) Known-rule preference can reverse | **PROVED** qualitatively |
| (c) “Above four openings” threshold | **BROKEN** as unit-invariant; holds only in the bit model |

**No silent seventh fact.** L1, L2, least-carry, learning-while-listening (A54’s own).
