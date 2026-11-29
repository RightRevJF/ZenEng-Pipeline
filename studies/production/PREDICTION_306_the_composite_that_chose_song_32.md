# 749.306: the pick by the composite that chose song 32's own searched lines (rule file, before code)

## Why
749.305b (tenth reading): the engine's rule 730 pick among builds inside Module 0.4's bands. Steps 0.424, leaps 0.134, gap-fill 0.44 inside; tessitura 0.368 (the design's low verses); 63 of 63. One build was within 0.05 of the least charge, so the pick was forced. By my eye it is of the third reading's kind: inside melody, a good falling third refrain line, and no better than V2 overall.

`HOW_SONG_32_WAS_MADE.md` section 3 says how the original's searched lines were chosen, and the design route has never done it: "The search built 500 tunes... 348 survived `evaluate`. The pick was the top of the composite: 0.25 realness; 0.15 each for spectral, CMP, fit and surprise; 0.10 memory horizon; a 0.05 constant." That scorer is the paper's (Modules 1 to 8, Window 46's melody model) and it is in this repository: `lib/carol/measures.py`, `lib/pop/pop_calibration.json`, `lib/pop/pop_ppm.pkl`; `songs/p32/melody_p32.py` lines 668 to 725 are the call. It made the songs that were rated in the nines. I told research vectors at 15:24 that Window 46's model "is not in this repository": wrong, the melody model is here; corrected in the thread.

## The form (under DESIGN_PAPER=1)
1. `lib/luthier/old_composite.py`: `melody_p32.evaluate`'s measured part, unchanged in its numbers, taken out of song 32's script so any design can call it: on the first verse and the first refrain (or chorus), spectral beta inside the calibration's p05 to p95, CMP, memory horizon, surprise and realness each at or over p05 (a build under any is dropped), then the composite with the weights above. The calibration tonic is the key's relative major, as that script read D minor in F.
2. The old search's deaths that the design route had and I switched off in 749.305 come back: no leap over a fifth and no tritone inside a line the design has not written.
3. The pick: among the living builds that pass the composite's gates and the most of Module 0.4's bands, the top of the composite. Rule 730's charge, and distinct and coherent, are printed and rank nothing.

## Marks (song 32's lyric and design, 1,000 builds, stock draw)
1. At least 50 builds pass the composite's five gates.
2. The pick is inside the steps, leaps and gap-fill bands.
3. Every design row honoured (63 of 63); unset byte for byte.
4. A reading: the pick beside the tenth, the third and the original's own lines, said plainly.

## First runs, and 749.306b before its code
Eleventh reading (1,000 builds): mark 1 **missed** (18 builds pass the composite's gates, because the old leap and tritone death drops 941 of the stock draw's 1,000); mark 2 met (steps 0.396, leaps 0.166, gap-fill 0.593; composite 0.850, beta 1.09); mark 3 met for the rows (63 of 63). Twelfth reading (4,000 builds, same form): 205 pass, 32 inside three bands; pick 0.855; steps 0.415, leaps 0.115, gap-fill 0.476; 63 of 63.

My reading: both are the best the design route has written, and both still carry faults the original's own maker removed by hand and then wrote down as rules. Verse 3 line 2 of the twelfth is D D E D D E; verse 1 line 4 of the eleventh is G A A G G A A.

**749.306b: the rest of the original's `evaluate` and the two rules its maker drew from the hand edits** (`HOW_SONG_32_WAS_MADE.md` section 3; `melody_p32.py` lines 668 to 700; `finalize_p32.py`). Each is a death, on lines the design has not written:
1. the line's peak on an unstressed syllable (`floor:reduced_peak`);
2. a line whose pitches stay within a tone (edit 1, rule c, the stricter reading);
3. in a refrain under a designed title, no walked line reaching within a step (2 semitones) of the title's top (edit 1, rule a);
4. the refrain's second line ending on the tonic ("the line before the refrain's midpoint stays open");
5. more than three lines whose last stressed syllable is off the beat (`final-stress-offbeat`).
The pick stays the top of the composite inside the most bands.
Marks (4,000 builds): at least 10 builds pass everything; the pick inside the three bands; 63 of 63; unset byte for byte; my reading.

## 749.306b's first run, and 749.306c before its code
4,000 and then 1,000 builds: **no build passes** (mark 1 missed). Of 1,000: 900 die at the leap and tritone death, 90 of the remaining 100 at "the peak on an unstressed syllable", 10 at "a line that stays within a tone". The stock draw does not know these rules, and with twenty free lines a build nearly always breaks one somewhere.

The original's generator did not waste builds this way: its `fill` took `maxleap` and wrote inside it. **749.306c:** the per-line deaths (no leap over a fifth, no tritone, the peak not on an unstressed syllable, not within a tone) are applied where a line is drawn: a drawn line that breaks one is drawn again (up to 200 times), under spec key `line_deaths`, set only on the paper's route. The gates on the finished build stay as they are. Marks as 749.306b's.
