# MATCH_AND_FIX.md — diagnosis and the next design step
20 Dec 2026.

**Goal.** A mathematical framework by which we can know for certain, from the notes alone, that the music works; and an engine that writes great music by it.

## 1. The three numbers the maintainer required

Run of the residual module (as it stood after the 19 Dec commit) on three hand-made symbol sequences:

| Sequence | J | total discharged | leftover |
|---|---|---|---|
| Nursery-like repeating structure | 416.5 | 102.7 | 0 |
| Same symbols scrambled | 617.4 | 136.8 | 0 |
| One line of noise played twice | 738.1 | 158.5 | 0 |

The scramble and the repeated noise both outscore the structured tune. This matches the test-songs reading (damage raises the score; through-composed / noise high). The design’s claims are not realised in the code.

## 2. Immediate code fault

In the module, residual is added to `store[ctx]` and then, in the *same* iteration, that same `ctx` is discharged. No history is ever carried across steps. Consequently:

- every residual is paid the moment it appears,
- tagging does nothing,
- the answers to shuffles, fading loops and persistence are absent.

**Fix (mechanical):** accumulate residual under the generating history; only a *later* step whose history matches may discharge. The generating step itself never discharges.

## 3. The deeper question: what is a “match”?

Exact match → a varied return discharges nothing (contradicts the aim that varied can beat literal).  
Loose match → a shuffle’s pieces can still match (re-opens the shuffle failure).

**Principled rule that uses no free similarity constant:**

A later history \(h'\) discharges residual stored under an earlier history \(h\) only to the extent that the *conditional distribution* learned under \(h\) assigns higher probability to the symbols that actually follow \(h'\) than the background (marginal) distribution does. In other words, discharge is proportional to the reduction in surprisal of the return material *relative to the prediction that h itself licensed*.

Formally, let \(q_h\) be the empirical conditional recorded when residual was stored under \(h\). Let \(r_{\text{return}}\) be the surprisal of the return symbols under \(q_h\), and let \(r_{\text{bg}}\) be their surprisal under the song’s overall marginal. The discharged mass is
\[
\Delta = \bigl(S[h] \cdot \max(0,\, r_{\text{bg}} - r_{\text{return}})\bigr)^p.
\]
- If the return is exactly what \(h\) predicted, \(r_{\text{return}}\) is low and discharge is large.
- If the return is a mild variation still licensed by \(q_h\) (higher probability under \(q_h\) than under the marginal), discharge is still positive and can exceed that of a pure literal if the literal has already been fully predicted (residual near zero).
- If the return is unrelated (a shuffle piece or pure noise), \(r_{\text{return}} \approx r_{\text{bg}}\) or worse, so \(\Delta = 0\).

No hand-chosen distance threshold appears. The only comparison is between two surprisals that are already computed from the song’s own counts.

This also restores directionality: a residual generated early can be discharged late, but a residual generated late has no future in which to be discharged, so the temporal weight and the leftover-store terminal penalty together give the arrow without a pure crescendo.

## 4. Next implementation step

1. Correct the discharge timing (carry histories across steps).
2. Replace the exact-match discharge with the surprisal-reduction rule above.
3. Re-run the three hand sequences; the nursery must outscore both the scramble and the repeated noise.
4. Only then invite the test-songs window to read again.

Until those three numbers come out in the right order, the module is not the design.
