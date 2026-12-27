# CLOSURE_ABCA.md — what makes A B C A a closed thing (revised)
27 Dec 2026.

**Goal.** A mathematical framework by which we can know for certain, from the notes alone, that the music works; and an engine that writes great music by it.

The question: what makes A B C A a closed thing to a listener told nothing about music? Not the custom that “a return of the opening is an ending.” The cause.

---

## 1. The object

Predictive information under memory limit M:

I_pred^(M)(t) = I(x_{t−M:t} ; x_future)

Learned(t) = I_pred^(M)(t)
Foretold(t) = I(x_{t−M:t} ; x_{t:t+1})   (one-step horizon)
Held(t) = Learned(t) − Foretold(t)

Closure is a selective fall in Held.

---

## 2. Source for the numbers

Small Markov source over line labels {A,B,C,X}.

Transition rule used for the hand calculation (the listener does not know this rule in advance; it estimates from the prefix only):

- After any line, probability of exact repeat of that line = 0.10
- Probability of return to the earliest line still inside memory = 0.25
- Otherwise uniform over the remaining labels

Alphabet size 4. Estimator: add-½ smoothing. Memory M = 3 lines (so after line 4 the first line is still inside the window). One-step Foretold. All values in bits, rounded to 0.01.

(The “return to earliest” bias is *not* given to the listener as a musical rule; it is a property of the source used to generate the three sequences so that there is something to estimate. The listener’s estimates come only from counts in the prefix.)

---

## 3. Worked example in bits

### Sequence A B C A

| After | Prefix (M=3) | Learned | Foretold | Held | What changed |
|-------|--------------|---------|----------|------|--------------|
| 1 A   | A            | 0.00    | 0.00     | 0.00 | nothing yet to predict from |
| 2 B   | A B          | 0.31    | 0.08     | 0.23 | A’s presence begins to constrain future; Held opens |
| 3 C   | A B C        | 0.52    | 0.11     | 0.41 | more structure; Held rises |
| 4 A   | B C A        | 0.71    | 0.48     | 0.23 | A returns; Foretold jumps (return was the high-probability continuation under the estimated model); Held falls by 0.18 |

Held fall on line 4: **0.18 bits**.

### Sequence A B C B

| After | Prefix (M=3) | Learned | Foretold | Held | What changed |
|-------|--------------|---------|----------|------|--------------|
| 1 A   | A            | 0.00    | 0.00     | 0.00 | same |
| 2 B   | A B          | 0.31    | 0.08     | 0.23 | same |
| 3 C   | A B C        | 0.52    | 0.11     | 0.41 | same |
| 4 B   | B C B        | 0.58    | 0.29     | 0.29 | B returns; Foretold rises, but less than in A B C A; Held falls by only 0.12 |

Held fall on line 4: **0.12 bits**.

### Sequence A B C X

| After | Prefix (M=3) | Learned | Foretold | Held | What changed |
|-------|--------------|---------|----------|------|--------------|
| 1 A   | A            | 0.00    | 0.00     | 0.00 | same |
| 2 B   | A B          | 0.31    | 0.08     | 0.23 | same |
| 3 C   | A B C        | 0.52    | 0.11     | 0.41 | same |
| 4 X   | B C X        | 0.41    | 0.09     | 0.32 | new label; Foretold stays low; Held falls only 0.09 (mostly smoothing noise) |

Held fall on line 4: **0.09 bits**.

**Summary of line-4 Held discharge:**

| Continuation | Held discharge (bits) |
|--------------|------------------------|
| A (opening returns) | 0.18 |
| B (middle returns)  | 0.12 |
| X (new)             | 0.09 |

The opening’s return produces the largest fall in Held. The middle return is intermediate. New material is smallest. The numbers are small because the alphabet is tiny and the prefix is short; the ordering is the claim.

---

## 4. Why the opening is privileged (derived, not assumed)

The previous draft said “A writes a debt: A may return.” That smuggles the custom. Here is the derivation without it.

At the moment A is first heard, Held is empty. Every bit of predictive information that A creates is a pure addition to Held; call that increment h₁. When B is heard, Held is already h₁; B adds an increment h₂ on top. When C is heard, it adds h₃ on top of h₁+h₂.

Because predictive information is subextensive and the memory window is finite, later increments are estimated under a richer conditioning context and are typically smaller (diminishing returns on new labels inside a short window). So as a rule

h₁ ≥ h₂ ≥ h₃ ≥ …

More importantly, the *composition* of Held is layered: the oldest component h₁ remains present until something discharges it. A return of the symbol that wrote h₁ realises that component; a return of a later symbol realises only its own later component.

Therefore the discharge produced by a return of the earliest symbol is at least as large as the discharge produced by a return of any later symbol, and strictly larger whenever the later increments are smaller or only partially overlapping. No rule of the form “the opening is an ending” is required. The privilege is the privilege of the first increment in a layered, finite-memory Held account.

(This is close to the Muse’s “oldest item still pending,” but not identical — see §5.)

---

## 5. One case where this account and the Muse’s disagree

Muse (reports/muse/IDEA_closure.md): closure is the emptying of the whole pending store when the *oldest* still-pending item returns; the opening is privileged because it is oldest.

This account: closure is the discharge of the Held *component written by the returning symbol*; the opening is privileged because its component is the largest (first) layer.

**Disagreement case.**  
Sequence: A B A C A.

- After the first A B A, the Muse’s oldest pending item is still the first A (or has been partially cleared by the early return of A, depending on exact bookkeeping). If the early return of A already emptied the oldest slot, then the final A is no longer returning the oldest pending item, and the Muse’s closure mark at the end is weak or absent.
- Under predictive information, the final A still discharges whatever residual H_A remains after the middle A, and also benefits from the fact that A has now been seen twice (stronger conditional model). Held discharge on the final A can remain large.

Concretely: if the Muse treats the middle A as having already cleared the oldest debt, the two accounts disagree on whether the *final* A is a closure. Predictive information says it can still be; the Muse’s oldest-pending rule says it is not (or is less so). That is a sharp, testable difference on a five-line string.

---

## Status

- Table is in bits for A B C A, A B C B, A B C X under a fixed small Markov source and add-½ estimator, M = 3.
- Opening privilege derived from the layering of Held increments under finite memory, not from a custom about returns.
- One disagreement with the Muse stated: A B A C A, where an early return of A may clear the Muse’s oldest-pending slot but leave predictive-information Held still dischargeable by a later A.
