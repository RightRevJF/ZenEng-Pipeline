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

## 5. Under the maintainer's ruling of 22:04 (C): one value of d, and its band over distances 1 to 8
The rule is admitted **beside the page as a third object.** Stated before any instrument exists, and without reading the generators:

- **d = 0.77, counted in units met since.** Of the source's values, this is the one measured in intervening events rather than days: parents' speech to children, counted in utterances. A listener to a tune meets a sequence of units, so the analogue is nearest. Ebbinghaus's 0.126 is for retention of lists over days and hours, a different act. **The choice is made on that ground alone,** and the other values are not to be tried after the reading.
- **The step from lags to distance.** P_teeth's distance k is in lines. If a line holds u units, the lag in units is u·k, and the price ratio is (u·k / u)^(−d) = k^(−d). So the forecast does not depend on u.
- **The forecast for P1, on top of formulas' §13 bands at distance 1.** The gain on a returned line falls with distance by

      gain(1) − gain(k) = 0.77 · log₂ k bits:   k = 1…8 →  0, 0.77, 1.22, 1.54, 1.79, 1.99, 2.16, 2.31

  - **Band:** each value ± 1 bit.
  - **Shape:** the fall from distance 1 to 8 lies between 1.3 and 3.3 bits.
  - **No knee:** no step from k to k + 1 is larger than 1 bit.
  - **Forbidden to this object:** a flat gain (a fall of under 1.3 bits from 1 to 8) and a knee (any single step over 1 bit).
- **The same for every form of return** (as it was, moved, changed early, changed late), since the fall is in the unit's need, not in its form. The decoy has no gain at any distance.
- **P3:** no knee, by the same law. No band is added to formulas' η bands.
- **Not forecast:** the effect of need on which alphabet wins (§4).

## 6. Can the fall be derived from the limit, so that d is not borrowed? (the maintainer's ask)
**Tried. The answer is no, and that is the finding.** The working is below.

- **The rate c and the present's bound C_hold do not force any forgetting.** c limits what enters the store, and C_hold limits what is open now. Neither limits what stays. To force the store to give up old units, a third quantity is needed: a store of fixed size K bits, or M units of a typical price. That is a new constant too, so d is not saved.
- **Given a fixed store of M units, what a capacity alone gives:**
  - **A knee, if the store drops the oldest unit met once** (the least-recently-met first). A line is kept whole up to M new units back, then gone.
  - **An exponential, if it drops among the units met once at random,** knowing nothing of future need. A unit survives k new units with chance (1 − 1/M)^k: for M = 4, 0.75, 0.56, 0.42, 0.32 … 0.10 at k = 8; for M = 16, 0.94 … 0.60. The expected gain falls by the same factor.
  - **Never a power law.** In the source, a power-law fall comes from the statistics of what is needed, not from the size of the store. A mixture of stores of many sizes would give one, but that is many constants, not none.
- **So d stays borrowed, and the ruling's alternative is recorded beside it.** If one wants the fall to come from capacity, the object must state M and the dropping rule (oldest first, or at random), and forecast a knee or an exponential instead of a power. That would be a fourth object. I do not put it forward tonight, because M has no source.

## 7. For formulas (the maintainer's question: does need in place of count break the page?)
From my side: need agrees with count over N + 1 in its limit d → 0, where every meeting weighs 1. So formulas' identities that rest on the count (§3's five) should hold when d = 0 and change only through the weights. Whether identity 1 (Paid summed over the readings) survives a weight that depends on the reading's own cuts is formulas' to check, not mine.
