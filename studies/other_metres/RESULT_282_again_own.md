# 749.282, .282b, .282c results: a line sung again takes a rhythm of its own

Rule files: `PREDICTION_282_again_own.md`, `PREDICTION_282b_sharpness.md`, `PREDICTION_282c_bar_order.md` (each committed before its code). Reader: `read_282_again_own.py`. Seen lyrics 70 (3/4), 76, 77 (6/8), each on its recorded package.

| Arm | Lyric | V | Verse 2 equal bars | Later-verse stressed on a beat | J3 in 100 | Pool |
|---|---|---|---|---|---|---|
| package | 70 | 0.131 | 16/16 | 0.774 | (not judged) | 639 |
| package | 76 | 0.083 | 14/16 | 0.855 | 90.8 | 65 |
| package | 77 | 0.181 | 15/16 | 0.490 | 95.4 | 72 |
| 282, k=1 | 70 | 0.413 | 2/16 | 0.871 | | 675 |
| 282, k=1 | 76 | 0.719 | 1/16 | 0.735 | 7.8 | 8 |
| 282, k=1 | 77 | 0.573 | 0/16 | 0.667 | 79.5 | 81 |
| 282b, k=2 | 70 | 0.406 | 1/16 | 0.871 | | 627 |
| 282b, k=2 | 76 | 0.656 | 2/16 | 0.880 | 1.1 | 3 |
| 282b, k=2 | 77 | 0.587 | 1/16 | 0.824 | 73.8 | 78 |
| 282b, k=4 | 70 | 0.326 | 2/16 | 0.903 | | 636 |
| 282b, k=4 | 76 | 0.598 | 0/16 | 0.915 | 0.0 | 0 |
| 282b, k=4 | 77 | 0.560 | 0/16 | 0.882 | 74.2 | 77 |
| 282b, k=8 | 76 | 0.537 | 0/16 | 0.949 | 0.0 | 0 |
| 282b, k=8 | 77 | 0.493 | 2/16 | 0.882 | 76.5 | 86 |
| 282c, k=2 | 76 | 0.711 | 0/16 | 0.803 | 92.9 | 87 |
| 282c, k=2 | 77 | 0.547 | 2/16 | 0.745 | 96.2 | 77 |
| 282c, k=4 | 76 | 0.573 | 1/16 | 0.769 | 95.6 | 89 |
| 282c, k=4 | 77 | 0.533 | 0/16 | 0.824 | 91.3 | 80 |
| 282c, k=8 (not in the rule file) | 76 | 0.469 | 2/16 | 0.786 | 94.2 | 80 |
| 282c, k=8 (not in the rule file) | 77 | 0.453 | 2/16 | 0.824 | 91.9 | 79 |

Lyric 70's 282b k=8 and 282c arms were still running when this was written; they are added below when read. (Pool: the derived judge's where the package has it; the melody's survivors on lyric 70.)

## Against the marks

- **749.282 (k=1):** marks 1, 2, 3 met on all three. Mark 4 **missed** on lyric 76 (0.735 against 0.855). Mark 5 (unset byte-equal): met.
- **749.282b:** on lyric 76 the pool is 3, 0, 0 and J3 near nothing at every k: marks 1 and 5 **missed**. No k carried forward from this form alone. On lyric 70 at k=4, V 0.326: mark 2 **missed**.
- **749.282c (the bar's order kept inside the line):** J3 and the pools are back (pools 77 to 89, above the package's). V 0.53 to 0.71 on the 6/8 lyrics. Mark 4 **missed** on lyric 76 at both k (0.803 and 0.769 against 0.855); met on lyric 77 by a wide margin (0.745 and 0.824 against 0.490). Over the two lyrics together, later-verse stressed syllables on a beat: package 125/168, k=2 132/168, k=4 132/168.

By the rule as written no k meets all five on all three, because of mark 4 on lyric 76. That is the result.

## What I take from it (the maintainer's decision, said as one)

The form does what it was made for: on the 6/8 lyrics V goes from 0.08 to 0.18 up to 0.53 to 0.71, the nines' range; verse 2 is no longer verse 1; the judge's pool does not fall. On lyric 76 it gives up six to nine points of later-verse stress fit, from a package figure that was high because verse 1's rhythm happened to suit; on lyric 77 it gains 25 to 33 points. The measure that decides is the outside raters', so lyrics 76 and 70 go to them again on package plus `LUTHIER_AGAIN_OWN=4` (the 282c code), the same words as the songs they marked 6.4 and 6.6. Nothing is made a default.

Unset byte check after the code: songs 54, 55, 52 and lyric 53 equal; every room file is this engine's.

## Lyric 70's last arms (read after the above)

| Arm | V | Verse 2 equal bars | Later-verse stressed on a beat | Pool |
|---|---|---|---|---|
| 282b, k=8 | 0.333 | 1/16 | 0.968 | 638 |
| 282c, k=2 | 0.341 | 1/16 | 0.871 | 642 |
| 282c, k=4 | 0.326 | 2/16 | 0.903 | 636 |

Mark 2 (V >= 0.35) is **missed** on lyric 70 at 282c k=2 and k=4, by 0.01 and 0.02. Marks 1, 3, 4 met there. Lyric 70 has two verses and four choruses of returning words, which the form leaves alone, so its V has less room to rise. The decision above stands: k=4 goes to the raters on both lyrics.
