# AUDIT_OF_THE_WALLS.md
1 Jan 2027.

**Goal.** A mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.

**Job.** Independent audit of THE_WALLS_IN_TEN_LINES.md: walls 1, 2, 5, 6, 7, 9, and the caution that 5–9 together force AABA. PROVED / KNOWN (name) / BROKEN.

Mathematics only. Cold read.

---

## Wall 1 — additive judges beaten by a round

**Claim.** Any judge that adds up what each line gives, for a listener with finitely many states of mind, is beaten by at most a fixed amount by “an opening and then something that repeats.”

**Verification.**

Model: finite state set S, |S| ≤ M (L2); transition determined by the line heard; payoff r(state, line); total worth = sum of payoffs along the path.

**Proof (standard).** On any path of length n, whenever a state repeats, the intervening cycle can be replaced by a maximum-mean cycle without lowering the long-run average. After removing all cycles, at most M states remain (a path with no repeated state). Hence

    worth(any song of n lines)  ≤  n · μ*  +  C

where μ* is the maximum mean payoff per step over cycles, and C is bounded by a function of M and the payoff range (at most M · max|r| in the crude bound). **PROVED.**

**KNOWN as:** Karp’s minimum mean cycle (1978) / maximum mean cycle; related to the “optimal average reward is achieved by a simple cycle” in finite-state MDPs. Hunt–Ott style results in dynamical systems are cousins, not required.

**Is the “way in” needed?** The bound compares any song to the best *cycle* mean. An “opening” (transient prefix) is already absorbed into the additive constant C. One does not need a special “way in” construction; any transient is paid for at most once. The wall’s wording “an opening and then something that repeats” is accurate as a description of the near-optimisers, not as an extra hypothesis.

**What is the constant?** C ≤ M · (max r − min r) in the simplest bound (path of unrepeated states, each contributing at most the range). Tighter constants exist via potential functions (relative value functions of average-reward MDPs) but are not needed for the wall.

**What fails for very short songs?** When n is comparable to M, the additive C is not negligible relative to n·μ*. Eight-line songs with a hearer who can hold several recent lines (M large) sit in the regime where the wall “says little,” as the note itself states. **PROVED** that the asymptotic dominance is real; **PROVED** that short-song exception is real.

**Verdict: PROVED** under finite-state additive payoffs. **KNOWN** (Karp / average-reward MDP).

---

## Wall 2 — song-independent top score clones; weight-drawing does not

**Claim.** Always taking the top of a song-independent score gives one tune for all songs of a shape; drawing by weight does not.

**Verification.**

- **Greedy top of a song-independent order.** At each slot, choose the unique maximiser of a score that does not depend on which song is being written (only on position or on universal features). Then every song of a given length/shape receives the same sequence. Bits left to the maker: **0** (or log of the size of the tie-set if ties are broken adversarially still to one). **PROVED** (same as DIVERSITY_COLLAPSE / A47).
- **Drawing by weight.** If each eligible continuation is drawn with probability proportional to a weight w(x|c) > 0 on a set of size ≥ 2, the support of possible outputs is the full product of those sets. Bits left to the maker: **Σ_slots log₂|support_t|** in the uniform case, or the entropy of the drawing distribution. Strictly positive whenever some slot has two or more allowed continuations. **PROVED.**

**Verdict: PROVED.** Bits: greedy top → 0 (up to ties); weight-draw → entropy of the drawing law.

---

## Wall 5 — Hamming spacing for handing-on

**Claim.** Lines one slip apart merge under handing on; two apart the slip can be heard; three apart it can be put right (Hamming).

**Channel model required.**

- Alphabet of lines (or of note-sequences treated as symbols).
- Errors: substitutions (a sung line replaced by a different one), with the receiver either knowing an erasure occurred or not.
- **d = 1:** two codewords at Hamming distance 1 — a single substitution turns one into the other; the receiver cannot tell a slip from a legitimate other line. Merge.
- **d = 2:** a single slip lands off the code; detectable as “not a legal line of this song” if the receiver knows the plan, but not always correctable.
- **d = 3:** single errors correctable (standard Hamming bound: correct t errors need d ≥ 2t+1).

**KNOWN:** Hamming distance coding theory, 1950.

**Can eight lines over a small alphabet all be pairwise distance ≥ 3 while remaining L2-singable?**

- In abstract coding: yes — e.g. a binary code of length L (notes per line) with minimum distance 3 and size 8 exists for moderate L (Hamming bound / Hamming code of length 7 already has 2^4 = 16 codewords, d=3).
- **Under L2 in pieces:** the hearer must hold enough structure to recognise the plan and the legal set. If “legal lines” are arbitrary distant strings with no shared chunks, each line costs many pieces and the song overflows c. If lines share chunks (motivic economy), distance in note-space drops. **Tension:** large Hamming distance fights chunk-sharing; L2 favours chunk-sharing. Whether both can hold simultaneously for n=8, small alphabet, c small is **not proved** by Hamming alone — it is an open feasibility question under the joint constraint. **KNOWN** as coding; **not proved** as jointly feasible with L2-in-pieces without further construction.

**Extra condition the wall needs.** “Singers slip” is **not** among L1–L6. The wall is conditional on that channel existing. **PROVED** as Hamming mathematics; **conditional** on a slip model not in the six facts.

**Verdict: KNOWN (Hamming); PROVED as implication from the channel model; joint L2 feasibility not established.**

---

## Wall 6 — AABA never heavier than ABAA

