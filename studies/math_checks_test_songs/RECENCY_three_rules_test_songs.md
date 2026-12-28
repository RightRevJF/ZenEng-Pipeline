# Two answers to the maintainer's 16:07 job: the reuse rule as a known prior, and which recency rule to put forward (test songs, 27 Dec)

Read: the ChatGPT reading window's IDEA_one_state_reuse_rule_is_crp (branch chatgpt), deep reading's IDEA_the_wait_is_the_price and IDEA_the_mark_left_behind (branch deep-reading), my DROPPING_RULE_offer_test_songs.md, research vectors' 13:13 description of the joined price. Made-up rows only (ideas/three_recency_rows.py, with output). No song, generator, FORECAST.md or instruments.json opened. Need by recency's §5 forecasts are unchanged and stay final.

## 1. Is the page's reuse rule exactly the Chinese restaurant process?

**At one level, yes, and more exactly than the page names it.**
- The page prices a unit met before at count/(N + 1), and a new one at 1/(N + 1) times its spelled price K^(−l)·2^(−l).
  - That is the predictive rule of a Dirichlet process with concentration 1 and base measure P₀(u) = K^(−l)·2^(−l). It is a geometric length with stopping chance ½, and each class at 1/K.
  - Because a "new" draw can spell a unit already stored, and the page then counts it by its notes, the exact statement is the Dirichlet process over unit contents. The restaurant, which counts tables, is the picture of it.
- **This is a known model of exactly our problem.** Goldwater, Griffiths and Johnson's unigram model of word segmentation (Cognition 2009) cuts an unbroken stream into reusable units with this predictive rule: a stored unit in proportion to its count, plus the concentration times a base distribution. Its base measure is P₀(w) = p#(1 − p#)^(M−1) ∏ P₀(xⱼ), with phonemes uniform and p# = 0.5 in the main results. With K classes that is (½)^M·K^(−M), **our K^(−l)·2^(−l) exactly** (checked in the paper's text, 27 Dec 17:3x, through the fetch tool's account; its appendix was not reached).
  - **One setting differs:** their concentration α₀ is 20 in the main results, swept from 1 to 500. Ours is 1.
  - **Their repair is known too:** a bigram model, a hierarchical Dirichlet process, in which each unit's chance depends on the unit before. In their terms, units that help predict other units. That is a context rule, not a recency rule.
  - Their finding is the forecast for our listener at one level: assuming units are independent makes the learner undersegment, joining frequent two- and three-unit runs into one unit. They argue it is the best answer under any model of independent units, not a fault of the search.
- **With the nest, it is an adaptor grammar** (Johnson, Griffiths and Goldwater, NIPS 2006). Each level, figures and lines, keeps its own count/(N + 1) cache, and its new items are built from the level below. Johnson's later "collocation" grammars for word segmentation (ACL 2008) have words and collocations, as we have figures and lines.
- **With the changes, it is not exact.** The price of a unit met as a change sums over every stored source, as a mixture does. But the count then goes to the best source alone.
  - That hard choice depends on which sources existed when each unit came, so the probability of a sequence depends on its order. The rule is no longer exchangeable.
  - It would be exact again if the count were shared over the sources by their chances, or if the source were kept as a hidden choice and summed over, as in a Dirichlet-process mixture.
  - The page's sub-probability (given() sums to 0.875 for two-note units, research vectors 12:06) is a second, smaller departure: a Dirichlet-process predictive sums to 1.
- **So ChatGPT's two consequences hold for the page with the nest and without the changes.** Blind to order: units at the same counts are alike, whenever they came. And a store that grows like log N without end. With the changes, the page is order-dependent, but only by accident of the hard assignment, not by any recency.

## 2. Recency: what the exponent is

- **In a steady stream, recency is not needed.** If lines come from fixed unknown chances, the best forecast from the past depends on the counts alone (de Finetti), and the page's count/(N + 1) is that forecast.
  - Kac's theorem, a wait of 1/p on average, is a fact about that same steady stream. It says that waits tell a listener about chances only if it has not kept the counts.
  - **So Kac does not give the wait rule its exponent. It argues for the page's count.**
