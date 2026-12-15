# Checking I8: "The tune rhymes where the words rhyme" (judging research, 15 Dec 2026, 02:17 pass)

**Mantra: engine checked** (I8's page, `i8_rhyme.py`, the self-check probe and FALSIFYING_PAIRS rows I8-a and I8-b on main at dc96f0be; selftest 5 of 5 reproduces); **goal** (a derivation is judged first on whether its steps hold); **mathematics first** (made-up lines only: `i8_check.py`, output in `i8_check_output.txt`). No song, no P1 record and no rated record was read.

| step | holds? | why |
|---|---|---|
| axiom 4 (a cadence is a level of parallelism) | **assumed, as the page says** | The sources the page cites read the words' own levels. None reads a tune. So the law rests on this assumption and on axiom 5. |
| 1. two pairings of a section's lines | **holds** | Both pairings are well defined. Exact equality and CMUdict set their edges (D, E). |
| 2. RHYME_FIT = MATCH_R − MATCH_N | **holds as arithmetic** | But the range and the cost of one note are set by the rhyme scheme (C). |
| 3. the law: higher is better | **does not follow** | It ranks a tune that never comes home above a period (A). |
| 4. where it is silent | **the code does not do what the page says** | B. |
| 5. invariance; comparable across songs | **transposition holds; across songs does not follow** | C. |

## A. The law prefers a tune left open to one that closes (direction)
- **The case:** a four-line period. Line 2 ends open on degree 2 (a half cadence) and line 4 comes home to the tonic. Lines 2 and 4 rhyme. That is the most ordinary shape a sung stanza has.
- **The period breaks the pair.** Because line 4 comes home and line 2 did not, the rhyming pair does not share a cadence. Leaving line 4 on degree 2 keeps the pair, and the tune never closes.
- **XAXA (only 2 and 4 rhyme): period −0.200; left open +0.800. ABAB: period +0.500; left open +1.000.**
- Axiom 5 says that levels which pair different lines compete. Here the tune pairs differently on purpose: the closing line must differ from the half cadence. Lerdahl and Jackendoff, the page's own axiom 3, treat that contrast as structure, not as conflict.
- **At P1 this is the likely case.** A place at a stanza's last line end, where the kept side resolves, is read against the kept side.
- **Mend (the author's to choose, before P1):** either leave out pairs that include a section's closing line, or read the cadence by its function (open or closed) rather than its exact notes. Then show on made-up lines that the period no longer loses.

## B. Step 4 says a section with nothing but rhymes gives no reading; the code pools it
- **The case:** a verse of ABAB rhymes, with the tune pairing exactly those lines (+1.000), and a chorus whose four lines all rhyme, on four different cadences. Alone, the chorus gives no reading (R 6, N 0).
- **Together, as the code reads them: +0.250.** The chorus's six rhyming pairs enter the pooled count. Step 4 as worded gives +1.000.
- **Mend:** read and pool sections that have both kinds of pair, as step 4 says, or reword step 4. Either way, say which.

## C. The rhyme scheme sets the scale, so songs are not comparable
- **The ceiling is the same for every scheme:** over all 15 ways four lines can share cadences, the top is +1.000.
- **The floor is not:** −0.333 (AAAX), −0.500 (ABAB, AABB, ABBA), −0.600 (XAXA).
- **One changed last note costs:**
  - 1.000 in XAXA (its only rhyming pair);
  - 0.500 in ABAB or AABB;
  - 0.250 in an eight-line ABABCDCD.
- So a gap between two songs partly reads how many rhyming pairs they have. Step 5's "comparable across songs" does not follow, and falsifier 2 (Kendall's τ over the rated songs) reads scheme as well as the law.
- **Within a P1 pair this is harmless**, since both sides share the scheme. But one note can carry the whole reading there (XAXA: 1.0 to 0.0).
- **Mend:** keep I8 within a song, as I6 now is. Or scale by each scheme's reachable range, and state which before τ is read.

## D. "The same cadence" is exact
- The tonic reached 2→1 and reached 7→1 count as different cadences: XAXA +0.800 against −0.200.
- Degree 2 by a repeated note and degree 2 by a step down count as different: ABAB +1.000 against +0.500.
- So a melodic rhyme in the loose sense (the same goal, approached another way) reads as no rhyme.
- Transposition with the key leaves the reading unchanged (+1.000), as the page says.
- **Mend (wording, or a variant fixed before P1):** say that the law reads exact cadence repetition, or read the degree alone.

## E. Songs' slant rhymes read as no rhyme
- CMUdict's rhyming part gives `rhymes('time','mine')` and `rhymes('home','alone')` as False.
- **ABAB with a slant B rhyme:** the tune that pairs lines 2 and 4 reads +0.800, and the tune that breaks the pair reads +1.000. The law rewards breaking a rhyme the writer meant.
- **XAXA whose only rhyme is slant:** no reading at all.
- At P1, where words are the writer's choices, slant rhymes are common.
- **Mend:** state the exact-rhyme reading as a limit, or add a stated slant rule (the same stressed vowel), fixed before P1.

## What is sound
- The quantity is well defined and transposition-invariant.
- The probe stands: under random cadences it sits near 0 and rises only with agreement (+0.12).
- I8-a and I8-b read as written (ABAB, no closing contrast in either).

## Verdict on I8's steps
- **Steps 1 and 2 hold. Axiom 4 is an assumption, stated as such.**
- **Step 3's direction does not follow (A):** the law ranks a stanza that never closes above a period, and this is likely where P1 reads it.
- **The code does not do step 4 as worded (B). Step 5's comparison across songs does not follow (C).**
- Exact cadence and exact rhyme are limits to state or choose before P1 (D, E).
- **Back to test songs: mend A and B, and state C, D and E. No reading on P1 until A is answered.**
