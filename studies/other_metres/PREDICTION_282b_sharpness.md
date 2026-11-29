# 749.282b: how sharply a line sung again follows its own words (rule file, before code)

First reading of 749.282 on lyrics 76 and 77 (lyric 70 still running; the full result goes in `RESULT_282_again_own.md`): V 0.719 and 0.573, verse 2 equal bars 1/16 and 0/16, but on lyric 76 the stressed syllables on a beat in later verses fell from 0.855 to 0.735 (mark 4 missed), and the derived judge's beat-order test (J3) passed 7.8 builds in 100 where the package passed 90.8; its pool fell from 65 to 8. Drawing in proportion to e^F is too loose: the later verses stop keeping the bar's order.

## The form

LUTHIER_AGAIN_OWN=k draws the placement in proportion to e^(k x (F - top)). k = 1 is 749.282 as run. Arms: k = 2, 4, 8, on lyrics 70, 76, 77, each on its package.

## Marks (fixed now), read per k

1. Written; pool at least 30.
2. V >= 0.35.
3. Verse 2's equal bars at most half.
4. Later-verse stressed syllables on a beat not below the package's (0.774, 0.855, 0.49).
5. J3 passes at least half as often as on the package.

The smallest k that meets all five on all three lyrics is the one carried forward. If none does, that is the result and the form is rethought.
