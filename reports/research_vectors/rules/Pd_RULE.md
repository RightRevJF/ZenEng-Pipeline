# Rule file: FRAMEWORK's margin law as a bench count, a chorus's inner repetition against how often it returns (written 16 Dec, before any reading)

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

## The test
- **Statistic:** the share of songs with inner repetition in OFTEN minus that share in TWICE.
- **Test:** Fisher's exact test, one-sided (OFTEN lower), α = 0.05.
  - **Pass:** the OFTEN share is lower and p < 0.05.
  - **Kill:** the OFTEN share is at or above the TWICE share.
  - Otherwise unsettled.
- **Power:** fewer than 10 songs in either class is under power, and no pass.
- **Printed beside, not read:** the share at k = 3; the shares with tunes counted as the same under transposition only (intervals equal, durations free); each class's median number of chorus lines and median song length in bars.

## Confounds, named before reading
1. **Length:** longer songs have more choruses and may have longer choruses; a longer chorus has more chances for two lines to match. That pushes **against** the account, so a pass survives it.
2. **Style and era:** songs with many choruses may be a different style. Unknown direction.
3. **The count of hearings is a fact of the recording's form,** which I2 places with the work for songs held as one record. Stated.

## What each outcome withdraws
- **Kill:** the margin law's bench form. The judge pair (A B C D against A A B A at k ≥ 4) stays in PROTOCOL.md only as a judge test, with the bench against it said beside it.
- **Pass:** nothing is withdrawn; the law has survived one test it could fail, against a lore that predicted otherwise.
- **Unsettled:** printed in TRIED.md.
