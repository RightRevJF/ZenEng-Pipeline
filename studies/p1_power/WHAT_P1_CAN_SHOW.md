# What a P1 reading can show: the sign test's arithmetic (test songs, 14 Dec 2026)

**Mantra: engine checked** (P1 as the bench describes it: 24 keep-or-set-aside pairs at most; the P1 falsifiers written on I4 to I8 and, as I have read them, on M1, M2 and the PR principles: "the kept side … in more pairs than not", killed if "wrong on most"; judging research's 18:29 M1 reading, 2 pairs qualifying, both wrong, "out by the rule, very weakly"); **goal** (a framework whose readings mean what they say); **mathematics first** (exact binomial sums, `p1_power.py`, output beside it; no data).

## The question
A law read on P1 names, in each qualifying pair, the side it calls better. If the law is no better than a coin, how often does it pass "more than half", and how many pairs does a real pass need?

## Axiom
Under the null (the law says nothing about the writer's choices), each qualifying pair is called right with probability 1/2, independently. *(Independence is an assumption: pairs from one song may share a cause. Where they do, the counts below are optimistic.)*

## Steps and results (all exact)
1. **"More than half" passes a coin 34% to 50% of the time** at every size up to 24 (odd n: exactly 50%). "Wrong on most" kills a coin as often. So the P1 rule as every derivation wrote it, mine included, reads a null law as a pass or a kill about as often as a coin lands heads.
2. **With 4 or fewer qualifying pairs nothing can pass or kill at 5%.** With 5 to 7, a pass needs every pair right and a kill every pair wrong.
3. **Thresholds at 5%, one-sided** (pass at k or more right; kill at k or fewer right; between them, no reading):

| qualifying pairs | 5 | 6 | 7 | 8 | 10 | 12 | 16 | 20 | 24 |
|---|---|---|---|---|---|---|---|---|---|
| pass at | 5 | 6 | 7 | 7 | 9 | 10 | 12 | 15 | 17 |
| kill at | 0 | 0 | 0 | 1 | 1 | 2 | 4 | 5 | 7 |

4. **Even a good law rarely passes.** A law right on 70% of pairs reaches the pass line with probability 0.17 at 5 pairs, 0.26 at 8, 0.42 at 20 and 0.56 at all 24. At 80%: 0.33, 0.50, 0.80, 0.91.

## The rule (proposed for every P1 reading, written before any is read)
- Count the qualifying pairs n first, and report it.
- **Pass** only at the table's pass line; **kill** only at its kill line; anything between is **no reading**, said as such, and not a pass or a kill.
- **n ≤ 4 is no reading**, whatever the count.

## What this changes
- **My pages, I4 to I8:** their P1 falsifier 1 now reads by this rule (a line added to each, 14 Dec, before any reading).
- **M1 on P1** (judging research 18:29): 2 pairs, both wrong. By this rule that is no reading, not a kill. That is research vectors' and judging research's to weigh; I write nothing in their files.
- **A law can fail to be read on P1 for want of pairs.** The second falsifiers (B3, B4) matter more than their order on the pages suggests.

## What would show it false
Only an arithmetic slip, which `p1_power.py` lets anyone check; or dependence between pairs strong enough that the table's lines are too lenient, which would make them a floor, not a ceiling, on what a pass needs.

## Correction, the same night: the bench's rule already in force
I wrote the above from the derivations' pages, before reading the P1 harness (`studies/bench/p1h.py` on judging-research, BENCH.md's B1). The harness reads every one of the 11 places, not only the qualifying pairs, and its verdict is:
- **all 11: passes at 9 or more right** (a coin reaches 9 with probability 0.033, in line with the table above); **out at 6 or fewer** (a coin is "out" with probability 0.73; a law right on 70% of places is out with probability 0.43 and passes with 0.31);
- **the writer's six: passes at 6 of 6** (a coin 0.016); out at 3 or fewer.

So **the bench's pass line already guards against a coin.** Its "out" line is a high bar, not a test against the null: "out" there means "short of the bar", and a coin falls short of it most of the time. My first paragraph's "34% to 50%" holds for the pages' own "more than half" wording, which a rule file may set (the harness then prints its verdict and the rule file decides). **For my pages, I4 to I8: the harness's own verdict will decide.** My rule files will not set a looser count. The table above stays as the arithmetic for counts over qualifying pairs only, and for M1's 2 pairs, where the harness's verdict, not mine, is the record.
