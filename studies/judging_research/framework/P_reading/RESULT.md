# The reading of 26 Dec 2026: the four objects on P1 to P6 (judging research, the 10:17 pass)

Under rules 19 to 23 of coord/ORDER_the_reading.md and `READING_ORDER.md`. Each object was read once, in the fixed order, through the guards, against its own committed EXPECTATIONS. **Nothing was mended or read again.** No fault was found in judging research's code, so RULES item 4 was not needed.

## What was run, and when (ET, 26 Dec)
1. **10:20, the gather.** It pinned every branch at its last commit at or before 07:30:
   - formulas 6bf589b3. This differs from the 9e632e96 the maintainer confirmed at 07:03 only in `HARMONY_in_one_page.md`, so the wrapper is the same.
   - research-vectors 467e3e5d.
   - main 1c1d38b1.

   That made 246 files. **G1 to G5 pass for all four objects.** Committed as 89d80841. After 07:30 only two of formulas' pages changed (ONE_PAGE and README), and neither is read.
2. **`read_instruments.py`, once for each object:**

   | Object | Start | Took |
   |---|---|---|
   | formulas | 10:21 | 39 s |
   | research vectors | 10:32 | 44 min, nearly all of it P3's 200-resample bootstrap |
   | test songs | 11:16 | 1 min |
   | joined | 11:17 | 43 min |

   A first start of research vectors at 10:22 was cut off by a ten-minute limit on my shell before it wrote anything. It was started again at 10:32, unchanged. That second start is the run of record.
3. **12:03, `read_join.py` on all four together.** It took 22 min, including two fresh-process fingerprints for each object.

The outputs are `../P_proof_instruments/READ_<object>.json` and `../P5_parting/READ_join_formulas_joined_research_vectors_test_songs.json`.