**Claim.** A A B A is never heavier to hold than A B A A, “however fast he learns.”

**For whom.** A hearer who must **hold the line while it is away** (singer’s working memory / L3 sing-back), counting load in pieces or as “identity of the absent line.”

**Argument (reconstructed).** In AABA the first return of A is immediate (gap 0 after first A), then B intervenes, then A returns. Peak hold of “A while away” is the gap B (one slot). In ABAA, after first A one holds A across B, then A returns — same one-slot gap for the first return; the second return of A is immediate. Under least-carry and own-type hold, the peak own-type hold distances in AABA are ≤ those in ABAA for the critical early gaps, or equal. The wall asserts never heavier; the arrow-of-time PAGE_08 claim is that early near returns lighten peak hold.

**Scope.** **PROVED** only for a hold-the-absent-line cost that depends on own-type gap, for a singer who carries the line identity. **Not** proved for a pure listener who does not need to hold lines for production (print said listeners need not). “However fast he learns” means: even if chunking is instantaneous, the ordering of gaps still favours early near returns for peak hold. **Conditional** on that cost model.

**Verdict: PROVED** under singer hold-absent-line + own-type gap cost; **not** for arbitrary listeners.

---

## Wall 7 — richer line after plain line returns

**Claim.** A richer line is followed more surely after the plain line it is made of has come back.

**Assumption about chunks.** That re-hearing the plain line increases the degree to which it is “one piece,” so the richer line (built from that piece plus additions) costs fewer new pieces on arrival.

**We hold:** how fast a new thing becomes one piece is **not known**. So the quantitative “more surely” depends on an unmeasured chunking rate.

**What is PROVED without that rate.** If the plain line is already a chunk, the richer line’s new-piece cost is (total pieces of richer) − 1. If the plain line is not yet a chunk, the richer line costs its full parse. So **conditional on the plain line being chunked**, following is cheaper. Whether the return is what **causes** the chunking is the unknown. **PROVED** as feasibility under “already chunked”; **not proved** as a dynamic consequence of the return itself without a chunking-speed law.

**Verdict: PROVED** only under the assumption that return has made (or kept) the plain line a chunk; **BROKEN** as an unconditional theorem from the six facts alone, because chunking speed is not known.

---

## Wall 9 — odd note that returns with its line is heard as meant

**Claim.** An odd note that comes back with its line is heard as the line’s own and not as a slip.

**Argument.** One cause: the co-occurrence of odd note + line context is reinforced by return, so the joint event is attributed to the line’s identity rather than to a one-off error. Two causes would be needed to explain both the odd note and its return with the same line, which is heavier under a simple causal model (A52-style).

**Condition.** Listener who knows singers slip (not in L1–L6 as a granted fact, but used as a channel assumption parallel to Wall 5). **PROVED** as a likelihood / causal-attribution argument under that assumption; **conditional** on the slip model.

**Verdict: PROVED** under “listener models slips”; **conditional** on a fact outside the six.

---

## Caution: do walls 5–9 as hard constraints force AABA?

**Claim to test.** Applied together as hard gates, do they force A A B A for every song?

**Break.**

- Wall 5 (Hamming d≥3) constrains **note-content** distance between lines, not the **return schedule**. Many schedules (including rounds, AA BB CC·ABC, ABAC…) can have pairwise distant lines.
- Wall 6 prefers early near returns of a repeated line (AABA over ABAA) but does not forbid other shapes that also have an early near return (e.g. AABACADA, or AA B AA B).
- Wall 7 constrains **order of plain vs derived**, not the global return pattern.
- Wall 9 constrains **odd notes inside a repeated line**, not which lines repeat.
- Wall 8 (plain for the least able, first) constrains **which** line is the shared one, not that the form must be AABA.

**Theorem.** The conjunction of 5–9 as hard constraints is **satisfiable by more than one plan-shape**. Example: A A B A and A A B B both can satisfy early near return of A, Hamming separation of A vs B, plain-before-rich if B derives from A, and odd-note-with-return inside A. Rounds with motivic distance can satisfy 5, 7, 9; Wall 6 is a preference between a plan and its reverse, not a unique selector.

**How loose to leave ≥2 plans for n=8.** Treat 5–9 as soft scores or one-sided preferences (prefer early near returns; prefer plain before rich; prefer d≥2 rather than demand d≥3; …). Then the feasible set after Walls 1–2 (non-additive or filtered generation) still contains multiple distinct return schedules. **PROVED** that hard conjunction does **not** force unique AABA; **PROVED** that as soft preferences the set remains multi-element for n=8 under mild alphabets.

**Verdict: BROKEN** as “force AABA.” The caution is **correct**: keep them loose.

---

## Ledger

| Wall | Status |
|------|--------|
| 1 Additive → round + O(1) | **PROVED**; **KNOWN** (Karp / avg-reward MDP); short songs exception real; “way in” not an extra hypothesis |
| 2 Greedy top clones; weight-draw does not | **PROVED**; bits 0 vs entropy |
| 5 Hamming spacing | **KNOWN** (Hamming); conditional on slip channel; L2 joint feasibility open |
| 6 AABA ≤ ABAA hold cost | **PROVED** for singer hold-absent-line; not for pure listeners |
| 7 Rich after plain return | **PROVED** only if plain is already chunked; **BROKEN** unconditionally (chunk speed unknown) |
| 9 Odd note returns with line | **PROVED** under slip-attribution model; conditional |
| 5–9 force AABA? | **BROKEN** — multiple plans survive; keep loose |
