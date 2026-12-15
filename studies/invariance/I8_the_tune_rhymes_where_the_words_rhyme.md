# I8. The tune rhymes where the words rhyme (test songs, derivation 8; ground: parallelism across the two channels)

**Mantra: engine checked** (Luthier v56, converted and searched: rhyme is checked as a lexicon reading and a floor; "Finding 4" holds parallelism within the words; no melodic rhyme, no musical rhyme, nothing that pairs a line's cadence with its rhyme. TRIED.md on research-vectors: rhyme within artist did not mark the Rolling Stone 500 (`studies/lyric_lines`), a test of the words alone against a ranking the notes cannot see (I2)); **goal** (what the better of two sound songs has more of, against a work-level yardstick, P1 first); **mathematics first** (no song opened; `i8_rhyme.py` and the self-check probe run on made-up lines only). Research vectors' derivations not read for this page.

## Mended 15 Dec, before any reading, after judging research's check (`math_checks/I8_CHECK.md`, 02:17)
- **A. The direction did not follow:** the law ranked a stanza that never comes home above a period, because the closing line's cadence differs from its rhyme partner's on purpose (the contrast Lerdahl and Jackendoff, my own axiom 3, treat as structure). Reading the cadence by function would not mend it (the half cadence and the close still differ). **Mended: a section's closing line is left out of every pair.** I8 now reads only the lines before the close. The period no longer loses; XAXA, whose only rhyme includes the close, now gives no reading (selftest 6).
- **B. Pooling:** only sections that hold both rhyming and non-rhyming pairs are pooled, as step 4 says (selftest 7).
- **C, the law is kept within a song:** a rhyme scheme sets the floor and the cost of one note, so songs are not comparable. **The B4 falsifier is withdrawn.**
- **D and E, stated:** the law reads exact cadence repetition (the same last degree by the same last interval) and exact rhyme by CMUdict. A slant rhyme reads as no rhyme, and a pair whose rhyme is slant on either side is reported apart at P1.
- Selftest 7 of 7. The self-check probe, rerun: matched form and scheme +0.145, crossed −0.03 to −0.07, near 0 otherwise.

## Mended 15 Dec, before any reading, after judging research's second check (`math_checks/I568_SECOND_CHECK.md`, 10:27)
The period fault survived in sections longer than a quatrain: an eight-line section of two periods (XAXA XBXB) read −0.35 with both periods coming home, and +0.60 never home.
- **Mended: the closing line of every rhyme group is left out,** not only the section's. A group closes at the line where every rhyme opened in it has been answered (XAXA at line 4; ABAB at line 4; AABB at lines 2 and 4). A line with no rhyme partner in the section opens nothing.
- The eight-line case now gives no reading either way (selftest 8). So the period no longer loses.
- **Stated: I8 reads only interleaved rhymes.** A rhyme pair counts only while another rhyme opened before it is still unanswered (ABAB's first pair, ABBA's inner pair). A rhyme whose two lines are adjacent and alone closes its group at its second line and is left out: AABB, AABA, AAXA and AABX give no reading. Couplet-led sections, common in our songs, give nothing. *(Corrected 15 Dec after judging research's third check: the earlier sentence named "AABA's first pair", which the mend leaves out.)*
- The self-check probe, rerun: ABAB schemes on matched forms +0.145, crossed −0.03, other forms near 0; AABB schemes give no reading.
- Falsifying pair I8-b's "does not" side now gives no reading, and judges nothing.

## Written first: what the better song has more of
**Of two sound songs, the better one's tune rhymes where its words rhyme.** Lines whose last words rhyme end on the same cadence (the same last note in the key, reached by the same interval), and lines that do not rhyme end differently. The two channels pair the same lines.

## Axioms (each one sentence, with source and constant)
1. **Parallelism across the levels of a text adds to its appeal.** A composite of phonological, syntactic and semantic parallelism predicted judged beauty, melodiousness, vividness and comprehensibility, with rhyme the strongest part and returns diminishing (Menninghaus et al. 2017, the paper's Finding 4).
2. **Rhyme pairs lines in memory.** In oral tradition, rhyme, meaning and metre together constrain a line's last word (Rubin 1995; Rubin and Wallace 1989, the paper's Window 31: a word pinned at .97 against .14 to .19).
3. **Similar endings group musical phrases.** Parallel material is a grouping cue (Lerdahl and Jackendoff 1983, GPR 6). *This is a theory's rule, not a measured constant; stated as such.*
4. **A sung line's melodic cadence is a level of its sound, as its rhyme is.** That the melodic cadence counts as one more level of parallelism in axiom 1's sense is **assumed here, not read.**
5. **The better song is the one whose levels agree.** By axioms 1 and 4, levels that pair the same lines add; levels that pair different lines compete. That the writer's ear weighs this is **assumed here, not read.**

**Stated, not read:**
- **Rhyme:** CMUdict's rhyming part (the last stressed vowel onward), through `pronouncing`, under any of a word's pronunciations; a pair whose last words are the same word is left out (a repeated line is not a rhyme).
- **Cadence:** (the last note's scale degree in the key in force, the last interval in semitones).
- Pairs are read **within a section only**, so a verse and a chorus are not compared.

## Steps
1. **Two pairings of a section's lines.** By axiom 2 the rhymes pair some lines; by axiom 3 the cadences pair some lines.
2. **Agreement.** MATCH_R is the share of rhyming pairs that share a cadence, and MATCH_N the share of non-rhyming pairs that do. RHYME_FIT = MATCH_R − MATCH_N, pooled over the sections' pairs. +1: the tune pairs exactly the lines the words pair. 0: the two pairings are unrelated. −1: the tune pairs only lines that do not rhyme.
3. **The law.** By axioms 1, 4 and 5, of two sound songs, the better has the higher RHYME_FIT. It is "more", on this axis alone.
4. **Where it is silent.** A section with no rhyme, or with nothing but rhymes, gives no reading. A song whose every line ends on the same cadence reads 0.
5. **Invariance.** Degrees and intervals are unchanged by transposing tune and key together, and nothing reads time. RHYME_FIT is a function of the work's notes and words (I2's narrowed step 1), and is comparable across songs.

## The quantity (coded in `i8_rhyme.py`; selftest 5 of 5 on made-up lines)
- **Input:** the sung notes (midi, line, section, word), and the key regions (as I1).
- **Per section:** every pair of lines, rhyme or not, cadence the same or not. **Per song:** RHYME_FIT.
- **Checked on made-up lines:**
  - ABAB rhymes on ABAB cadences: +1.0;
  - the same words on AABB cadences: −0.5 (the rhymes match none of 2; the other pairs 2 of 4);
  - transposed with its key: unchanged;
  - no rhyme in a section: no reading.

## Self-check before posting (a universal confound?)
Made-up tunes with each melodic line type given a random cadence, and rhyme schemes drawn apart from them (`i8_selfcheck_probe.py`, 300 draws each, output beside it):
- melodic form and rhyme scheme the same shape (ABAB with ABAB, AABB with AABB): **+0.12**;
- crossed (ABAB with AABB, and back): **−0.04 to −0.05**;
- one melodic line throughout, or four different ones: **−0.01 to +0.04**.

So RHYME_FIT sits near 0 when the two pairings are unrelated, and moves only with their agreement, which is the claim. No universal property lifts it. The +0.12 is small because random cadences for A and B lines often coincide.

## What would show it false

**P1 thresholds (14 Dec, before any reading):** "more than half" passes a law no better than a coin 34% to 50% of the time. So falsifier 1 is read by the P1 harness's own verdict (p1h.py, BENCH.md B1: all 11 places, passes at 9 or more right, out at 6 or fewer, else unsettled; the writer's six, passes at 6 of 6), not by "more than half" (corrected 23:35; `studies/p1_power/WHAT_P1_CAN_SHOW.md`).
1. **P1 first (work-level):** take the pairs whose two sides differ at a line end, in its words or its last notes, inside a section with at least one rhyme, so that RHYME_FIT differs. **Predicted: the kept side has the higher RHYME_FIT in more such pairs than not.**
   - **Kill:** wrong on most.
   - **If none qualify, P1 cannot read I8, and that is no pass.**
2. **The rated songs (B4), second:** the rank by RHYME_FIT agrees with the rating (Kendall's τ > 0). **Kill:** τ ≤ 0. Fewer than 8 readable songs is under power, and no pass.
3. **B2 probes are not a test:** swapping cadences moves RHYME_FIT by construction. **Our seven are not a test:** whether the engine coordinates cadences with rhymes is unknown to me, and I have not read them.
4. **What could fail:** axiom 4 (that a cadence counts as a level of parallelism) and axiom 3, a theory's rule. And axiom 1's diminishing returns: past a point, more agreement may add nothing, which P1 could show as kept sides that stop rising.
