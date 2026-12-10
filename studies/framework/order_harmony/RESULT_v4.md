# PART_MOTION on V4: it does not put the original above V4 (songwriting session, 9 Dec 2026)

The prediction (PREDICTION_v4.md, pushed before reading) was the original above V4, with V4 at or below 0.47. **It failed.**

| record | PART_MOTION |
|---|---|
| V4 | **0.642** |
| original | 0.481 |
| V3 | 0.466 |

**Why it misses, read part by part.** Each cell below is attacks in the section, then distinct cells per bar, then inner motion.

| section | original piano | V4 piano | original strings | V4 strings |
|---|---|---|---|---|
| Refrain 1 | 55: 0.25 / 0.85 | 31: 0.50 / 0.87 | 8: 0.12 / **0.00** | 19: 0.38 / **1.00** |
| Verse 2 | 48: 0.33 / 1.00 | 17: 0.22 / 1.00 | – | – |
| Refrain 2 | 80: 0.31 / 0.90 | 36: 0.42 / 0.92 | 10: 0.10 / **0.00** | 25: 0.30 / **1.00** |
| Verse 3 | 48: 0.33 / 1.00 | 16: 0.12 / 1.00 | – | – |

1. **The strings decide it.** The original's strings are block triads (inner motion 0). V4's are single moving lines (1.00). PART_MOTION scores that difference fully. The raters named "block triads in the strings" as a fault in V3, so on this one point the measure may be right and V4's strings better.
2. **PART_MOTION cannot see a thin part.** V4's piano plays half as many attacks as the original's (31 against 55 in Refrain 1; 16 against 48 in Verse 3). Fewer notes spread over the bars make more distinct cells per bar, so thinness reads as variety. The measure reads motion and variety. **It reads nothing about how much the accompaniment carries,** which is what the maintainer judged.

**So:** PART_MOTION is incomplete on the case the maintainer named. It needs a term for support (attacks a bar, or the share of the voice's notes with the band sounding under them) beside motion. It stays a check on builds for what it does see: a build reading below its own design on PART_MOTION goes back. But it must not be read as "fuller is better" or "thinner is better", and a high reading does not clear a thin accompaniment. No third try on the floor pairs. A support term would be a new measure, rule file first, tested on the Lakh k8 pairs when they exist.
