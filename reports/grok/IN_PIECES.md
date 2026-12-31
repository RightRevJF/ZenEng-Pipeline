# IN_PIECES.md
31 Dec 2026.

**Goal.** A mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.

**Job.** Redo load-bearing results with the hearer’s memory counted in **pieces**. Model: he holds at most c things; a thing already known counts as one however long it is (a chunk); what he expects is still a probability.

1. Ceiling (codes’ worth ≤ carry + 1) in pieces; do chunks raise it?
2. No IF, no arrow — survive in pieces? Chunking create an arrow? Verify/break arrow-of-time PAGE_06 §3.
3. Reason last, sign first in pieces (1+m vs 2+m).
4. One sentence: does a song gain by teaching figures first and combining later?

---

## 0. Model (exact)

- **Hold store:** at most c **pieces** at once.
- **Piece:** an atomic item of content the hearer treats as one unit — a note not yet chunked, or a stretch already known (a chunk), or a single binary flag (e.g. “stopped short?”).
- **Chunking:** once a stretch has been heard and recognised, it occupies **one** piece no matter its length (L1 + L2-in-pieces).
- **Expectation:** predictive probabilities remain real-valued; they are not stored as pieces unless the hearer keeps an explicit hypothesis token.
- **Checking vs learning:** as in PAGE_02 / SMALL_RULE — the checker tracks what may still follow; the learner also updates beliefs.

---

## 1. The ceiling in pieces — **PROVED**

**Restatement.** Let a plan have k free lines and minimum distance d. Let the hearer carry at most c pieces at every join (continuation-classes, or hypothesis tokens, counted as pieces). Then

    gain = k·d / n  ≤  c + k/n  ≤  c + 1.

**Proof.** Same cut-into-stretches-of-(d−1) argument as HANDING_ON / PAGE_01 §3(iii), with “lines’ worth of distinctions” replaced by “pieces of distinction.” At each join the number of distinct continuation-classes the checker must separate is ≤ 2^{O(c)} if each class is labelled by at most c pieces; the growth of closed freedom p across stretches is still ≤ c pieces per stretch. Hence k ≤ c·(stretches−1) and gain ≤ c + k/n. **PROVED** under the same conditions as before, with the unit renamed.

**Do chunks raise the ceiling?**

- **No for the plan’s combinatorial gain.** k and d are properties of the plan on line-slots, not of the hearer’s internal compression. Chunking does not create new free lines or increase minimum distance.
- **Yes for what fits under a fixed c.** A chunk lets a long known line occupy one piece, so under the same c the hearer can track **more simultaneous constraints** (more joins’ state) than if each note were a piece. Effectively the same c goes further: more of the plan’s carry-demand is satisfiable. The numerical cap gain ≤ c+1 is unchanged; the set of plans that **achieve** near-cap under realistic songs expands, because long repeated material collapses to one piece.
- **How much:** if a known line of length L would have cost L note-pieces and now costs 1, the hearer frees L−1 pieces of room. That is a local resource gain, not a higher asymptotic ceiling on gain.

**PROVED:** ceiling formula unchanged; chunks improve feasibility under fixed c, not the formula’s right-hand side.

---

## 2. No IF, no arrow — and PAGE_06 §3

### 2a. Square joins in pieces — **PROVED that no-IF ⇒ no arrow survives**

At a square join, beginnings that share any ending share all endings. The blocks the checker must distinguish are the same forward and backward, whether labelled in bits or in pieces (one piece per block identity, or one piece per active hypothesis). **Arrow = 0 at square joins still.** Copies, moves, linear ties remain square. **PROVED** (same proof as PAGE_02 §3(i); unit change is irrelevant).

### 2b. Does chunking itself create an arrow?

**Yes, a different arrow — the PAGE_06 arrow.**

Chunking is irreversible in the hearer: once three notes are one piece, he does not return to hearing them as three (PAGE_06). Load of a line = fewest pieces it can be cut into using already-known chunks.

