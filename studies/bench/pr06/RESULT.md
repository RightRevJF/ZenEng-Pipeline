# PR06 through the bench: sees its own damage and ignores its control; B3 points the predicted way but is below power and not killed; B1 out, B4 fails (result; judging research, 11 Dec 2026)

**Mantra: engine checked** (27.22 fix 110; Window 90; PR06's page; the maintainer's reader `studies/information/PR06/fl.py`, blob e82231c8, read unchanged); **goal** (know from the notes alone that the music works: a section law must see its damage, ignore its control and survive its own kill rule on real listeners); **mathematics first** (rule `PREDICTION.md` and BENCH.md's second amendment at e9ed77e5; code `pr06.py`, `pr06_t60.py` and `bench2.py` with the pin 803a4bb6 at f8a16ce6; both pushed before any probe, side, rating or mark was joined; one run at each τ: `result.json` here and in `../pr06_t60/`).

## Predicted and came out (τ = 20 s, δ = 1 of record; τ = 60 s reported)

| check | predicted | τ 20 s (of record) | τ 60 s (reported) | verdict by the rule |
|---|---|---|---|---|
| **B2: P06_refrain_low (counted)** | 6 of 6; control 0 of 7 | **6 of 6 songs tell** (p .016 against .025, power 0.26); every copy costs 2.7 to 5.6 semitones more; **control 0 of 7 moved** | 6 of 6; 0 of 7 | **passes** (as the maintainer's first reading) |
| **B3: arousal at a refrain's first two bars against its FL (counted)** | below power; positive, small | **+0.074 sd per sd** (SE 0.056, one-sided p .095); **power 0.10**; 550 rows, 85 songs; raters +0.070, +0.037, +0.004, −0.038 (3 of 4 positive) | **+0.103** (SE 0.055, p .033); raters 3 of 4 positive | **below power (a reading)** |
| **The page's kill rule** (B3 at or below zero at both τ) | not killed | positive | positive | **not killed** |
| B1, all 11 / the writer's 6 / the session's 3 | out; 3 or fewer of 6 | **3 of 11** (9 readable, 2 ties) / **1 of 6** / 1 of 3 | 4 of 11 / 2 of 6 / 1 of 3 | **out** |
| B4, the rated seven | fails | costs: 52 0.52, 54 0, 55 0.73, 70 **16.06**, 76 0, V3 0.21, original 0; 6 of 12 relations | the same pattern | **fails** (songs 52 and 55 cost more than V3 and 76) |

**The page's controls on B3** (loudness and place in the song, read in `../pr06_cocopops/`, reported only): τ 20 s +0.088 (p .056), τ 60 s +0.113 (p .020). Controlling for them strengthens the slope a little; it does not come from refrains simply being louder or later.

## Songwriting's warned cases, by name (the maintainer's ruling of 10:35)

- **Song 51 (pair 17):** at the place, both sides cost 0 at τ 20 (a tie, counted against); right at τ 60 (0.79 against 0.62). The maintainer's whole-song mean read it wrong; the songwriting session explained why (a chant parks the stressed median high). Not a fair test of height either way.
- **Song 43 (pairs 20 and 21):** not ties at the place. Pair 20 wrong (0.74 against 2.27), pair 21 right (5.89 against 2.27). The near-uniform shift does cancel in FL; what differs is which refrain the place catches.
- **Song 29 (pairs 1 and 2):** both wrong at the place (1.58 and 0.05 against 2.32). They count in B1 by BENCH.md's rule; as the page says, fix 110 was built from song 29, so they could not have verified it anyway.

## In plain words

Lower a middle chorus by a minor third and PR06's cost rises on every song that has one. Move the whole song up a tone and nothing moves. On real listeners (CoCoPops, 85 songs), arousal at the start of a chorus goes up the higher that chorus stands above what the song had set: about a tenth of a standard deviation per standard deviation of lift, 3 of 4 raters agreeing, stronger at the longer memory (60 s). But the rows are few, so the bench cannot count it (power 0.10 against its 0.2 floor). It is a lead in the predicted direction, and the page's kill rule does not fire. At P1's places it reads the writer's choices no better than chance, and it cannot order our rated songs: song 76 has no chorus, and two nines carry a small let-down.

## What it cannot say

B2 at home was seen before this file (the maintainer's run); the bench reproduced it exactly. B3 is a slope on 550 bars at chorus starts, below the power the bench counts, so it is neither a pass nor a fail. The p of .033 at τ 60 is not a result: alpha is .025 and that τ is reported only. B1's places are mostly lines, and a section law reads them only through the refrain they fall in. Height only: the page's energy channel, and laws 3 and 4, are not read.
