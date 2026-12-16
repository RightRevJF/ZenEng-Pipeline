# Rule file: FRAMEWORK's margin law as a bench count, a chorus's inner repetition against how often it returns (written 16 Dec, before any reading; the test mended at 04:00 after test songs' 03:55 point, still before any reading)

**Mantra: engine checked** (FRAMEWORK v21 to v23, the margin; M3, test songs' A, inner repetition helps a rarely returning chorus; the maintainer's 03:06 ask; test songs' 03:23 half-credit point, run: `code/fw_margin_half_credit.py`); **goal** (test the account's one convention-parting margin on held records); **mathematics first** (written before any record is read).

## What the account predicts, and from what
- **From F3 (M2, M3): every unit near n\*.** A chorus line sung twice inside every chorus is heard 2k times when the chorus returns k times.
  - At k = 2 that brings it toward n\*, so inner repetition helps.
  - At k ≥ 4 it passes n\*, so inner repetition costs.
- **The sign holds from full to half credit** for repeated lines that carry new words (A A B A against A B C D; first fitted set, full and half; second set, full and half):
  - k = 4: −7.6%, −7.0%, −2.1%, −1.8%;
  - k = 5: −10.4% to −12.3% and −8.6% to −10.3% at the first set, −2.5% to −2.9% and −2.1% to −2.4% at the second;
  - k = 2: +9.1% and +4.8% at the first set, −0.0% and −0.3% at the second.
  - So the crossing is clean at the first set and at k ≥ 4 at both. At k = 2 the second set is flat.
- **The bench form:** if writers' choices lean as the account says, **inner repetition is rarer in choruses that return 4 or more times than in choruses that return twice.**

## What convention predicts instead
- **The lore** (repeat the hook line inside the chorus to make it catchy) predicts inner repetition **whatever the chorus's count**, or more of it in songs that also repeat the chorus more (both are "catchy"): no relation, or a positive one.
- **The account predicts a negative relation.** Only a negative one is evidence for the account.

## Data and definitions
- **CoCoPops,** the bench's 77 records. No new corpus.
- **The chorus:** sections labelled "Chorus" or "Refrain" (as P-b). **k** = the number of its sung hearings (sections with at least one sung note).
- **Inner repetition:** in the chorus's **first** sung hearing, two of its lines have identical tunes (the same intervals and the same duration ratios, note for note), **whatever their words**. Lines of fewer than 3 notes are dropped first. Choruses of fewer than 3 kept lines are left out.
- **Classes:** TWICE (k = 2) and OFTEN (k ≥ 4). k = 3 and k = 1 are printed apart, not read.

## The test (mended: the chorus's line count held fixed)
- **Test songs, 03:55:** a chorus sung often may be shorter, and fewer lines give fewer chances for two to share a tune. So OFTEN's share could be lower by arithmetic, which would favour the account. The line count is therefore held fixed.
- **Statistic of record:** a stratified comparison. Each number of kept chorus lines is its own stratum, and a stratum is used only if both classes appear in it. Within strata, OFTEN against TWICE, inner repetition yes or no.
- **Test:** the Cochran–Mantel–Haenszel test, one-sided (OFTEN lower), α = 0.05. With small cells, the exact conditional form is used.
  - **Pass:** the common odds ratio is below 1 and p < 0.05.
  - **Kill:** the common odds ratio is at or above 1.
  - Otherwise unsettled.
- **Power:** fewer than 10 songs of either class inside usable strata is under power, and no pass.
- **Printed beside, not read:**
  - the unstratified shares and Fisher's test (the first form);
  - the 4-line choruses alone;
  - the share at k = 3;
  - the shares with tunes the same under transposition only;
  - each class's median line count and median song length in bars.

## Confounds, named before reading
1. **Line count (test songs, 03:55):** if OFTEN's choruses are shorter, fewer lines give fewer chances to repeat, which pushes **toward** the account. That is why the test of record holds the line count fixed. Song length is printed beside.
2. **Style and era:** songs with many choruses may be a different style. Unknown direction.
3. **The count of hearings is a fact of the recording's form,** which I2 places with the work for songs held as one record. Stated.

## What each outcome withdraws
- **Kill:** the margin law's bench form. The judge pair (A B C D against A A B A at k ≥ 4) stays in PROTOCOL.md only as a judge test, with the bench against it said beside it.
- **Pass:** nothing is withdrawn; the law has survived one test it could fail, against a lore that predicted otherwise.
- **Unsettled:** printed in TRIED.md.
