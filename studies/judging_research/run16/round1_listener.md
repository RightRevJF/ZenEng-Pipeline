# Round 1, the Listener: three numeric laws about where repeats go

**What I looked at.** Only the engine builds (run16 b_50 to b_62, 60 builds each, about 450). No hit or Lakh values. The 2.3 s phrase and 8.9 bits/s were seen in run 15. Law 2 explains them after the fact, so they are not predictions. Window: the first 60 notes. Phrases are cut as in run 15 L1. Beat_sec must be 0.3 to 1.2 s.

**Law 1. Repeated notes are chanted (notes, plus uptake).**
A sung line repeats a pitch to carry syllables on one tone, as in recitation. So repeats should come on an even pulse. For each step from note i to i+1, call it even if the two IOIs (i to i+1, i+1 to i+2) are within 1.15 of each other. Quantity: share even among same-pitch steps minus share even among other steps. Hits: **+0.15 ± 0.08**, in both sources. Engine reading: +0.02 (0.34 against 0.32), so its repeats are filler.
Kill: below +0.07 on Hooktheory.
Uptake within artist: chanted repeats per note should beat plain unison_share. I predict **+0.02 log-odds per SD** above it, positive in both sources. Kill: zero or below on the fresh third.

**Law 2. A repeat comes back while the first copy is still in memory (notes only).**
Working memory holds about 4 chunks, and a comfortable beat is 0.6 s, so the span is 4 × 0.6 = **2.4 s**. That would explain the seen 2.3 s phrase. Also seen: 8.9 × 2.3 ≈ 20 bits a phrase, about 7 items of log2 7 bits. To be learned by ear, a figure must return within about one span.
Figure: 3 intervals plus 2 IOI ratios (rounded to 0.01), so it does not depend on key or metre. Lag: seconds back to its most recent earlier exact copy.
Hits: the median lag is **2.4 s, ±25% (1.8 to 3.0)**, and **at least 50% of copies come within 4.8 s**. The law is in seconds, so across songs the slope of ln(lag) on ln(beat_sec) is **below 0.5**. A bar law would give 1.
Engine reading: 10 s median, 14% within 4.8 s. It copies whole lines, not figures.
Kill: the median lies outside 1.8 to 3.0 s, or fewer than 50% of copies come within 4.8 s, or the slope is 0.5 or more.

**Law 3. Repeats sit at the head; the end moves (notes only).**
We recognise a figure from its start, as we do a word, so a returning phrase should keep its opening and change its close.
Quantity 1: for each pair of consecutive phrases of 4 or more notes, does the first pair of intervals match? Does the last pair? Pooled head-match divided by tail-match: **at least 1.5**.
Quantity 2: the mean position of same-pitch steps within a phrase (0 = start, 1 = end): **0.45 or less**.
Engine reading: ratio 0.81 (it rhymes tails) and position 0.50.
Kill: a ratio below 1.2, or a position above 0.47, on Hooktheory.

Lakh is a replication for all three laws and has no vote on any of them.
