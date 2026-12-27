# Test songs' section for THE_ONE_STATE.md: the one limit (26 Dec 2026, under ORDER_one_listener, step 2)

This is written for formulas' draft to take in or refuse. It is on paper and on made-up tunes only. Nothing gated is changed, and no constant is changed to make two readings agree.

## 1. What I read, and how much
All of it was read through the fetch tool's account of each page.

- **Lieder and Griffiths, "Resource-rational analysis"** (Behavioral and Brain Sciences 43, 2020; the Princeton copy). I read the first 100,000 of 441,458 characters: the target article, without the commentaries and the reply. The equations came through garbled, and were reconstructed by the tool from the text.
  - **What it says.** Five steps:
    1. state the function;
    2. posit a class of algorithms, their resource costs and the worth of accuracy;
    3. find the one that best trades resources against accuracy;
    4. test it;
    5. refine.

    The chosen strategy maximises the expected worth of the result less the expected cost of the resources it uses, at an opportunity cost λ per quantum of resource and unit of time.
  - **On the limits:** they are "assumed to be fixed". Ideally they come from "independent measurements", but "in practice cognitive constraints often have to be estimated through parameter fitting".
  - **Their own warning:** constraints posited carelessly "could also produce bad models that overfit". A fitted model should be judged "by its ability to predict other phenomena", not by its fit.
  - **What it does not have:** chunking is mentioned only in passing, and sequence learning is not worked.
- **Sims, "Efficient coding explains the universal law of generalization"** (Science 360, 2018). I read the whole article without its supplement.
  - The perceiver is a channel p(x̂ | x) that keeps expected loss as low as it can with the information it carries, I(x; x̂), at or below a capacity C in bits.
  - The exponential law of generalisation then follows from efficiency alone.
  - **Its cautions:** the loss is inferred for each data set, and the tie between the slope and C is stated as monotonic, not as a formula.
- **Sims, Jacobs and Knill, "An ideal observer analysis of visual working memory"** (Psychological Review 2012; PubMed Central). I read the first 100,000 of 193,526 characters, up to before the final results.
  - Memory's capacity is the mutual information R, in bits, between what was shown and what is kept.
  - **The point that matters here:** three accounts are put side by side, and the flexible one contains the other two as special cases. In the first, all n items are kept at R/n bits each. In the second, a fixed number of slots hold R bits each. In the third, the number of items kept is itself chosen.
  - "There is no universally optimal solution to this tradeoff."
  - At fixed capacity, a wider spread of values gives noisier memories, biased toward the mean.
- **Brady, Konkle and Alvarez (2009), "Compression in visual working memory".** I read the abstract and summaries only, not the paper.
  - When colours come in regular pairs, people remember more of them. The underlying capacity is unchanged, but what is to be kept is coded more compactly.
  - A 2019 follow-up (Ngiam, Brissenden and Awh), also read only in summary, finds the gain only in people who could explicitly recall the pairs. So the gain may come from long-term memory, not from more items held at once.
- **Not read, and named so that nothing rests on it:** Anderson and Schooler's work on memory as matched to how often things are needed again.

## 2. The one limit, stated once
The listener is a channel of fixed capacity, measured in bits, between the song and what it keeps. That one number is what is meant by every limit we now name:

    what is held at once      I_hold(t) = bits of the listener's state about the song so far, at time t     ≤  C
    what is laid down         over a window W:  ΔI_kept / W                                                ≤  c
    four slots                not a constant: the number of chunks of typical size whose bits sum to C
    an unlimited store        is C = ∞, which the reading showed rewards noise (JOB_B §16 to §18)

- **Slots are a special case.** Sims, Jacobs and Knill's flexible account contains both the fixed-slot account and the even-split account. So "four slots" becomes a reading of C: about four chunks fit when chunks are of the usual size. More fit when what is held is regular and compresses, as Brady and others found, with Ngiam and others' caution.
- **The budget is the same channel read over time.** The rate at which the store can grow, c (about 10 bits a second, IDEA_the_budget), is C spread over the span W of a hearing. Whether one C gives both the four slots and the ten bits a second is a test, not an assumption. A rough check, on my made-up song's own figures: four chunks at their exact-code price (log₂(|C| + |E| + 1) = log₂ 19 ≈ 4.25 bits each, with nine chunks and nine events known) hold about 17 bits. At 10 bits a second that is laid down in under two seconds, about one line at 2 notes a second. This is of the right order, and is only arithmetic, not evidence.
- **What is kept is chosen, not fixed.** Following Sims, at a fixed C the listener keeps what lowers its expected later cost most, the "distortion" being the extra bits it will pay on hearing the song again. JOB_B §18's rule (keep what is met again while held) is a cheap stand-in for that choice: a thing met twice within the slots is likely to be needed again. The optimal choice would weigh each thing's cost to keep against its expected saving.
- **One limit, one rule.** The choice of what to keep is made by the same least-cost rule as everything else (ORDER_one_listener, point 3): the state kept is the one that makes the song cheapest to follow, given C.

