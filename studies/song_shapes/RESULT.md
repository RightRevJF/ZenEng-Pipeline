# Song shapes, test 1: result

Printed by `python3 -I studies/song_shapes/run.py <MTC file>` at 2026-11-28T15:53:40 (code at fbdd6aa), which wrote this file and `result.json`. The rule: `PREDICTION.md`.

Families 1962 (test half 992, confirm half 970). Family size: median 1, mean 2.70, most 48; 1163 of size 1.

K = 6; pass level .05 / 6 = 0.00833 one-sided. Power for a partial correlation of 0.10 (test half at the pass level, times the confirm half at .05).

## The six tests (deciding)

| Test | Predicted | Test half: size, p | Confirm half: size, p | Power | Verdict |
|---|---|---|---|---|---|
| Arrival dip (calmer arrivals) | lower | +0.0268, 0.9029 | -0.0417, 0.0272 | 0.71 | missed |
| The tune teaches itself | higher | +0.0210, 0.2179 | +0.0022, 0.4623 | 0.71 | missed |
| Moderate culture surprise (inverted U) | negative squared term | -0.0231, 0.0723 | -0.0131, 0.1993 | 0.71 | missed |
| A late peak | higher | +0.0215, 0.1980 | +0.0129, 0.2949 | 0.71 | missed |
| Arched phrases | higher | +0.0647, 0.0041 | +0.0341, 0.0903 | 0.71 | missed |
| Surprise sits in the journey | higher | -0.0387, 0.9342 | -0.0344, 0.9101 | 0.71 | missed |

Verdicts: missed 6

Size is the change in log(family size) per standard deviation of the measure (for S3, the squared term), with length, repetition, metre, mode and decade held. p is one-sided in the predicted direction.

## Reported, deciding nothing

**Collected more than once** (logistic, size 2 or more against 1), same controls:

| Test | Test half: size, p | Confirm half: size, p |
|---|---|---|
| Arrival dip (calmer arrivals) | +0.1138, 0.9485 | -0.0223, 0.3866 |
| The tune teaches itself | +0.0600, 0.2153 | -0.0497, 0.7367 |
| Moderate culture surprise (inverted U) | -0.0998, 0.0435 | -0.0534, 0.1681 |
| A late peak | +0.0729, 0.1625 | -0.0544, 0.7624 |
| Arched phrases | +0.2034, 0.0030 | +0.1333, 0.0366 |
| Surprise sits in the journey | -0.1369, 0.9692 | -0.1267, 0.9419 |

**The earliest-collected melody instead of the md5 pick** (OLS as above):

| Test | Test half: size, p | Confirm half: size, p |
|---|---|---|
| Arrival dip (calmer arrivals) | +0.0600, 0.9928 | +0.0351, 0.9333 |
| The tune teaches itself | +0.0014, 0.4801 | +0.0278, 0.1448 |
| Moderate culture surprise (inverted U) | -0.0340, 0.0287 | -0.0133, 0.1801 |
| A late peak | +0.0513, 0.0284 | -0.0026, 0.5416 |
| Arched phrases | +0.0798, 0.0008 | +0.0334, 0.0915 |
| Surprise sits in the journey | -0.0289, 0.8653 | -0.0200, 0.7882 |

**Continuum or types?** Best k-means silhouette (k = 2 to 6) on phrase DCT coefficients 1 to 4, 1962 melodies: real 0.172, Gaussian surrogates median 0.179, 95th percentile 0.185. No sign of types: shape here is a continuum.
