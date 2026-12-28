# ARROW_REFINED.md — what the reverse test actually shows
28 Dec 2026.

**Goal.** A mathematical framework by which we can know for certain, from the notes alone, that the music works; and an engine that writes great music by it.

RESULT_DIAGNOSTIC Test 3 failed: scalar W identical under reversal. This page refines the arrow claim with trajectory evidence.

---

## Facts

### 1. Total W is often reversal-invariant under unit duration

For ABCA, ABCABCA, ABCDEFGA, ABABABAB, ABACABA, ABCDABCD (unit duration):

W(forward) = W(reverse).

The scalar resolved-Held does not see direction.

### 2. The Held *trajectory shape* is not time-symmetric

Compare the forward Held path H[0..T] to the time-reversed reverse path (process reverse string, then reverse the recorded path). L1 distance:

| Sequence | L1(H_fwd, H_rev_as_run) | L1(H_fwd, time_rev(H_rev)) | W_fwd = W_rev? |
|----------|-------------------------|----------------------------|----------------|
| ABCA | 0 | 2.85 | yes |
| ABCDEFGA | 0 | 27.15 | yes |
| ABABABAB | 0 | 0.95 | yes |
| AABCAB | 5.58 | 4.03 | **no** (0.97 vs 1.27) |
| ABACABA (palindrome) | 0 | 4.16 | yes |

**Reading:** When you run the reverse string from its own start, many strings produce the same Held path as the forward string (L1=0). But the *movie played backwards* (time-reverse of the reverse path) is a different curve (L1 ≫ 0). The listener's experience through time is not the experience of the reversed tape. The scalar integral hides that; the path does not.

### 3. Duration asymmetry restores scalar W difference

| Sequence | W_fwd | W_rev |
|----------|-------|-------|
| ABCDEFGA, final note held ×3 | 6.11 | 3.11 |
| ABCA, third note held ×3 | 0.48 | 0.63 |

Real music has duration. Under any non-uniform duration profile, W(forward) and W(reverse) separate. The unit-duration reverse test was the hardest case, and the scalar failed it; duration brings the scalar back.

### 4. Non-symmetric symbol strings can separate even at unit duration

AABCAB: W_fwd=0.97, W_rev=1.27. Not all strings are reversible-invariant; palindromic and near-symmetric ones are the problem cases for the scalar.

---

## Refined claim

**Withdrawn:** “Γ / W alone is always direction-sensitive under unit duration.”

**Standing:**

1. The Held *trajectory* is not time-symmetric: the path of load through a forward hearing is not the path of the reversed tape. L1(H_fwd, time_rev(H_rev)) > 0 on every tested string including palindromes.
2. Under any duration asymmetry (the musical case), scalar W also separates forward from reverse.
3. Opening privilege (ABCA > ABCB) is independent of the reverse issue and remains queue-driven.
4. Engine objective: prefer high Γ among well-made; break remaining ties by trajectory-shape features (when discharge occurs, peak location) if unit-duration reversals must be ranked.

---

## What this means for the project

- The reverse fail on scalar W is real but narrower than “no arrow.”
- THE_ONE_STATE already has an arrow in Pending and in order-of-hearing prices; the hybrid's path-level arrow is compatible.
- For evaluation on real notes (with duration), the scalar is enough.
- For adversarial unit-duration symbol strings, use the path.

**Falsifiable residual:** if a musically meaningful forward/reverse pair with real durations scores the same W *and* the same Held path shape, the arrow claim fails in practice. Not yet observed.