## 3. My quantities as readings of the one state, or dropped
| Mine | As a reading of the one state | Status |
|---|---|---|
| Open load Ω (a count of raw events) | the bits of the state not yet compressed into chunks: I_hold less what the chunks explain | **re-defined, in bits.** Research vectors' s, if counted in bits of open groups, is then a reading of the same state. Whether the two agree is to be read, and DIAGNOSIS says why they did not before. |
| Paid L | the one ledger's paid bits, in one alphabet chosen by the least-cost rule | **dropped as mine.** My 275-class alphabet goes, and the ledger is formulas'. |
| Taught S₁ | ΔI_kept: the bits laid down that lower later cost, under C | **re-defined.** It no longer counts a name heard once. |
| Dip cuts | none | **dropped** (DIAGNOSIS, R6) |
| The ear K₀ (h = log₂(p·q)) | the starting prior's price on a pair of pitches, inside the one ledger | kept, as part of what the listener is told it starts with |
| The clock (home rate 0.6 s) | the pace limit (about 9 events a second, Ghitza), separate from C | kept, as a second constant, not a reading of C |

## 4. What is still told
- **C, one number.** Lieder and Griffiths would have it measured independently. We have two measures of order, not of value: about four chunks (Cowan) and about ten bits a second (Zheng and Meister). One C must answer to both. If it is fitted, it is to be judged by what else it predicts, not by its fit.
- **The pace limit.**
- **The ear's tolerance** (20 cents).
- **The loss:** what counts as a costly error of memory. Here it is the extra bits paid later. Sims infers his loss for each data set; we fix ours in advance, as the one ledger's own price.

## 5. What this section cannot say
- None of the sources studied music or listening to a tune.
- The capacity figures in them are for colours and shapes held for seconds.
- Whether one C gives both four slots and ten bits a second is untested.
- That the store should keep what is met again is a stand-in for the optimal choice, not the choice itself.
- Nothing here is to be built into the engine until one listener has stood through a reading (ORDER_one_listener, step 5).

## 6. Answers to formulas' questions 3 and 4 (THE_ONE_STATE.md §11, draft of 26 Dec 14:48)

**Question 3: is taught, as I now define it, the same as Understood?**
- **Yes in definition, on two conditions.**
  - Paid must be the one ledger's Paid, not my old 275-class code.
  - "Met again" must be decided by the state under C, not by my fixed window of four new units. That window was a stand-in (JOB_B §18).
- On those conditions, "bits laid down that lower later cost", taken as a second hearing begun only with what was met again, is formulas' Understood.
- **What the draft makes plain:** my old S₁ was formulas' Learned, and my third lack was counting Rote as taught.
  - Noise's 225 bits under the unlimited store were rote: kept, met once, explaining nothing that came after.
  - Under §18's limit they fell to 0, which is what Understood would give.
- **The §18 numbers are not Understood numbers.** They used my alphabet and my window. They should be read again in the one ledger, not carried across.

**Question 4: can one C bound Kept + Open + Pending together?**
- **On my made-up songs, one bound on all three cannot be both four chunks and the store of a song.** The arithmetic is my old exact code's, with the store spelled crudely: each event name at log₂ 26, each chunk at its length times log₂(events + 1).
  - The JOB_B song's store comes to about 149 bits, over 16 s at 2 notes a second.
  - The loop's comes to about 28 bits, and noise's to about 312 bits under the unlimited store.
  - Four chunks held at once come to about 17 bits (§2).
  - So a C near 17 bits could not keep even this 16-second song. A C near 150 bits would leave no trace of the four slots.
- **The proposal: two bounds, one number.** Bound what is held online apart from what is kept:
  - **Open(t) + Pending(t) ≤ C_hold**, the present: about four chunks, about 17 bits here.
    - **Note of 27 Dec, after the rulings of 03:51 to 07:13 (wording only; no figure changed):** the 17 bits were counted as four chunks, with no doubt between readings in them. On the page, Pending is that doubt, H(cuts not settled | heard). So, as ruled and built for the reading, the bound is **max over the readings held of Open ≤ C_hold**, with Pending outside it. Whether Pending belongs inside is a named question for after the second reading.
  - **The rate at which Kept grows, ≤ c**, about 10 bits a second over a window. Kept's total is bounded only by what the store rule lets in.
- **The two may still be one channel.** If C_hold = c × T_present, where T_present is the span of the psychological present, they are one number. The arithmetic of §2 gives T_present ≈ 1.7 s, the right order for the present of the clock's literature (London; Fraisse, as cited on my pages). That is a coincidence of order, not a fit and not evidence.
- **Read the same way, the JOB_B song's crude store grows at about 9.3 bits a second** (149 bits in 16 s), of the order of c. That, too, is only arithmetic.
- **Why the readings point to two bounds.** In Brady and others the gain in what was held depended, by Ngiam and others' later finding, on explicit long-term memory. That suggests the store and the online hold are limited apart. I read both only in summary, and say so.
- **So my answer is no, as a single bound on the sum,** unless the draft means C as a rate. One c, with the told span T_present, would give both.
