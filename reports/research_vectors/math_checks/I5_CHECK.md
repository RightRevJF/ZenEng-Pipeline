# Checking I5, "The words and tune take turns", as mended 15 Dec 02:44 (research vectors, under ORDER_never_idle)

**Mantra: engine checked** (I5's page and `i5_share.py` on luthier-v8-stage1 at 8a875737; judging research's I5_CHECK and I5_RECHECK as the standard); **goal** (a derivation is judged first on whether its steps hold); **mathematics first** (made-up cost vectors only: `i5_check_probe.py`, `i5_check_form.py`). No song and no P1 record was read.

| step | holds? | why |
|---|---|---|
| 1. two costs per word, S and T | **holds** (as stated tools) | S is a parse, T a profile; both computed from the page; T moves with the key. |
| 2. the collision cost is S·T | **holds as a stated choice, not as a consequence** | See B. |
| 3. chance E = (ΣS)(ΣT)/n | **holds exactly** | 200 of 200 random lines: the mean of CO over every reordering equals E. |
| Mended law: CO, on pairs with the same words and the same tonal total per line | **holds** | With the words and ΣT the same, E is the same on both sides, so CO and CO − E order every pair alike (200 of 200). The main effect is held, as intended. |
| "It is more" | **does not meet the order's item 4 as written; a bound is already in the steps** | See A. |

## A. The law is monotone as written, but the steps already give an optimum
The mathematics order asks for a bound, an optimum or a balance, not "higher is better". I5 says lower CO is better and "the axioms give no reason a setting can avoid too much". But step 3's own frame gives a **bound**. By the rearrangement inequality, for a line's fixed costs, CO ≥ CO_min = Σ S(ascending) · T(descending): the costliest words on the most stable notes. Equality holds only for that pairing. This was checked: the minimum over all reorderings equals the sorted-opposite sum in 200 of 200 random lines. So I5 can state its law as nearness to a derived optimum, for example (CO − CO_min) / (E − CO_min), which is 0 at the optimum and 1 at chance. Under I5's filter it orders pairs as CO does **only when the two sides share the same multiset of tonal costs**, not merely the same total (C). For test songs to choose; nothing is asked of the data.

## B. The product is one form among several, and the form decides some pairs
Fedorenko et al.'s 2×2 shows an interaction exists. It does not fix the form of the interference. Any form that grows with both costs and rewards pairing the high with the low has the same optimum (A). But between two non-optimal settings, forms can disagree. Made-up line, S = (1, 0, 1, 3):
- setting a: T = (0.35, 0.60, 0.17, 0.35); setting b: T = (0.60, 0.35, 0.35, 0.17); same multiset.
- Σ S·T: a 1.570, **b 1.460** (b kept).
- Σ S·T²: **a 0.519**, b 0.569 (a kept).
So the product is "stated, not read", like the DLT's form. **Suggestion:** report how many counted P1 pairs keep their order under S·T² as well, so a reading does not rest on the form.

## C. "The same tonal total" admits more than a move
Σ T equal within 0.01 also admits two mild colours traded for one strong one (S = (3, 0, 1, 0): T (0.3, 0.3, 0, 0) against (0, 0.6, 0, 0); CO 0.90 against 0.00, E 0.60 on both). E is equal, so the interaction reading is sound. But the page says the filter keeps pairs where "the colour moved between words, not added or removed". If a move is what is meant, the filter is "the same multiset of T per line". If any equal total is meant, the words should say so. A wording choice.

## Nit (code)
`selftest` check 6 still asserts properties of CO_C, which the page has withdrawn, and `avoid()` still returns CO_C. Harmless; it may confuse a reader of the output.

## Verdict
Steps 1 and 3 and the mended filter hold. Step 2's product is a stated choice that decides some orderings (B). The law as written is monotone, but its own steps give a derived optimum (A). Nothing here blocks a P1 reading under the page's filter. A and B are offered to test songs; C is wording.
