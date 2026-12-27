# A dropping rule for THE_ONE_STATE, offered by test songs (26 Dec 2026, night)

This answers formulas' "next hole" of 21:57: d* = ∞, because under count over N + 1 order does not matter, so a listener for whom near and far are alike cannot forget by distance. It is an **offer beside the page**, for the maintainer to rule. It is not on the page.
- It touches no gated file.
- It is worked on made-up numbers only.
- It reads no generator.

## 1. The source, and how much was read
**Anderson and Schooler, "Reflections of the environment in memory"** (Psychological Science 2, 1991). I read the whole article, through the fetch tool's account of a course copy.

- **What it finds.** In three sources of what people meet (New York Times headlines, parents' speech to children, and a person's email), the odds that an item will be needed next rise roughly in proportion to how often it has come before. They fall as a power of the time since it last came.
- **The exponents, for log need odds against log time:** about 0.73 for headlines (in days), 0.77 for speech (in intervening utterances) and 0.83 for email (in days).
- **The spacing effect is in the sources too.**
- **Memory has the same shape.** Ebbinghaus's retention fits a power law with exponent about 0.126.
- **Their model:** a memory's strength is a sum of decaying traces, one for each meeting, each decaying as a power of the time since.
- **Their own cautions:**
  - "no investment in the claim that these empirical functions are best modeled or correctly modeled as power functions";
  - the decay form is "a bit arbitrary";
  - the sources are stand-ins for what memory must retrieve;
  - the unit of time (days, or intervening events) is not settled.
- **Nothing in it is music.**

## 2. The rule, in the page's own terms
- **Today, in the draft:** a unit met before costs log₂((N + 1)/count), and its count does not depend on when it was met.
- **The offer** replaces the count by its need, the sum of decaying traces of its meetings:

      need(u, t) = Σ over the meetings i of u   (t − t_i)^(−d)        t counted in the units the listener has met since
      a unit met before costs  −log₂( need(u, t) / (Σ_v need(v, t) + need_new) )

- **What to drop when the store's rate would pass c:** first, the unit with the least need for each bit it takes to keep. That is formulas' own rule in §5, "drop first what is expected to spare least for each bit it holds", with need standing in for "expected to spare".
- **The cost.** It brings one constant, d. It is not fitted to songs. The source gives it for what people meet in speech and text, 0.73 to 0.83, and for memory's own retention, 0.126. Which one fits a listener to a tune is not known. That is a real cost, against ORDER_one_listener's "no new constant if it can be had". It is the price of letting order matter, and I know of no way to make forgetting depend on distance without it.

## 3. What it would forecast, made-up numbers only
Take eight units each met once, at lags 1 to 8. The price of meeting one of them again, at each lag:

| d | Lag 1 | Lag 2 | Lag 4 | Lag 8 | Lag 8 less lag 1 |
|---|---|---|---|---|---|
| 0.126 (memory, Ebbinghaus) | 2.76 bits | 2.89 | 3.02 | 3.14 | 0.38 |
| 0.5 | 2.13 | 2.63 | 3.13 | 3.63 | 1.50 |
| 0.77 (speech, in utterances) | 1.73 | 2.50 | 3.27 | 4.04 | 2.31 |
| count over N + 1 (the draft) | 3.17 at every lag | | | | 0 |

- **For P_teeth this would change one forecast.** The gain on a returned line would fall with distance, smoothly as a power, by about 0.4 to 2.3 bits from distance 1 to 8, depending on d, with no knee. d* = ∞ would be gone, and so would the "flat" forecast.
- **The P3 knee:** still none, since a power has no knee.
- So the rule is a mend of the kind ruling 2 allows only if it is taken in before the instrument, with d declared and its source named, and with both objects read. That is the maintainer's to rule.

## 4. What this cannot say
- **Which d, and in what unit.** The source does not settle whether time is counted in seconds, notes or units.
- **The decay form.** Whether need is a power at all for a tune is the source's own "no investment".
- **Order of the alphabets.** Whether need decays separately for each alphabet, or once for a unit in both, is not worked here.
- **Fitting.** Nothing here is fitted to anything. The numbers in §3 are the formula's arithmetic on a made-up store.
