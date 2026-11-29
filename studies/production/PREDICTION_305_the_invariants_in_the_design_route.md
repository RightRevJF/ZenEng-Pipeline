# 749.305: the paper's invariants back in the design route (rule file, before code)

## What I found, and it is my fault
The paper says how a melody moves, and says it twice. Module 0.4 (v30, Window 51): in every corpus and culture measured, steps are 0.394 to 0.578 of intervals, leaps 0.087 to 0.195, a leap is filled by reversal 0.43 to 0.73 of the time, tessitura is 0.44 to 0.58 of the range, "and a melody outside them is outside melody, not outside a genre". And the Luthier chapter ("The engine's own theory of movement, tested", build 944) struck items 5 and 6 of Part XII's checklist ("verse mostly stepwise", "chorus a leap of a fourth or fifth") as rules of movement, because kept songs move the same way in verse and chorus: "what stands is older and firmer: Module 0.4's invariants... That is the theory the engine now moves by."

The engine's own judge reads these (`luthier_judge6.py`: steps of 1 or 2 semitones, leaps of 5 or more). The design route does not call it. Read the same way, song 32's readings:

| reading | steps | repeats | thirds | leaps |
|---|---|---|---|---|
| the paper's band | 0.394 to 0.578 | (kept middle 0.31) | | 0.087 to 0.195 |
| first (before any of my line-writing) | 0.433 | 0.281 | 0.157 | 0.129 |
| third (the writer's "V2") | 0.336 | 0.300 | 0.212 | 0.152 |
| fifth (my directed line, 749.301, .302) | 0.631 | 0.226 | 0.134 | **0.009** |
| sixth (749.303) | 0.613 | 0.263 | 0.106 | **0.018** |
| seventh (749.304) | 0.645 | 0.189 | 0.147 | **0.018** |
| eighth (749.304b) | 0.714 | 0.175 | 0.074 | **0.037** |

Everything I built from 749.301 on is outside melody by the paper's own invariants: too many steps, almost no leaps. The readings before it were inside or near. 749.303 then enforced two checklist items the paper had already struck. That is what broke, and it is why the later readings look like scales.

## The form (under DESIGN_PAPER=1, replacing 749.303's checklist as a ranking)
1. **The gate is Module 0.4's:** a build lives only if, over its sung notes, steps are 0.394 to 0.578, leaps 0.087 to 0.195, leaps filled by reversal 0.43 to 0.73 (a move of 5 semitones or more followed by a move the other way), and tessitura 0.44 to 0.58 (the median pitch's place in the range). If no build passes all four, the builds passing the most are kept and the record says which band failed.
2. **Struck:** "verse mostly by step" and "each refrain leaps a fourth or fifth" rank nothing. The items of Part XII that the Luthier chapter left standing and that the design names are read: the highest pitch at the design's summit.
3. **The line-writer:** the directed line (749.301 and after) is off on this route (`DESIGN_DIRECTED=0`): lines are drawn by the engine's stock draw, which was built on the kept middle. The design's pins, seed, shapes, silences and summit are honoured as before. The figure and the seeded fall (749.304, .304b) are off.
4. **The pick among the living:** judging research's reading, as in 749.303 form 7 (the most distinct build that is at or above the pool's median for coherence).

## Marks (song 32's lyric and design, 1,000 builds)
1. At least 50 builds pass all four bands.
2. The pick is inside all four bands.
3. Every design row is honoured (63 of 63).
4. The pick's coherence is at or above its pool's median.
5. Unset byte for byte.
6. A reading, not a mark: the pick beside the third reading and the original's own shares (the original's fifteen designed lines read steps 0.51, repeats 0.16, thirds 0.25, leaps 0.085).

## First run (ninth reading), and 749.305b before its code
Marks on the form above: 1 **missed** (no build passes all four: tessitura is 0.37 on every build, fixed by the design's own low verses; 153 pass the other three); 2 missed for the same reason (the pick: steps 0.442, leaps 0.12, gap-fill 0.45 inside; tessitura 0.368); 3 met (63 of 63); 4 met (0.73 against 0.672); 5 pending the byte check.

Form 4 was wrong against the paper, and again it is something I added: "the most distinct build". The paper says the opposite twice. Rule 730: "the pick: the least charge on the kept quartiles of the metre, then nearest the medians". Module 0.4 amended (v50): "typical, not minimal... the popular tunes sit at the genre's median". Taking the build furthest from the pool picks the oddest tune, and the ninth reading reads that way: inside the bands and wandering.

**749.305b:** among the builds passing the most bands, the pick is the engine's own: the least charge (within 0.05 of the least), then the nearest to the kept medians. Distinct and coherent are printed for the pick and rank nothing.
Marks: the pick inside the steps, leaps and gap-fill bands; 63 of 63; unset byte for byte; and my reading of it beside the ninth and the third.
