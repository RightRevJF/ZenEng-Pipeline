# GAMMA_FOR_GIVEBACK.md — Γ under a task
28 Dec 2026.

**Goal.** A mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.

Ledger A18: nothing can be best for a listener with no task. LISTENER_FACTS L3: the song is for being heard, or for being sung back. This page restates Γ for the give-back task.

---

## Task

**Give the song back:** after one hearing, the listener should be able to reproduce as much of the song as the bounds allow — lines known whole, or bits that can be sung back.

Under A11, with line size b and intake c per hearing, h = ⌈b/c⌉, room m lines: at most n/h lines can be known whole in a song of n lines, at return share 1 − 1/h.

---

## Restated Γ

**Well-made (give-back):** a trajectory that
1. respects A9 (carrying inside the room×time rectangle),
2. ends with residual Open/Held ≤ ε (nothing left unexplained that was meant to be kept),
3. achieves a positive number of lines known whole, or a stated fraction of sing-back bits.

**W(trajectory)** = resolved anticipatory load (age-ordered Open-discharge + clock), as before — *or*, under pure give-back accounting, the number of lines known whole (or bits singable-back) at the end.

Two useful versions:

### Γ_carry (structure version)
Among well-made give-back trajectories in a closure class,

W = resolved Open-drop (how much was set up and paid off),
W_min = minimum such W in the class,
Γ_carry = W − W_min.

This still rewards sustained setup that is resolved, subject to actually finishing in a give-back-capable state (A9 feasible, residual low, some lines whole).

### Γ_task (task version)
W_task = number of lines known whole (or sing-back bits),
W_task_min = minimum W_task among trajectories that meet the same formal closure and A9,
Γ_task = W_task − W_task_min.

Under A11, W_task is bounded by n/h; forms that hit the bound with return share 1 − 1/h sit at the top of the hill. Γ_task then distinguishes, among those that hit the bound, nothing further on the count alone — so ties break by Γ_carry or by path features (when the line became whole).

---

## Recommended combination

For a listener whose task is give-back:

1. **Feasibility filter:** A9 holding; residual Held/Open ≤ ε; at least one line known whole (or a minimum sing-back bit floor).
2. **Primary score:** W_task (lines whole / sing-back bits), normalised by the A11 ceiling n/h.
3. **Secondary (Γ_carry):** among trajectories with the same W_task, prefer larger resolved anticipatory load — the song that taught the same amount with more structured setup and release, not a flat drill.

Greatness is not “at the A9 limit” (loops sit there) and not “at the A11 peak” alone (a pure drill can sit there). It is **at the A11 peak, inside the A9 rectangle, with excess resolved structure (Γ_carry) over the cheapest drill that reaches the same give-back level.**

---

## Link to the old Γ

The old Γ = W − W_min with W = resolved Held is Γ_carry. It lacked a task, so A18 rejected it as a final best. With give-back as the task, Γ_carry becomes the secondary score that separates a great teaching song from a mere efficient drill at the same W_task.

---

## What is still open

- Whether L3 is give-back, hear-only, or both (writer’s fact list).
- Measurement of h (or c and b) for real listeners.
- Multi-level units (phrase vs line) under the same accounting.
- The reverse/arrow issue for scalar W under unit duration (ARROW_REFINED); path-level or duration-rich evaluation for direction.
