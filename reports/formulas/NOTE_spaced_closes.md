# Does Q want its closes spaced apart? The two-level law on the one clock (formulas window, 23 Dec 2026)

**A derivation, with a check of it. Nothing is built or changed; the module of record is read as it stands.** No song opened. Parts 1 to 6 were written and committed before the check was run; part 7 holds what came out.

## 1. The question

The Muse's arrow prefers A B A B R R (every close put off to the end) to the verse order A B R A B R. Its answer (21 Dec): the arrow measures direction only; "spaced closes win in forward worth or nowhere", and the forward worth is Q. The maintainer then read Q as it stands on three made-up tunes (23 Dec): the verse order higher in five readings of six, against his written expectation. His expectation rested on my own Property 1 (5.5): time away is paid, and dividing it is charged.

So: **does Q's own law prefer spaced closes, and if so by which term?** Property 1 as I wrote it says no. The readings say yes. One of the two is incomplete.

## 2. Property 1 was derived without the clock

5.5 took one stream on two levels, away for a share f of the time T in n equal stays, and wrote the store paid at a return as height × time. That is the store with no fade. On the one clock (adopted 17 Dec) a stay of τ seconds leaves, at its return,

    K(τ) = 2H(√(τ/H + 1) − 1)        H = 4 s

in place of τ. K(τ) is τ for a short stay and 2√(Hτ) for a long one. Then, with τ = fT/n,

    Q = n · K(τ)^p / (T · f^(p/2))

The height cancels as before. The two ends:

| Stays | Q | In words |
|---|---|---|
| short, τ far under H | n^(1−p) · T^(p−1) · f^(p/2) | 5.5's law. Dividing the time away is charged; more time away is paid |
| long, τ far over H | (4H)^(p/2) · n^(1−p/2) · T^(p/2−1) | **f is gone, and n's power has turned positive.** Dividing the time away is now paid; a longer share away earns nothing more |

**So Property 1 holds inside the listener's span and turns round beyond it.** At a fixed number of stays Q never falls as the time away grows; it flattens. That part of "time away is paid" stands. But the charge for dividing does not stand beyond a few seconds.

## 3. The best stay, in closed form

At a fixed time and share away, n = fT/τ, so Q is greatest where K(τ)^p/τ is greatest. Setting the derivative to nothing gives √(τ/H + 1) = p/(2 − p), and so

    τ* = 4H(p − 1)/(2 − p)²  =  9.8 seconds      (p = 1.3, H = 4 s)

- **No new constant.** It is the clock and p.
- **It is a shallow best.** By the law, a stay of 5 or of 20 seconds reads within 3 parts in 100 of it; 2.5 or 40 seconds within 11.
- **It gives p a reading in seconds.** p = 1.1, 1.2, 1.3, 1.4, 1.5 give 2.0, 5.0, 9.8, 17.8 and 32 seconds. Nothing has fixed p (gap 7). This does not fix it either, but it says what p means for a listener: how long a going-away is best before it comes home.
- **Beside 5.2.** There I found by number that a whole journey (a rise, a top, a release, on new matter) is best at 16 to 32 seconds. This is the bare stay with a drop home at once, so it is shorter. The two are not in conflict; this one has a formula.

## 4. Spaced against piled, on two levels

Six lines of L seconds. A and B stand at one height, R at home.

- **Spaced, A B R A B R:** two returns, each on a store of K(2L).
- **Piled, A B A B R R:** one return, on a store of K(4L). The second R lands nowhere new and pays nothing.
- The effort is the same.

    spaced / piled  =  2 / ρ^p        ρ = K(4L)/K(2L), between √2 and 2

| A line of | 1 s | 2 s | 3.5 s | 4.8 s | 8 s | 16 s | very long |
|---|---|---|---|---|---|---|---|
| spaced over piled, by the law | 0.90 | 0.95 | 1.00 | 1.03 | 1.07 | 1.12 | 1.27 |

*(Four figures in this row were wrong in the first commit, e9466015: I had 0.86, 0.92, 1.09 and 1.16 by hand for 1, 2, 8 and 16 seconds. Corrected by arithmetic on the formula before anything was run. The formula and the expectations are unchanged.)*

- **Spaced closes win only where the stay before the close outlasts about 7 seconds** (lines over about 3.5 s), and never by more than 2^(1−p/2) = 1.27. For n verses the ceiling is n^(1−p/2): 1.47 for three, 1.62 for four.
- At the maintainer's line length (4.8 s) the law says **1.03**. His readings were 1.50, 1.02 and 1.15 (no marks). **So the law does not carry two of his three.**

**The listener cancels, exactly.** In the spaced order the first return is on new matter and the second on known matter: the worths are 1 and 1 + gφλ, together 2 + gφλ (λ = 1 − e^(−L/H)). In the pile the one return runs from a B heard before to an R not yet heard; the module takes the mean of φ over that stretch, φ/2, so its worth is 1 + gφλ/2. And 2 + gφλ is exactly twice 1 + gφλ/2.

- **I did not expect that, and it rests on a detail nobody derived:** that "known" is the mean of φ from the top unit to the landing unit. Were it the landing alone, the pile's return would be on unknown matter and the spaced order would win by (2 + gφλ)/2, up to 1.7.
- So on two levels **Q's preference for spaced closes is the clock's alone, and it is small.**

## 5. Where the rest of the maintainer's five of six should come from

Not from form. From the lines' heights being unequal.

- If A and B stand at different heights, the pile's going-away **wanders**: A B A B steps down (or up) and back. Each step down is a fall, and a fall is a return that pays a share of the store and empties that share (5.8: a fall that wanders reads as many small returns). The pile's one large store is paid away in pieces before its close. A sum of pieces to the power p is less than the whole to the power p.
- The verse order does not wander: A B R is either one fall of two steps (seen coming, so paid more) or a rise and a clean drop.
- **So the verse order's win on those tunes is 5.8's known behaviour, working this once in the verse order's favour.** It is a fact about those three tunes' lines, not a law that closes should be spaced.

## 6. Expectations, written before the run (`code/equations_spaced_closes.py`)

1. **Part 1.** The module's own account, on bare two-level paths, reads spaced over piled as 2/ρ^p to nine places, **the same for φ = 0, 0.5 and 1**.
2. **Part 2.** The account reads n stays of τ as n·K(τ)^p/(T·f^(p/2)) to nine places. On the grid the best stay is 9.6 s.
3. **Part 3.** The module of record, on bare songs of six one-note lines, reads spaced over piled within 1 part in 100 of 2/ρ^p at each line length: under 1 at 2.4 s, over 1 at 4.8, 9.6 and 19.2 s.
4. **Part 4, the maintainer's three tunes, one section.** (a) The note and bar scales' worth differ between the two orders by under 5 parts in 100. (b) The line scale carries the difference. (c) The more unequal A's and B's heights at the line scale, the larger the verse order's win: tune "one" (1.50) the most unequal, tune "two" (1.02) the least, and tune "two"'s A and B level within a tenth.

**False if:** any reading in Part 1 moves with φ; or Part 2's best stay on the grid is not 9.6 s; or Part 3 puts the crossing on the other side of 4.8 s; or in Part 4 the tunes' order by unevenness is not their order by the verse order's win. If 4(c) fails, I do not know why the verse order won on those tunes and will say so.

## 7. What came out

*(written after the run)*