## The verdicts each object counted (its own EXPECTATIONS)
| Object | Counted (K) | P1 | P3 (α = .05/K) | P6 | Broken? |
|---|---|---|---|---|---|
| formulas | P1, P3 (2) | no forbidden outcome | d′ −0.05 ± 0.09, against a bound of 1.59 + 1.96·SE: no forbidden outcome | not claimed | **no** |
| research vectors | P1, P3, P6 (3) | no forbidden outcome | d′ 0.00 ± 0.00 (every score tied), against a bound of 1.39: no forbidden outcome | **forbidden:** see below | **yes, on P6** |
| test songs | P1, P3 (2) | no forbidden outcome | d′ −0.01 ± 0.03, against a bound of 1.39 + 1.96·SE: no forbidden outcome | not claimed | **no** |
| joined | P1, P3 (2) | no forbidden outcome | d′ 0.00 ± 0.00 (research vectors' CLOSE, every score tied): no forbidden outcome | not claimed | **no** |

**Research vectors is broken on P6.** It claimed V = H to be one-way: reversed copies would read higher. The rule forbids a one-way quantity that moves by more than 0.01 SD on fewer than 90% of the reversed copies. H moved on **1 of 28** line-reversed copies and **2 of 28** copies played backwards. The one line-reversed copy that moved read higher. The two backwards copies that moved both read lower, against the declared direction. That is under half, so the second clause is not broken.

On the parting songs' reversed copies (P6b, which no one counted), H moved on 33% and 44% of the copies. That is still far short of 90%.

The likely reason, offered as a description and not as a rescue: most first-family line ends are signed by a long note, so H closes every line and holds little open either way round. Research vectors' P2 table shows the same thing. H is 74.7 to 82.0 across the sixteen crossed songs, and is set almost wholly by the rhythm. Under rule 22, research vectors gives its own paragraph, and mending waits on the writer.

**What "not broken" is worth here.** It is said plainly, because the windows said it before the reading:
- **P1 was a weak test for formulas, test songs and the joined object.** Their states hold the lines whole, so only identical notes can share a state. P1 could catch only non-determinism, and P4 shows none.
- **P3 risked nothing for anyone.** Formulas' CLOSE reads only the count of lines. Test songs' and research vectors' CLOSE carry nothing about G's phrase ends: η is 0.000 for all four.

So the three that stand stand on tests that could hardly have failed them.

## The forecasts, against what came out
**Formulas.**
- All 8 P1 pair forecasts came out right: only the identical control is a metamer.
- P3 d′ landed inside its forecast band of −0.3 to +0.3.
- It forecast at least one P2 single-cancellation failure. There were 7 of 12 on the 4 × 4, and 0 of 6 on the 3 × 3.
- It forecast V below 2 bits. On all 16 crossed songs V is 0.14 to 0.80 bits.
- Two of its P5 forecasts came true:
  - R2 parts from test songs' L at MOVE's chromatic contrast. Paid stands still at −0.07 SD, while L falls by 1.62 SD.
  - R5 agrees with research vectors below 90% on REST, at 33%.

**Research vectors.** 6 of 8 P1 pair forecasts came out right. It forecast two metamers that did not hold:
- B03/B04 (lines 2 and 3 swapped);
- B07/B08 (both closed at line 4). That forecast carried a condition on the pitch-class sets.

Its state grouped B01, B04 and B05; it forecast B04/B05 as a metamer, and that came true. Its P6 direction is the claim that broke.

**Test songs.** All 8 P1 pair forecasts came out right.
- B04/B06's row gap was the largest, as forecast.
- B03/B04's was small, as forecast.
- It forecast B11/B12 as the smallest gap of the seven built pairs. It came second smallest, at 0.10 against B03/B04's 0.03.

**Joined.** All 8 P1 pair forecasts came out right: only the control is a metamer.

## Reported only (no verdict)
- **P2.** Formulas, test songs and the joined object each fail cancellation on the 4 × 4, so no sum of a tune part and a time part can give their order. Research vectors fails none, so a sum may exist; its V is set by the rhythm.
- **P6, where nothing was claimed.**
  - Test songs' taught S₁ reads lower backwards on 24 of 28 copies.
  - Formulas' V moves on 22 of 28 copies, lower on 12.
  - Formulas' line-reversed and backwards readings are identical, copy for copy.
- **Beside V.** Formulas' "understood" (the whole song) has a P1 rank of 2, against V's 9. It fails 1 single cancellation of 12, against V's 7, and moves on 43% of the reversed copies. R2 and R3 of each object are in the JSON. Research vectors hands no R2, R3 or BESIDE.

## P4, frozen constants: no forbidden outcome, for all four
- Every CONSTANTS entry equals its committed file.
- The two fresh runs give identical fingerprints for each object.
- The two shared constants, 20 cents and 4 slots, have one value each.

## P5, two routes to one quantity: every claim of sameness between windows is broken
| Route | Pair | τ_b on the 160 instrument songs (needs ≥ 0.8) | The parting songs |
|---|---|---|---|
| R1, open load | research vectors / test songs | −0.11: **forbidden** | 8 contrasts part (SIGNS, RETURN, ENDSIGN): **forbidden** |
| R2, cost | formulas / test songs | 0.60: **forbidden** | MOVE chromatic, and ORDER rotated and nested, part: **forbidden** |
| R3, learned | formulas / test songs | −0.27: **forbidden** | 4 contrasts part: **forbidden** |
| R4, held | formulas / research vectors | −0.18: **forbidden** | ORDER rotated and nested part: **forbidden** (test songs stands outside R4, as ruled) |
| R5, the rest | formulas / research vectors | 41% agree (needs 90%): **forbidden** | 33% on REST: **forbidden** |
| R6, line ends | research vectors / test songs | 1.5% of marks shared: **forbidden** | 4.0%: **forbidden** |

**The joined object against its own sources** (ruling 3: reported, not counted as passes):
- R1 research vectors / joined: τ_b 1.0.
- R6 research vectors / joined: 100%, as expected, since the finder is the same. No fault of code.
- R2 formulas / joined: τ_b 0.81, and no contrast parts.
- Formulas' own quantities computed on *found* lines instead of told ones do not keep their order:
  - R3 τ_b 0.65;
  - R4 τ_b 0.68;
  - R5 72.5% on the instruments and 33% on REST.

  That is a fact about what finding the lines does to the ledger, not a pass or a failure.

**The finder report** (the share of told ends found):
- Research vectors and the joined object: long notes 100%; a returning opening figure 94%; mixed signs 77%; silence 39%; no sign 17%. Every RETURN level is 100%.
- Test songs' dip cuts find 0% to 12.5% of told ends on every sign, and 0% on long notes.

What it means: the three listeners are each internally steady (P4), but on these songs they are not one system measuring one set of quantities. Each route the windows called "the same" orders the songs differently. Several run against each other: R1, R3 and R4 have negative τ.

## Rule 23
Something is left standing: formulas, test songs and the joined object break nothing they counted, and P4 stands for all four. So, by rule 23, our thirteen songs are read the same day by the maintainer, forecasts first. That reading is the maintainer's, not this window's.

## What this cannot say
- **These are made-up songs built by this window. A pass here says nothing about listeners or about whether music is good.** A failure on P5 forbids the claim of sameness, not either system.
- **What stands, stands on weak tests** (see above).
- **Research vectors' P6 failure was met on songs whose line ends are almost all signed by long notes.** INTERFACE §5 said before the reading that this is where H has least to hold. That is a limit of the first instruments, said in advance, and it does not undo the verdict.
- P3's ceiling holds for G only.
- Eight seeds a contrast: a small effect can read as still.
- No harmony and no words were in any song.
