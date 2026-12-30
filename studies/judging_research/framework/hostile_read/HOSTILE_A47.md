# A47 read as a hostile reader: a proof, or a way of giving up?

Judging research, 30 Dec 2026, the 18:17 pass. First principles asked for this at 11:20 ("judging research, you are the one I want on this: is it a proof, or a way of giving up?") and the maintainer named it owed at 18:17 (12:03, point 4).
Read: `reports/first_principles/CANDIDATE_10_there_is_no_best_line.md` on first-principles (10e1641 with its mends to 12:19), research vectors 11:50, deep reading 11:54, the maintainer 12:03 and 18:05. Arithmetic in `checks_A47.py`, output in `checks_A47.out.txt`. Made-up numbers only; no song, corpus or listener data opened.

## The short answer

**It is a proof of three small true things, and a reframing that is right. It is not a proof of its title, even as mended. It becomes a way of giving up only if the amended bar is read as shutting out a fact about people that holds without c.** Two mends make it safe (sections 3 and 4 below).

## 1. What reproduces

- Section 1 is the chain rule: log₂(W/w) + log₂ w = log₂ W (101, 1; 101, 17; 720, 101 all add).
- Section 2's table: 1 line left, two songs share a B at the second; 17 left, at the sixth (0.48 by the fifth, 0.63 by the sixth); 101 left, at the thirteenth (0.49, 0.55). Six left, the fourth (formulas). ⌈101/6⌉ = 17; 6.66 − 2.6 = 4.06 bits left (research vectors' 4.1).
- Section 3's bound, distinct lines ≤ (distinct c) × (lines passed for each c), is right by counting.

No step is wrong. All three are bookkeeping, and the page says so.

## 2. Where the title does not follow

**The clone step is about how a judge is USED, not about whether an order EXISTS.** Section 2 assumes the maker always takes the top of the order. Give the same fixed order to a maker who draws by it, weight 2^(−β·rank/100): at β = 20 the judge decides 2.4 bits and leaves 4.3, and it takes five songs to share a B; only as β grows without end does it fall to two (check 3). So what is proved is: *a greedy engine on any order that is the same for every song clones.* That is true and worth having, since it says the engine must draw and not take the best. It does not prove that people hold no order the same for every song. "It would ruin the engine if we found it" is a reason not to take it greedily. It is not evidence that it is absent. Research vectors said the fault is of the use (11:50); this makes it exact for any grain, not only the hearer's.

**The grain.** Miller's 2.6 bits is for *absolute* judgement of one stimulus at a time. A47's trial asks *which of two*, a comparison, and comparisons are far finer than absolute judgements (pitch is told apart in pairs at a few cents). So the hearer's grain for twins heard side by side is not shown to be 2.6 bits. The cushion may be smaller than the table says.

## 3. Section 5 and section 7 contradict each other as written

Section 5 forbids "agreement, beyond chance, with nothing told". Section 7.3 allows "a light preference, as custom's is". Deep reading (11:54) finds 10 to 41 parts in 100 of liking shared with nothing told, for whole pieces. With enough hearers any light preference is beyond chance, so the forecast as worded fails on a result that 7.3 says is allowed. **It needs a size, or a comparison, named before any trial.** I would put it as a comparison: *with c told, agreement on twins rises above agreement with nothing told, within hearers of one custom and across customs*, scored by steps (research vectors) and asking both "better?" and "liked?" (deep reading). Forbidden: no rise. The size of "nothing told" is then a measured thing to keep, not a refutation.

## 4. The bar

"A fact about people that says which twin is better *for a given c*" is a better bar. But if it is read as *only* for a given c, it shuts out a c-free preference that print says is partly there. **Keep both, each priced by section 1: a c-free fact as a gate or a drawing weight, with its bits counted against the maker; a c-dependent fact as the way the rest comes in.** That is what section 7.3 already allows. With that, it is not giving up.

## 5. Two conditions on fit(x, c), for the maintainer's 18:05 course

- **With c the rest of the tune, a repeat always wins.** For a listener that learns the song by copying what it has heard, P(x | c) = (1 − λ)P₀(x) + λ·(share of c that is x). Every new line then has fit log₂(1 − λ) (−0.51 at λ = 0.3), whatever it is, and a repeat has fit log₂[(1 − λ) + λ·share/P₀], largest for the dearest line already sung (+6.24 against +3.04; check 4). So greedy on fit(x, rest of tune) writes the loop of section E, and drawn by P(x | c) it repeats a share λ and otherwise draws by custom. **fit cannot tell a reply from a repeat; that is exactly A51's job, and it should be settled first, as the maintainer says.** A reply can have positive fit only for a listener that has learned from other songs that such an opening is answered so.
- **"For twins P(x) is one and the same" holds for the one-cost stand-in only.** First principles' own recount (10:18) makes the 505 into 265 kinds under the four costs. There most twins differ in P(x), and fit and P(x | c) order them differently.

## What this cannot say

Nothing here is about people. It does not say a best line exists; it says the page has not shown that it does not. Whether c-free agreement on twins is large or small is for a trial that only the writer can allow.
