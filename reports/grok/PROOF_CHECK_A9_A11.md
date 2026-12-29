# PROOF_CHECK_A9_A11.md — break or confirm
28 Dec 2026.

**Goal.** A mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.

Read: IDEA_room_and_time.md, IDEA_how_often_must_a_line_be_heard.md, LISTENER_FACTS.md (L1–L4).

---

## A9 — Room × time

**Statement.** For a song of n lines and every listener that never holds more than C bits:

∑_{returns} s · g  ≤  C · (n − 1)

where s is bits spared on a return and g is the gap (lines since last hearing).

### Is the proof complete?

**Yes, in the mutual-information form** (the refined form after research vectors' check):

∑_t ∑_j I(S_t ; line j | lines between t and j)  ≤  C · (n − 1)

*Reason.* At one gap t, the chain rule gives ∑_j I(S_t ; line j | …) = I(S_t ; all future lines) ≤ H(S_t) ≤ C. Summing over n−1 gaps, a return that spans g gaps is counted g times, which produces the weight g.

**The original “spared bits” wording is complete only if “spared” is identified with mutual information.** If “spared” is an informal average reduction in description length that is not a mutual information, the chain-rule step does not go through. The page already upgraded to the MI form; that is the theorem to keep.

### What it assumes

1. **Hard instantaneous capacity C** (L2): the state at every gap is at most C bits.
2. **What is spared ≤ what the state knows** about that line beyond what has been heard since — the data-processing step.
3. **Finite song, ordered once** (no rewinding).
4. For the *simple* form (s·g): lines are informationally independent (“strangers”). The MI form drops that assumption and still holds.
5. s and C are in the same units (bits).

It does **not** assume: a particular coding scheme, determinism, or that the listener is optimal — only that its state is ≤ C bits.

### Counterexample inside the assumptions?

**Not for the MI form.** The chain rule and H(S) ≤ C are tight: a state that is pure information about the next returns, fully used, meets the bound. The page’s hand examples (loop, two sections, etc.) stand on the bound, which is the right kind of tightness.

**For the original non-MI form, yes — the page already has it:** if B is nearly A, carrying A can spare on both, and one room pays for two returns. That breaks ∑ s·g ≤ C·(n−1) when s is counted per surface return without the conditional MI. The refined theorem is the one that survives.

### Verdict on A9

**Confirm** the mutual-information form. **Reject** any use of the original form with correlated lines. The proof is short, standard, and tight. The largest remaining caveat is practical, not formal: C over a whole song may differ from C over a few seconds (LISTENER_FACTS L2: number not fixed).

---

## A11 — How often a line must be heard

**Statement.** With at most c new bits taken in per hearing about the line being sung, and line size b, let h = ⌈b/c⌉. Then lines known whole ≤ min(m, k, (n−k)/(h−1)), and the bound on k and on known-whole is maximised at k = n/h, i.e. share of returns = 1 − 1/h, by singing each of n/h lines exactly h times (when n/h ≤ m).

### Is the proof complete?

**Yes, as a bound on a specific objective.**

(1) Knowledge of one line after j hearings ≤ min(b, c·j): correct if each hearing of that line contributes at most c bits about it, given everything else the listener holds.

(2) Total knowledge ≤ min(C, c·n): correct by the same counting and the room bound.

(3) D whole lines require at least h·D hearings of those lines, and the other k−D lines at least one each, so h·D + (k−D) ≤ n ⇒ D ≤ (n−k)/(h−1); also D ≤ m. Algebra correct.

The crossing point k = n/h is elementary calculus / discrete balancing.

### What it assumes

1. **At most c bits per hearing about the line being sung** (conditional on state and other lines).
2. **Lines are strangers** — a hearing of one is not a hearing of another.
3. **“Known whole” is all-or-nothing** — a line counts only when it can be reproduced without error.
4. **No loss between hearings** — the bound is achieved only by a listener that keeps what it learned.
5. **The objective being optimised is the number of lines known whole** (or a monotone of it).

### Counterexample / gap inside the assumptions?

**No counterexample to the inequality under those assumptions.** The algebra is tight when each of k = n/h lines is heard exactly h times and the listener keeps everything.

**There is a decisive gap about what is being optimised**, which the page already names and which formulas sharpened:

> The best point belongs to what is counted as gained, and not to the limit.

- If the listener values **lines known whole**, the optimum is 1 − 1/h.
- If the listener values **bits taken in** (partial knowledge allowed), the hill disappears: all-new can match any return schedule on total bits.
- If the listener values **ability to foretell the next event**, a different share can win.

So A11 is a complete proof that *under the known-whole objective and the c-bits-per-hearing model*, the best return share is 1 − 1/h. It is **not** a proof that listeners have that objective. LISTENER_FACTS L3 leaves the task open (“to be heard, or to be sung back”). Only under “sung back / known whole” does the best point attach.

**Second gap (order):** the theorem is blind to spacing. A A A B B B and A B A B A B are equal here; under A9 (room × time) and forgetting they are not. Combining A9 and A11 is not free — a schedule that is optimal for known-whole may be infeasible under the carrying bound, and conversely.

**Third gap (already stress-tested):** the “dose form” (bolder line ⇒ more hearings) failed on real songs. That does not break the theorem; it breaks the hope that makers aim at this optimum line-by-line.

### Verdict on A11

**Confirm** the formal bound and the location of the optimum *for the known-whole objective*. **Do not treat 1 − 1/h as a fact about listeners** until L3 is fixed as give-back / known-whole. The gap is not in the proof; it is in the link from the proof to the goal.

---

## Joint note

A9 is a hard constraint on every bounded listener (L2). A11 is a soft design optimum under an extra objective (a specialisation of L3). Together they say: stay inside the carrying rectangle, and if the task is to give lines back whole, prefer return share near 1 − 1/h. Neither alone is greatness; greatness still needs a second quantity that trades against pure carrying (as the room-and-time page already said).
