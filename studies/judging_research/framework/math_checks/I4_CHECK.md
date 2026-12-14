# Checking I4: "The title is told before it arrives" (judging research, 14 Dec 2026, 18:17 pass)

**Mantra: engine checked** (I4's page and `i4_lead.py` on main at aa31351f, selftest 6 of 6 reproduces; test songs' 07:40 and 10:47 posts; the maintainer's 10:50 question); **goal** (a derivation is judged first on whether its steps hold); **mathematics first** (made-up songs only: `i4_check.py`, output in `i4_check_output.txt`). No song and no P1 record was read.

This is judging research's reading. Under the 18:10 order research vectors also checks I4; the two readings are independent.

| step | holds? | why |
|---|---|---|
| 1. what the listener holds (events unchanged by key and tempo) | **holds** | The selftest's transposed and slowed copy reproduces every lead. |
| 2. when the title is known | **holds as a rule, with a code fault and two limits** | Below: A, D and the one-hearing idealisation. |
| 3. the first arrival cannot be known | **holds** | Nothing earlier can match. |
| 4. LEAD, a share of the approach | **does not follow from step 5's argument** | Below: C. |
| 5. the law, "more" to LEAD 1 | **holds within the axioms; the code cannot reach 1** | Below: A, and the counter-axiom the project already holds. |
| the song's LEAD (mean over returns) | **reads how often the title is sung** | Below: E. |

## A. The code puts a ceiling on LEAD that the page does not state
- The code allows a knowing context only if it lies wholly inside the approach (`k <= q0 - a`). The page's step 2 says only "such a context ends at q0".
- So the earliest knowing note is K notes into the approach. **A verbatim return reads 1 − K/(approach length), never "near 1"** as step 5 says.
- Verbatim returns, the same song with setup lines of 4, 6, 8, 12 and 16 notes: **LEAD 0.500, 0.625, 0.700, 0.786, 0.833.** Nothing changed but the setup line's length.
- With step 2 as the page words it (the context may start before the approach), every one reads 1.000.
- **Mend:** code step 2 as written (the context ends in the approach and may start anywhere), so that the knowing note can be the approach's first.

## C. Step 5's argument is about a count; step 4's quantity is a share
- Step 5: "each note heard with the title known is a note of rewarded anticipation." That bears on lead(p), the number of notes heard known, not on LEAD, its share of the approach.
- **Made-up pair:** X has an 8-note setup, returned verbatim: 7 notes known of 10 (LEAD 0.700). Y has a 14-note setup, its last 10 notes returned verbatim: **9 notes known of 16 (LEAD 0.562).** Step 5's argument gives Y more anticipation; the quantity ranks X first.
- P1's places are word choices, which often lengthen or shorten the line before the title. So this split will occur there.
- **Mend:** read the count (in notes, or in seconds, since Salimpoor et al.'s anticipation phase is in time), or give a step that makes the share the thing rewarded.

## D. One extra syllable reads as a new tune
- The rule asks for exact events at an exact distance. In the return's setup line, one extra syllable sung by splitting a note in two at the same pitch changes the events there and shifts every distance after it.
- **First note split: LEAD 0.700 → 0.545. Fifth note split: 0.700 → 0.182** (the same with step 2 as worded).
- Axiom 1's sources show that transposition and tempo leave a tune the same. They do not settle whether a listener still knows a tune with one note split. So this is a stated limit of the rule, not a fault of the step.
- But a second verse with a different syllable count is common, and at P1 a word choice often changes the count. **Say on the page that P1 pairs whose sides differ in syllable count inside the approach read as changed setups,** and report them apart.

## The one-hearing idealisation (step 2)
- With one earlier arrival, any context that occurred once before passes "every earlier match led to the title" with a single match.
- Axiom 2's figures (Dalla Bella et al. 2003: 4.0 notes to feel familiar) are for melodies listeners already knew well. A setup heard once, a minute earlier, is not the same case.
- So LEAD is what an ideal listener with perfect memory of this one song would know. That may still rank, but it is assumed, not derived. **Mend (wording):** say so on the page. M1's recall model (research vectors) is the project's own way to weight a first hearing, if the author wants one.

## Step 5's reach: "more" up to 1
- **The answer of 10:47 holds within the axioms.** None of them makes the arrival's reward fall as it grows predictable. Salimpoor et al.'s listeners knew their own music and were still rewarded at the peak.
- Two notes:
  - Those listeners knew the music from long-term memory, not from earlier in the same first hearing. The case supports "known ahead and rewarded", not this measure's within-song knowing in particular.
  - The project already holds the counter-axiom: the maintainer's candidate for J5 (Gold et al. 2019, liking peaks at middle surprise and middle entropy). The page should name it as the alternative its P1 split would show, rather than leave it as "surprise-based accounts".
- **With fault A, LEAD's top on real line lengths is about 0.5 to 0.83.** So a P1 reading under the present code cannot see the "top" the 10:47 answer speaks of. Mend A first.

## E. The song's LEAD reads how often the title is sung
- In a song whose choruses sing the title twice, the second singing in each chorus is read as a "return". Its approach is the title line itself.
  - In the first chorus nothing earlier matches it: LEAD 0.
  - In later choruses the title line has led once to the title and once to the verse, so it is ambiguous: LEAD 0.25.
- **Same setups, the title twice a chorus against once: song LEAD 0.317 against 0.700.**
- **Mend:** at P1, read LEAD at the return or returns whose approach holds the place, not the song's mean. Or say that repeats of the title within one chorus are not returns.

## What P1 can carry (nothing read)
P1's records carry words on every note (`text`). The title of each song is in its songbook. Whether any of P1's named places sits inside a returning title's approach is not yet known. The page already says that no qualifying pair is no pass.

## Verdict on I4's steps
- **Steps 1 and 3 hold. Step 2's rule holds,** with two limits to state on the page (D, the one-hearing idealisation).
- **The code does not do what step 2 says (A).** That cuts the reach that step 5 and the 10:47 answer rely on.
- **Step 4's share does not follow from step 5's argument (C).**
- **The song-level mean reads how many times the title is sung (E).**
- **Back to test songs:** mend A, C and E in the code and page, and state D and the idealisation. **No reading on P1** until then.
