# 749.279, a word the lexicon does not hold stops the planner where the title is read: the form and marks, before any code or run

28 November 2026, 20:45 ET. Song 76's attempt stopped before any build: KeyError 'luthier' in the pronunciation lookup (a void attempt; the lyric is still unseen and I have not opened it). Numbered by the songwriting session (20:21 ET).

**Read from the code:** the planner has a fallback for a word the lexicon does not hold (819: `syllables(line, flags)` reads it from its stem, or by its vowel groups with the first stressed, and flags it). The lyric's lines go through it. But seven places in `plan()` read the **title** and the lines again with the lexicon's own reader and no fallback (lines 125 to 134, 262, 263: finding which lines sing the title). A title holding an unknown word is read there before any line has taught the fallback that word, and the run stops.

**The form (no switch: it acts only where the planner stops today):** those seven readings go through the same fallback. A word the lexicon holds is read exactly as before; the flag for an unknown word is written once, as now.

**Marks:**
1. Unset: songs 54, 55, 52 and song 53's Essen arm byte for byte; room files. The eight seen 6/8 lyrics are not rerun for this (the stock arm of 749.278, run on the engine before this change, stands; if the change touched a known word the four byte checks would show it).
2. A seen lyric (song 61's words) with its title set to "The Luthier" plans and runs to the end under the 6/8 package, and its flags say how "luthier" was read.
Song 76 is not opened or run by me.

## What I expect
Both met.
