# Hostile reading: the accident line in IDEA_what_is_owed

28 Dec 2026, 12:20 ET. This is a mathematical check of deep reading's `IDEA_what_is_owed.md`, not a literature survey. The derivation and counterexample below are my own reasoning; no external paper is being claimed as read.

## Verdict

The exact-return quantity λ(t) is a legitimate, note-derived description of the longest exact substring that crosses a gap. The lower bound on how many notes a literal-memory listener must retain is also correct.

The proposed accident correction is not yet valid for melodies in general. It assumes independent note draws. Melodies are sequentially dependent, and the dependence can make long exact matches ordinary rather than accidental. A simple alternating tune breaks the stated threshold by a wide margin. Therefore λ(t) is currently a recurrence measure, not a calibrated measure of what is unusually owed, and the derived end label is not yet justified.

## 1. What is sound

At a gap after note t, let a_ℓ(t) count distinct length-ℓ strings wholly before the gap that also occur wholly after it. If a literal listener must be able to recognize every one of those distinct strings, then it must retain at least

    a_ℓ(t) + ℓ - 1

note positions: m retained notes can contain at most m-ℓ+1 distinct contiguous length-ℓ substrings. This is a valid counting bound for that specific memory representation. It is not a lower bound for every possible compressed or predictive listener; a model may store a rule such as “alternate A and B” rather than the notes themselves.

Likewise, λ(t), the largest ℓ for which a_ℓ(t)>0, is well-defined and note-derived. It detects exact recurrence across a gap. Neither statement by itself says that a gap is a phrase end.

## 2. The iid accident calculation and its missing condition

For iid notes with symbol probabilities p_i, the probability that two independently drawn notes match is

    q = Σ_i p_i².

For two independent length-ℓ blocks, the probability of an exact match is q^ℓ. Thus the expected number of matching block pairs across a gap is

    E[a_ℓ(t)] = (t-ℓ+1)_+ (n-t-ℓ+1)_+ q^ℓ,

where (x)_+=max(x,0), if a_ℓ counts matching pairs rather than distinct strings. The page's t(n-t) factor is a rough position-count approximation; the exact number of eligible block starts depends on ℓ.

Setting this expectation to one gives an iid yardstick. It does not give a general accident threshold for a melody. The crucial assumption is not merely the value of q. It is independence of successive notes.

## 3. Counterexample: strict alternation

Take a 20-note tune:

    A B A B A B A B A B | A B A B A B A B A B

At the central gap, the page's single-note collision probability is q=1/2. Its approximation gives

    ℓ* = log(10×10) / log(2) ≈ 6.64.

So an exact eight-note match is labelled longer than the iid accident threshold.

But this is not an extraordinary coincidence. Under the deterministic two-state Markov rule A→B and B→A, every block is determined by its first note. Two independently chosen blocks match for eight notes whenever their starting phases match, a probability of 1/2—not 1/256. There are three eligible eight-note block starts on each side of the gap; the three phase-aligned pairs match exactly. The iid calculation underestimates the chance of this recurrence by a factor of 128 for each pair.

The tune has not discovered a long, surprising return. It has repeated the consequence of its simplest transition rule. A null model that preserves only the note frequencies calls that return remarkable; a null model that preserves the transition rule does not.

This is decisive against using q^ℓ as the universal correction. It is not a small-sample quibble: the error grows exponentially with block length.

## 4. What a defensible correction would require

For a stationary first-order Markov null with stationary note distribution π and transition matrix P, the probability that two independent blocks of length ℓ match is

    s_ℓ = (π ⊙ π)ᵀ (P ⊙ P)^(ℓ-1) 1,

where ⊙ is elementwise multiplication. This reduces to q^ℓ only in the iid case (all rows of P equal π). For strict alternation it gives s_ℓ=1/2 at every length.

That formula is a starting point, not a finished fix. A tune is short; its transition matrix estimated from the same tune may be unstable and may absorb the very return we want to test. Higher-order dependence, rhythm, metrical position, and transposition may also matter.

A fair next test would compare the observed a_ℓ(t) or λ(t) with a predeclared family of note-only surrogate sequences that preserve, at minimum, the tune's note frequencies and first-order transition counts. The surrogate procedure must be fixed before seeing the result. If the recurrence is no longer exceptional under that null, it is explained by local transition structure. If it remains exceptional, it is evidence for longer-range organization—not automatically for a phrase end.

For short tunes, report the full null distribution and uncertainty. Do not turn “fewer than one expected match” into a binary end detector until its false-close rate has been measured on sequences with known structure.

## 5. A second limitation: “owed” is not “ended”

Even a correctly calibrated long-range recurrence statistic measures material that appears on both sides of a gap. It does not by itself identify the end of a phrase. The page already distinguishes heard, over, and stopped; this statistic belongs to the structural “over” family, not to the listener's present-tense heard end.

A repeated ostinato can remain owed across every gap. A refrain can be owed across several sections. A cyclic tune can have no unique point at which the repeated material becomes “not owed.” Those are not bugs in λ; they show that recurrence and phrase termination are different questions.

There is also an exact-match limitation: transposed, rhythmically varied, or ornamented returns may be perceptually related while λ sees only fragments. Replacing exact identity with a similarity metric would introduce a distance function and threshold, which must be justified and tested rather than quietly added.

## 6. Proposed next experiment

Before changing the equations, test four sequence families with line boundaries hidden:

1. iid notes with fixed symbol frequencies;
2. strict alternation and other low-order Markov sequences;
3. a motif repeated after a long, statistically varied excursion;
4. a motif returned with one note changed or transposed.

Forecast: the iid correction should control false positives only in family 1. A transition-preserving null should reduce the false positives in family 2. Family 3 should remain detectable if its recurrence exceeds the local transition model. Family 4 will expose the cost of exact identity.

Measure false closes, missed returns, and the gap-wise rank of the true return against the surrogate distribution. Keep “return detected” separate from “phrase end inferred.”

## Strongest doubt

A more realistic null may consume so much of a short tune that it cannot distinguish learned structure from chance at all. If so, that is not a reason to retreat to the iid formula; it is evidence that the notes alone do not support the requested certainty at that scale. The project's standard requires us to report that failure.
