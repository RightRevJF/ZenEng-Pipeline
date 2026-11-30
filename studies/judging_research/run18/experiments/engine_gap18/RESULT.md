# engine_gap18: result (no outcome read). No gap narrowed (the engine has not changed); near misses are a new gap; the rhythm gate fell short this time

**What ran.** The committed metre engine (main 344ef437; metre_engine.py unchanged since run 15), 1,500 fresh builds each for eight spent or seen 4/4 songs at seeds 4600 + song, 150 survivors a song: 8,400 sections against 14,747 real 4/4 Hooktheory clips, first 8 bars. Code run.py; every number in result.json.

| Check (written first) | Came out | Verdict |
|---|---|---|
| P1 the engine is still told from real songs, AUC at least 0.90 (replication) | 0.986 (run 17 0.983) | true |
| P2 at least 4 of run 13's six gaps still open by half (replication) | 6 of 6, at run 13's sizes | true: **no narrowing** |
| P3 the gate on rhythm repeating more than pitch gains at least +0.5 log-odds (replication) | +0.42 (keeps 29%) | **false** (run 17: +0.68 on other seeds) |
| P4 near misses (nm_near) separate real from engine, AUC at most 0.35 (partly seen) | 0.307 (real 0.167, engine 0.259) | true |
| P5 a gate on near misses gains at least +0.3 log-odds | +0.29 (keeps 51%) | **false**, at the edge |

**The gap list beside run 17's** (real / engine run 17 / engine now): repeated notes 0.18 / 0.387 / 0.387; commonest pitch 0.34 / 0.455 / 0.455; rhythm 3-grams heard before 0.54 / 0.357 / 0.357; phrase range 9 / 5.67 / 5.75; notes a phrase 18 / 9.25 / 9.25; note lengths 4 / 6 / 6. The top 16 is run 17's, reordered. New this pass: near misses (real 0.167 of 4-note figures come back with one note nudged, engine 0.259) and LOCK (real +0.12, engine −0.02: hits lock their pitch order more tightly than their rhythm order; the engine locks both alike).

**Rule trials (tweak A).** Gate can fix now: commonest pitch (+0.70), repeated notes (+0.55), rhythm over pitch (+0.42), shuttling (+0.30). Only the generator: phrase range (+0.22 this time, under the 0.3 bar; run 17 +0.53), note lengths (+0.22; run 17 +0.42), rhythm figures again (+0.07), notes a phrase (−0.01), near misses (+0.29), LOCK (+0.22), the 1/f slope (+0.28), repeats on an even pulse, chant. Two items moved between bins on fresh seeds (phrase range and note lengths): the sorting is less stable than one pass suggests.

**Building blocks (4/4, tweak C).** Unchanged: straight eighths 4.6% of real bars against 0.1%; a whole note 3.8% against 1.5%; four quarters 3.2% against 1.1%; two halves 2.1% against 0.3%; off-beat eighths 1.3% against 0.3%.

**What it cannot say.** Realness is "sounds like a typical hit", which does not go with covers. Eight songs. Some of these builds were read by the imaginers' pilots.
