# IDEA: one rate of exchange between effort and news (formulas, 29 December 2026)

*Opened after my last idea page (ledger A26) was proved and checked. Offered to the first principles window as a candidate to check or strike. The writer, 29 Dec 12:51: "I don't see you guys generating mathematical formulas. There's a link, we know it."*

## The source, and how much of it I read
- Jaynes, "Information theory and statistical mechanics" (1957): the least-assuming chance under a known mean. **Recalled, not re-read this session.**
- Mallows, "Non-null ranking models" (1957): the same form on orderings, with its closed sum. **Recalled, not re-read.** The closed sum is checked here by count on all 720 orders.
- Ledger A14, A23, A26, A31, A32, A33, C11, C13: read in full. Deep reading's WHAT_THEY_SAY_TOGETHER: its headings and section 3 only.

## The idea in three plain sentences
A singer pays for a line in effort, and a listener pays for it in surprise. For a listener who knows only that songs are sung by bodies, and assumes nothing more, these are one payment at a fixed rate of exchange: so many bits of news for each unit of effort. Nobody tells him the rate: every line of the song teaches it, so every plain line makes a dear line bigger news, and every dear line makes the next one smaller.

## One mathematical object
Let E(x) be what the line x costs the body. Then

**P(x) = 2^(−θ·E(x)) / Z(θ),  with Z(θ) = Σ over lines y of 2^(−θ·E(y)),**

and so

**bits(x) = θ·E(x) + log₂ Z(θ).**

- θ is one number: bits of news for each unit of effort. θ = 0 is a listener for whom the body does not matter.
- The same equation is the maker's: of all ways of choosing lines at a given mean effort, this is the freest. It makes F = (mean of E) − (freedom, in bits)/θ as small as it can be.
- With E(x) = dear(x), the number of pairs of notes in which the higher is sung later in the breath (the scale of A31 and A32 that names no body), and q = 2^(−θ), it is Mallows' model, and for n different notes on one breath

**Z = (1)(1 + q)(1 + q + q²) … (1 + q + … + q^(n−1)).**

## One made-up example, by hand
Three notes, 2 1 0, on one breath. Six orders, with dear = 0, 1, 1, 2, 2, 3. Take q = ½, which is θ = 1 bit for each dear pair.
- Z = 1 × 1.5 × 1.75 = 2.625.
- The falling line 2 1 0 (dear 0): chance 1/2.625 = 0.381, which is 1.39 bits.
- The climbing line 0 1 2 (dear 3): chance 0.125/2.625 = 0.048, which is 4.39 bits.
- The difference is exactly 3 bits: three dear pairs at one bit each.

## Why it must be so
- **Fairness.** Any other chance with the same mean effort assumes something more about songs than that they cost effort. This one assumes least (Jaynes).
- **Every body agrees on the direction** (A31): if one order is no dearer than another for every body, it has no more dear pairs, so here it is never the less likely, at any θ at or above nothing.
- **The rate is learned and not told**, as the chance of news was (C11) and the chance of a stop (C13). It costs the listener a little at the start and then nearly nothing.

## What it gives back, by derivation
1. **How dear and how rare are one number** (A32 (ii) said "no rule for joining them is given"; A33 (ii) said they are one thing for "goes past all"). Here bits(x) = θ·E(x) + a constant, exactly, for every line.
2. **A26 and A31 as what a listener expects.** The cheapest order is the likeliest line; the line the right way round is never less likely than its reverse. That is an expectation about contour that comes from no custom.
3. **"Three plain lines and then a dear one say the last matters; four dear ones say nothing"** (A32, by hand there). Counted here, six notes: a line of dear 12 after lines of dear 1, 0, 2 costs **19.9 bits**; after lines of dear 12, 13, 11 it costs **9.9**, where any order at all costs 9.49.
4. **A33's listener is the case θ = 0:** every order costs log₂ n!, and every rank is equally rare (research vectors' remark on A33).
5. **The pattern of C11 and C13:** one more number about people that need not be told.

## What it says that our present equations cannot say
**A song has one rate, and all its lines set it together.**
- Dear lines bring less and less: in eight lines with three dear ones last, they bring 13.0, 6.4 and 3.7 bits above what any order costs.
- **The news that a song's dear lines carry between them is greatest at a middle number of them** (three of eight in this made-up case: 14.6, 21.2, 23.1, 21.6, 18.0, 13.7, 9.2, 5.3 bits for one to eight). One dear line wastes the rate the plain lines built; all dear lines have no rate at all.
- People could contradict it: if a fourth climbing line strikes a listener as much as the first did, it is wrong.

## What it does not give, and what would break it
- Nothing about returns (A11, A12), words (A34), or endings (A29, A35).
- E for a real body is not known. dear counts each pair as one.
- It assumes θ is not below nothing. A listener allowed a θ below nothing would learn "this song likes to climb" and find dear lines *expected*; that is research vectors' case where cost carries no news.
- The fairness is the listener's. It is not a claim that makers choose by chance.
- The figures move with what the listener believes of θ before the song (two beliefs tried; the verdicts stood). One of my six forecasts failed in part: with all eight lines dear the sum is 5.3 bits, not under 4.

*Where:* reports/formulas/ideas/one_state_one_rate.py (forecast at 864473464, before the count).
