# engine_gap16: result (no outcome read). The gap has not narrowed; five gaps can be gated now; the combined gate missed its margin

**What ran.** The committed engine on main (lib unchanged since run 15), 1,500 fresh builds each for eight spent or seen 4/4 songs at seeds 2600 + song, 150 survivors a song: 8,400 sections against 14,747 real 4/4 Hooktheory clips, first 8 bars. Code run.py, every number in result.json.

| Check (written first) | Came out | Verdict |
|---|---|---|
| P1 the engine is still told from real songs, AUC at least 0.90 (a replication) | 0.983 (run 15 0.984; step 1 on other seeds 0.983) | true |
| P2 at least 4 of run 13's six gaps still open by half (a replication) | 6 of 6, at run 13's sizes to the second digit | true: **no narrowing** |
| P3 each gap sorted by a gate trial | see the table below | sorted |
| P4 the combined gate (repeats in the real range AND rhythm repeating more than pitch) beats the plain repeats gate by at least 0.2 log-odds | +0.67 against +0.52: **+0.16**; it keeps 23% of builds (8 of 8 songs above 5%) | **false** (narrowly) |
| P5 the chant gate raises realness by at least 0.2 | +0.01 (the gate keeps 89%: the engine's chant score sits only a little under real) | **false** |

**The rule trials (tweak A).** For each gap, keep only the builds on the real side of the real 75th (or 25th) percentile, then read realness (log-odds of "real", from a model trained without that song) and how far the other gaps move (a share of each gap closed).

| Gate | Builds kept (median) | Realness gain | Sorted as | What else moves |
|---|---|---|---|---|
| rhythm repeating more than pitch (inf_nr_rmp above 0.04) | 32% | **+0.63** | a gate can fix now | commonest pitch closes 47%, its own gap 61%, phrase range 22%, repeats 16% |
| repeated notes (at or below 0.344) | 36% | +0.52 | a gate can fix now | commonest pitch 32%, phrase range 21%, rhythm over pitch 16% |
| commonest pitch (at or below 0.422) | 35% | +0.52 | a gate can fix now | chant 47%, rhythm over pitch 41%, phrase range 25% |
| phrase range (at least 6.5 semitones) | 34% | +0.50 | a gate can fix now | chant 53%, commonest pitch 36%, rhythm over pitch 25% |
| note lengths (5 or fewer) | 39% | +0.39 | a gate can fix now | rhythm figures again 21%, rhythm over pitch 18% |
| rhythm figures heard before | 57% | +0.11 | only the generator | little |
| repeats on an even pulse (rp_ioi_same) | 43% | +0.18 | only the generator | little |
| chant | 89% | +0.01 | only the generator | nothing |
| notes a phrase (at least 9.25) | 42% | 0.00 | only the generator | nothing: phrases are made where lyric lines become phrases |

**Building blocks (4/4, tweak C).** Real bars lean on the plain grid, the engine almost never: straight eighths 4.6% of real bars against 0.1% of the engine's; a whole note 3.8% against 1.3%; four quarters 3.2% against 0.9%; two halves 2.1% against 0.2%. Unchanged from run 15.

**What it says.** The engine has not changed since run 15, and on fresh seeds every gap is where it was. The new reading is that a gate on **rhythm repeating more than pitch** is the strongest single gate yet (+0.63 log-odds), and it pulls the commonest-pitch gap half shut as a side effect. Requiring both that and the repeats gate gains a little more (+0.67), not the +0.72 predicted. The chant score does not separate the engine from real songs enough to gate on (real +0.05, engine +0.03).

**What it cannot say.** Realness is "sounds like a typical hit", and run 13 found that this goes the wrong way with covers. The trials say what a gate would do to the builds, not that it would make better songs. Eight songs only.
