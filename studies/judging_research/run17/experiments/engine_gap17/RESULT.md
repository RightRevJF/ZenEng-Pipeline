# engine_gap17: result (no outcome read). No gap has narrowed; the pitch graph is a new gap a gate can fix; the rhythm gate is again the strongest

**What ran.** The committed engine on main 5867ab47 (lib unchanged since run 15), 1,500 fresh builds each for eight spent or seen 4/4 songs at seeds 3600 + song, 150 survivors a song: 8,400 sections against 14,747 real 4/4 Hooktheory clips, first 8 bars. Code run.py; every number in result.json.

| Check (written first) | Came out | Verdict |
|---|---|---|
| P1 the engine is still told from real songs, AUC at least 0.90 (replication) | 0.983 (run 16 0.983) | true |
| P2 at least 4 of run 13's six gaps still open by half (replication) | 6 of 6, at run 13's sizes | true: **no narrowing** |
| P3a the gate on rhythm repeating more than pitch gains at least +0.5 log-odds | +0.68 (keeps 33%) | true |
| P3b the same gate closes at least 40% of the commonest-pitch gap | 38% | **false** (narrowly) |
| P4 a gate on the pitch graph's shuttling (gr_recip at or below 0.78) gains at least +0.3 | +0.30 (keeps 55%) | true, at the edge |
| P5 gr_recip separates real from engine, AUC at most 0.40 (partly seen) | true (real 0.62, engine 0.75) | true |

**The gap list beside run 16's** (real / engine run 16 / engine now): repeated notes 0.18 / 0.385 / 0.387; commonest pitch 0.34 / 0.45 / 0.455; rhythm 3-grams heard before 0.54 / 0.36 / 0.36; phrase range 9 / 5.75 / 5.67; notes a phrase 18 / 9.25 / 9.25; note lengths 4 / 6 / 6; rhythm over pitch 0.125 / 0 / 0; pitch-class information 2.33 / 1.95 / 1.93; turns 0.56 / 0.70 / 0.71. The top 16 is run 16's, reordered. New this pass: the pitch graph (real 0.62 of moves shuttle back, engine 0.75) and the 1/f slope (real 0.94, engine 0.46: the engine's lines wiggle without travelling).

**Rule trials (tweak A).** Gate can fix now: rhythm over pitch (+0.68), commonest pitch (+0.65), phrase range (+0.53), repeated notes (+0.48), note lengths (+0.42), pitch-graph shuttling (+0.30; it also closes the phrase-range gap 29% and the commonest-pitch gap 21%). Only the generator: rhythm figures again (0.00), notes a phrase (+0.05; lyric lines), repeats on an even pulse (+0.05), chant (0.00), the 1/f slope (+0.27, under the 0.3 bar).

**Building blocks (4/4, tweak C).** Unchanged: straight eighths 4.6% of real bars against 0.1% of the engine's; a whole note 3.8% against 1.4%; four quarters 3.2% against 0.9%; two halves 2.1% against 0.2%.

**What it cannot say.** Realness is "sounds like a typical hit", which run 13 found does not go with covers. Eight songs. Some of these builds were read by the Geometer, so P4 and P5 are partly seen.
