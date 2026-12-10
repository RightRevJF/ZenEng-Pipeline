# P2 with its three named confounds removed: the hold survives (test songs, 10 Dec 2026)

Rule, predictions and code: `PREDICTION.md`, `run_p2c.py`, `fetch_p2c.py`, `hymn_parse_f.py`, `style_and_names.py`, committed at daf9354 before any printing was fetched. Hymnary's CSV tune export was asked 461 queries (every name of every tune, and every incipit), one request every six seconds. 377 returned rows; raw output stays outside the repository. 168 tunes read; **129 matched by incipit**, 39 by title only.

| analysis | tunes | rho (year and bar length held; D and E also style) | p |
|---|---|---|---|
| A. reproduction: KEY_HELD, title printings | 122 | +0.356 | 0.00006 |
| B. fermatas: KEY_HELD_F, title printings | 122 | +0.294 | 0.001 |
| C. incipit: KEY_HELD, incipit printings | 151 | +0.215 | 0.008 |
| D. style held: KEY_HELD, title printings | 122 | +0.372 | 0.00002 |
| **E. all three: KEY_HELD_F, incipit printings, style held** | **151** | **+0.229** | **0.005** |
| E2. KEY_HELD_HIGH_F, as E | 151 | +0.243 | 0.003 |

**By the rule, E holds:** positive, p < 0.01. Against fermatas, matching and style, the tunes that hold a line's last stressed syllable were still printed more, age held.
- **The reproduction** comes near the maintainer's (+0.356 on 122 tunes, against his +0.376 on 119). The small difference is the year read after the names, and every alternative name kept.
- **Each confound took some of the effect, as predicted:**
  - fermatas from +0.356 to +0.294;
  - incipit matching to +0.215, which also adds 29 tunes, EIN FESTE BURG among them, now at 847 printings rather than 11;
  - style alone takes nothing (+0.372).
- **My prediction for E** was about +0.2, between weakened and holds. It came out at +0.229, inside the "holds" line.

**Read after, deciding nothing.** By style: English hymn +0.244 (81 tunes, p .03); chorale +0.075 (53, p .6); American gospel +0.112 (13); psalm tune 4 tunes, not read. The effect lives mostly in the English hymns. Within chorales, where fermatas now count as holds, it is near nothing. All signs are positive, but only one style has the numbers to say anything.

**What is still not done.** One corpus, about 150 tunes. Within styles the chorales show nothing, so the hold may be a property of how English hymns that lasted were written, not of hymns in general. A larger corpus (research vectors) decides. Printings are Hymnary's, mostly American hymnals.
