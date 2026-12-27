# CLOSURE_ABCA.md — what makes A B C A a closed thing
27 Dec 2026.

**Goal.** A mathematical framework by which we can know for certain, from the notes alone, that the music works; and an engine that writes great music by it.

The question: what makes A B C A a closed thing to a listener told nothing about music? Not the custom that “a return of the opening is an ending.” The cause.

---

## 1. The hole

A listener that keeps the shortest description within a memory limit hears that the fourth line is cheap (A has been seen before). It does not hear that anything has ended. Every placement of a phrase boundary costs the same. Description cost alone cannot mark the return as a close.

---

## 2. The mathematics

Use predictive information under a fixed memory limit M (as in PREDICTIVE_INFORMATION.md).

At each moment t the listener holds:

- Learned(t) = I(x_{t−M:t} ; x_{future})
- Foretold(t) = I(x_{t−M:t} ; x_{t:t+k}) for a short horizon k
- Held(t) = Learned(t) − Foretold(t; short)

Held is the residual mutual information that has been accumulated but not yet realised in a reduction of immediate future uncertainty. It is what the past still “owes” the future.

**Claim.** A return of the opening closes the phrase because it is the unique continuation that discharges the Held that was created by the opening itself.

When A is first heard, it generates predictive structure: possible continuations, possible returns, possible departures. That structure is stored as Held. B and C are consistent with that Held but do not fully realise it; they may even increase it (new options, new gaps). When A returns, two things happen at once:

1. The return is cheap to describe (Learned already contains A).
2. The return realises the specific predictive content that A itself had placed in Held — namely, the possibility of A’s own reappearance as a completion.

No other line discharges that particular component of Held. A return of B would be cheap if B had been stored, but it would not discharge the Held that A generated. Only the return of the opening matches the open predictive account that the opening created. The discharge of that account is the formal content of “closure.”

In symbols: let H_A be the component of Held that was written by the first A (the mutual information between the memory state after A and the event “A occurs again”). Then:

- after A B C, H_A is still positive,
- on the second A, H_A is discharged,
- Held falls by (at least) H_A,
- the drop in Held is the quantitative mark of closure.

Description cost sees only that the second A is cheap. The Held account sees that a specific debt has been paid. That is the difference.

---

## 3. Made-up example worked by hand

Four lines, memory M = 3 lines (so the first A is still inside memory when the fourth line arrives).

Line 1: A = [C G]  
Line 2: B = [Am F]  
Line 3: C = [Dm G]  
Line 4: A = [C G]

Hand profile:

| After line | Learned | Foretold (short) | Held | Note |
|------------|---------|------------------|------|------|
| 1 (A)      | low–mod | low              | rising (H_A opened) | A writes a predictive debt: “A may return” |
| 2 (B)      | rising  | low–mod          | high  | B does not discharge H_A |
| 3 (C)      | high    | mod              | high  | C does not discharge H_A |
| 4 (A)      | high    | high             | drops by H_A | second A realises the debt A itself created |

Compare three alternatives for line 4:

- **A B C A** (return of opening): Held drops by H_A. Closure mark present.
- **A B C B** (return of second line): B is cheap to describe, but H_A is not discharged; Held stays elevated. No closure mark from the opening’s account.
- **A B C X** (new material): neither cheap nor discharging; Held may rise. No closure.

Only the return of A produces the selective discharge of the Held that A created. That selective discharge is what the listener can feel as “ended” without being told any musical custom. The description-cost listener hears only “cheap.” The predictive-information listener hears “the debt that the opening wrote has been paid.”

---

## 4. Relation to the one state

This is the same Held that PREDICTIVE_INFORMATION.md identified as the residual predictive information not yet realised. Closure is a particular kind of discharge of Held: the discharge of the component that was written by the material that is now returning. Γ (greatness) already needed Held as the carrier of W; the same Held now supplies the mark of phrase closure without any extra musical rule.

---

## Status

Closure of A B C A is the selective discharge of the predictive debt that A itself placed in Held. Description cost alone cannot see it; predictive information under finite memory can. One made-up four-line example distinguishes the return of the opening from the return of a middle line and from new material. No custom was assumed.