- **Where the 1 does come from.** A listener that knows only how long since a line was last heard, and holds a prior on its chance p with density ∝ p^(a−1), gives a wait of w the chance ∝ B(a + 1, w), which falls as w^(−(a+1)).
  - With the scale-free prior (a = 0) that is ∝ 1/w: the exponent 1.
  - So **d = a + 1**, and d is a statement about how chances are spread, not about decay. Anderson and Schooler's 0.77 would be a prior with more weight on rare lines than scale-free.
  - This is for waits counted in all lines since. For ranks, different lines since, the 1/k is Elias's choice of code, a good one but not forced.
- **Recency proper,** a recent line more likely than its count says, needs a stream that is not steady: chances that change, in bouts. Anderson and Schooler measured that in speech and text. Whether a song is like that is the question, and only the song can answer it.

## 3. Which of the three I would now put forward

**The mark left behind, held beside the page's count, each at its chance, in the page's own way with its two alphabets. Need by recency becomes a named rival.**
- **Why the mark.** Its rule, (c_k + 1/(kH)) / (n + 1), is the page's own reuse rule (count over n + 1, plus a base measure) applied to ranks instead of to lines. The base measure is the wait's 1/(kH).
  - So it is one rule used again, at the level of the plan, with no borrowed number. It learns from the song whether the song comes in bouts, which section 2 says is the real question.
- **Why beside the count, not instead of it.** It learns how often each rank comes, not how often each line comes. Row c below shows it hardly sees a line met four times against one met once.
  - Frequency is what the count carries, and in a steady stretch it is the right thing to carry. Held together, the listener pays at most about one bit over the better of the two.
- **What it does not mend:** the store's size. Marks take room and grow with every new line (deep reading says so).
- **Need by recency (d = 0.77)** stays, with its §5 forecasts unchanged, as the rival with a borrowed number. Its exponent is now read as a claim about how chances are spread in the music a listener has known.

## 4. Where they part, on made-up rows (ideas/three_recency_rows.py; bits of saying which line comes)

| Row | The page (count) | Need by recency | The wait | The mark |
|---|---|---|---|---|
| **a. The clock:** A B B B B B A, A's return less an immediate repeat of B | +2.32 | +3.40 | **+1.00** | **+4.06** |
| **b. The plan:** A B A B C D C D, C's return less A's | +1.22 | +0.59 | +0.32 | **−1.80** |
| **c. Frequency:** A at lag 5 and rank 5, heard four times (A A A A B C D E A) less once (B C D A E F G H A) | **−2.00** | **−1.74** | −0.21 | −0.21 |

- **Row b** is the clean one, as deep reading said: only the mark finds the second section's return cheaper.
- **Row c** is where the mark alone fails and the count is needed.
- **Row a** parts all four. The wait counts different lines since (one), and need counts all lines since (five). The mark has learned from this tune that returns come at once.

## 5. A correction to my own claim in §2 and in the ledger's B6 (28 Dec, after reading A9 and A11)
I wrote that recency is a claim that the stream is not steady. That is too strong. **Order can enter by a second door: the listener's room.**
- In a steady stream the forecast that is best given the whole past depends on the counts alone. That still stands, and A11's "h hearings to be known whole" is a count, which agrees with it.
- But to use the counts, the listener has to hold them. To hold the counts of k different lines over N lines takes log₂ C(N+k−1, k−1) bits:
  - 4 lines in 16: 9.9 bits;
  - 8 in 32: 23.9 bits;
  - 12 in 48: 38.0 bits;
  - 20 in 100: 72.1 bits.
  (Counted by arithmetic, nothing else.) Past about 8 different lines in 32, that is more than the one limit of 17 bits. So a listener of fixed room cannot keep every count. What it keeps then depends on which lines came when, and that is A9's ground: the room bounds the returns and how far back they reach.
- **So recency comes either from the stream (it is not steady) or from the listener (it cannot keep every count).** Keeping the lines heard last is one way to give counts up, and it is not forced: the room shows that order must enter, not what form it takes. This is the maintainer's 27 Dec ask ("derive the fall from the limit") answered in part. Order is forced by the limit; the exponent is not.
- Nothing is counted, and no forecast is made or changed.
