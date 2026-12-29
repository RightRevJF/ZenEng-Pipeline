# LEAST_ASYMMETRIES_KLEIN.md
29 Dec 2026.

**Goal.** A mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.

**Job.** Research vectors observed that a tune, its inversion, its reversal, and both form Klein's four-group. No single fact about listeners can break all three non-identity symmetries. Least set of asymmetries a listener must have so that a tune differs from its inversion, its reversal, and both. Stated as mathematics; for each, what in a person it corresponds to.

This is a check/answer page, not a new IDEA.

---

## 1. The group

Let G = {e, I, R, IR} be Klein's four-group acting on tunes:

| Element | Action on a note sequence |
|---------|---------------------------|
| e | identity |
| I | pitch inversion about a fixed centre (high ↔ low) |
| R | time reversal (play the tape backwards) |
| IR | both (retrograde inversion) |

G is abelian; every non-identity element has order 2; IR = RI.

A listener supplies a real-valued reading f (cost, Held path, sing-back score, …). The symmetries that survive are the stabiliser

Stab(f) = { g ∈ G : f(g·T) = f(T) for every tune T }.

We need Stab(f) = {e}. Equivalently: f separates T from I·T, from R·T, and from IR·T on a dense enough set of tunes (or on all tunes that are not themselves symmetric under that element).

---

## 2. Why one asymmetry is not enough

Each single asymmetry kills at most a subgroup of order 2, and leaves another non-identity element free.

| Single asymmetry | Kills | Leaves free |
|------------------|-------|-------------|
| Pitch-height cost (high ≠ low) | I (and usually IR) | R |
| Time-arrow / causal prediction | R (and usually IR) | I |
| Attack ≠ decay only | R | I |
| Scale-degree hierarchy about a tonic (if the tonic is fixed under I) | may kill I | R |

A function invariant under R is constant on {T, R·T}; one invariant under I is constant on {T, I·T}. No single order-2 asymmetry forces all three inequalities at once. That is the observation: the least set has size at least 2.

---

## 3. Least set of size 2

Two asymmetries suffice if they generate the dual of G — i.e. if their kernels intersect only at {e}.

**A1 — Vertical asymmetry (breaks I and IR).**  
A cost or salience that is not invariant under pitch reflection: high notes cost more (or less) than low notes, or tonic-above is not the same as tonic-below.

Formally: there exists a functional v on pitch such that v(p) ≠ v(I(p)) on a set of positive measure, and f depends on v non-trivially.

**A2 — Temporal asymmetry (breaks R and IR).**  
A cost or state update that is not invariant under time reversal: the past constrains the future differently from the reverse, or attack ≠ decay, or breath runs down and cannot be undone.

Formally: the state transition P(s_{t+1} | s_t, note_t) is not equal to the reverse kernel, so the path measure of T differs from that of R·T.

**Claim.** Under A1 and A2 together, Stab(f) = {e} for any f that uses both asymmetries (depends on vertical cost and on irreversible temporal update).

*Proof sketch.*  
- If g = I, A1 gives f(T) ≠ f(I·T) on a non-null set.  
- If g = R, A2 gives f(T) ≠ f(R·T).  
- If g = IR, then either A1 already separates T from IR·T (because IR flips pitch), or A2 separates them (because IR reverses time). If a particular f happened to cancel one, the other remains. For generic combination of A1 and A2 both inequalities hold.  
Hence only e fixes f.

Two is therefore necessary (section 2) and sufficient (this section).

---

## 4. What in a person each corresponds to

| Asymmetry | Mathematical role | Correspondent in a person (LISTENER_FACTS and body) |
|-----------|-------------------|------------------------------------------------------|
| **A1 Vertical** | Breaks I and IR | **Voice and body:** higher pitches cost more breath and effort than lower ones; the larynx and resonance are not symmetric under reflection about a pitch centre. Also: vestibular / spatial “up” is not the same as “down”. L1 (sameness under transposition) does *not* supply A1 — pure transposition is vertical translation, not reflection; A1 is specifically about reflection asymmetry. |
| **A2 Temporal** | Breaks R and IR | **Breath and causality:** a phrase is sung on a breath that runs down and cannot be un-exhaled; attack and decay of a note are not time-symmetric; prediction runs from past to future (the listener knows where they are, L4, and what has been heard constrains what comes next). A pure reversible computer would lack A2; a living singer does not. |

No third asymmetry is required for the Klein group of these four transforms.

---

## 5. Relation to the reading window’s proposed single fact

The reading window proposes one fact: *a song is sung by a body, a voice on a breath* (larger steps cost more; high costs more than low; the breath runs down and cannot be undone); and the beat exists for people singing together across the waits.

That single prose fact **already contains both A1 and A2**:
- “high costs more than low” = A1  
- “the breath runs down and cannot be undone” = A2  

So as a package it breaks the whole group. As a *count of independent asymmetries* it is still two; they are packaged in one bodily fact. That is consistent with the lower bound of section 2: one *independent* asymmetry is not enough; one *body* can carry two.

**Can the single-fact proposal be broken?** Only by exhibiting a listener that has the body/breath fact yet still scores some non-symmetric tune the same as its I-, R-, or IR-image. If breath-down and high-cost are both active in the scoring function, the mathematics of section 3 says no. The proposal survives as a sufficient package; it does not collapse the lower bound that two independent asymmetries are needed.

---

## 6. Minimal statement for the ledger

**Least set:** two asymmetries — vertical (pitch reflection) and temporal (irreversible directed time).  
**Necessary:** one is not enough (group order).  
**Sufficient:** both together force Stab(f) = {e}.  
**In a person:** high ≠ low in vocal effort; breath and causal prediction cannot be run backwards.  
**Packaging:** both can sit inside one stated fact about a singing body; they remain two mathematical asymmetries.

---

## 7. What this does not claim

- It does not say every human listener has both asymmetries in every score they compute (fatigue, inattention, or a purely rhythmic task might suppress one).
- It does not fix the numerical strengths of A1 and A2.
- It does not by itself give a greatness measure; it only says which symmetries a judging function must break to treat a tune as different from its three images under G.