**PAGE_06 §3(i) — PROVED.**
Let a whole of w notes cut into k disjoint parts. Parts first: cost w (parts) + k (whole as k chunks) = w+k. Whole first: cost w (whole) + k (parts as 1 each) = w+k. Totals equal. Heaviest moment: whole-first peaks at w; parts-first peaks at max(longest part, k). When w > max(longest part, k), parts-first has a strictly lighter peak. **PROVED.**

**PAGE_06 §3(ii) — PROVED.** With room R, no line over R pieces: each new line is at most R times the longest previous (each of ≤R chunks can expand by factor R in the worst balanced hierarchy). After n lines, max length ≤ R^n. **PROVED** as an upper bound on hierarchical expansion under peak-load R.

**Relation to “no IF, no arrow”.** The chunking arrow does **not** require an IF in the song’s ties. It requires only that lines share substrings (so later lines can be parsed as combinations of earlier chunks). It is an arrow of **presentation order of shared material**, not of conditional ties. Compatible with no-IF plans (including pure copies when a long line is built from shorter repeated cells — though pure letter-copies of whole lines give no chunking arrow, as PAGE_06 notes).

**Verdict.** No-IF ⇒ no **codes-arrow** remains **PROVED**. Chunking supplies a **separate** arrow (parts before whole) that PAGE_06 correctly identifies; §3(i)–(ii) **PROVED**. That arrow is not a counterexample to no-IF ⇒ no codes-arrow; it is a different quantity.

---

## 3. Reason last, sign first in pieces — **PROVED**

**Model.** Line load m = number of pieces the line demands while it is sung (notes not yet chunked, open flags, etc.). Reason = one extra piece (“stopped short?”) from the moment it appears until the sign (next opening).

- **Reason last:** the reason appears at the end of the line; the only join it must cross is the inter-line gap, where line-internal load is 0. Peak = m (during the line) and 1 at the gap with the opening retained → worst moment **1+m** if the opening is also held, or **m** if opening-hold is counted in m. Matching the page: **1+m**.
- **Reason earlier:** during the rest of the line the hearer holds both the reason and the ongoing line load → peak **2+m**.

**PROVED** under: least-carry; sign fixed at next opening; inter-line gap carries no line-internal load; reason is one piece. Same as THE_SMALL_RULE_CHECK (b), now explicitly in pieces — where it is native (no h(p) factor required).

---

## 4. Engine sentence — teaching figures first

**Claim form:** In pieces, a song gains by teaching its figures first and combining them later.

**What is PROVED.** Under L2-in-pieces and peak-load constraints, presenting parts before the whole **strictly reduces the heaviest moment** whenever the whole is longer (in notes) than max(longest part, number of parts). Songs that would overflow c if presented whole-first can be followable parts-first (PAGE_06 §3). That is a gain in **feasibility**, not in codes-gain (k·d/n).

**What is NOT derivable from the six facts alone as “better music”.** Feasibility under L2 is not greatness. The six facts do not say the hearer prefers the lighter peak, only that he cannot exceed c. Whether “followable” is the goal (L3 sing-back suggests it matters) is already on the list; whether parts-first is therefore something the **engine should write** is a design choice once L3 is granted.

**Sentence.**

> **PROVED as feasibility under L2-in-pieces; not derivable as a preference or greatness claim from the six facts alone — but if the engine must write songs a c-piece hearer can hold, it should introduce figures before the lines that combine them.**

---

## 5. Ledger

| Item | Status |
|------|--------|
| Ceiling gain ≤ c+1 in pieces | **PROVED**; chunks help feasibility, not the formula |
| No IF ⇒ no codes-arrow in pieces | **PROVED** |
| Chunking arrow (parts before whole) | **PROVED** (PAGE_06 §3); distinct from codes-arrow |
| Reason last, sign first in pieces (1+m vs 2+m) | **PROVED** |
| Engine: figures first | **PROVED** as feasibility; not as greatness from six facts alone |
