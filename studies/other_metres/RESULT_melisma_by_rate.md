# The melisma share against the syllable rate: the result

28 November 2026, 14:19 ET. Rule: PREDICTION_melisma_by_rate.md (77fd168), before the code. Every figure from `RESULT_melisma_by_rate.json`, written by `count_melisma_by_rate.py`.

**Sound:** 198 songs read (150 needed). Their share quartiles are 3.7, 8.4, 16.4 against 848's 3.8, 8.6, 16.2: inside 0.5, so it is the same figure.

**Mark 1: met.** Share against syllables a second: Spearman -0.409 (p 2.3e-09). The line was -0.20.

**Mark 2, the thirds by syllable rate:**

| Syllables a second | Songs | Share: 25th | Median | 75th |
|---|---|---|---|---|
| 0.83 to 1.76 | 66 | 6.0 | 13.4 | 21.9 |
| 1.76 to 2.17 | 66 | 4.9 | 8.8 | 16.8 |
| 2.18 to 4.81 | 66 | 1.6 | 4.4 | 7.4 |

**Mark 3, beside:** against syllables a bar -0.337; against seconds a bar +0.13 (p 0.068). So it is the rate of the words, and somewhat their density, and hardly the tempo alone.

**What it says.** A song whose words come fast stretches few syllables: the fast third's 75th (7.4) is under the whole set's median (8.4). The engine draws 3.8, 8.6 or 16.2 whatever the words. Song 68 drew 16.2 on a lyric of 3.4 syllables a bar at bars of about a second, which is well inside the fast third: above that third's 75th by more than double.

**A caution.** The rate is measured on lines as sung, so a song with many second notes spends time on them and its syllables come slower: some of the correlation is made by the melismas themselves. For the engine's use that does not matter (the plan knows the lyric's syllables and the slots' seconds, which is the same measure), but it is not proof that fast words cause plain setting.

**Expectation:** near -0.3; it is -0.409. Met.
