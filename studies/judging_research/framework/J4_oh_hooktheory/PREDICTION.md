# J4-oh: the order and chord measures on the 20 Hooktheory songs' damage (rule file, judging research, 10 Dec 2026)

Written and pushed before any of these measures is read on any Hooktheory record, original or copy. The maintainer, 9 Dec 18:46: "`oh_measures.py`
on the 300 Hooktheory pairs (DOWNBEAT_FIT, HELD_FIT, LINE_END_HOLD where a hold is readable, REFRAIN_CLIMB; CADENCE only after it is rewritten as
motion into home). This is test 2 for the first thing that has passed anything, so it goes first." The engine's gates wait on it (fix 971).

**What this window knows before the run.** The songwriting session's floor on our seven songs (`order_harmony/RESULT.md`, `RESULT_cadence.md`,
`RESULT_parts_cadence.md`): DOWNBEAT_FIT 0.85, HELD_FIT 0.88, LINE_END_HOLD 0.89, OH_COMPOSITE 0.87 pass; CADENCE (old) 0.23 out; CADENCE_ARRIVAL
0.71 and CADENCE_IN 0.73 unsettled. J4's 45 measures on these same 300 pairs (all out; harmony 0 of 108). The 20 records' form (from J4): each clip a
section named "Clip n" of kind "section", per-clip key (tonic and scale), no words, no parts. No measure in this file has been read on them.

## The pairs

T1's copies of the 20 real songs (`real20.json`; records by `J4_degradation/hooktheory_to_record.py` from Hooktheory.json.gz, sha256 917b7cd5...e0c;
copies by `studies/framework/run_t1.py` on `luthier-v8-stage1`, seeded, outside the repository): every copy the manifest lists as made, clean or partly,
300 in all, kinds k1, k2, k3, k5, k6, k9a, k9b, k12, k13 at strengths 1 and 2. Rebuilt this pass from the same sources and seeds (the in-repo copies of
our songs came out byte for byte; the manifest differed only in a path prefix and was restored).

## The measures (the code read as is)

`studies/framework/order_harmony/oh_measures.py`, git blob cf55fd62 (the same on `main` and `luthier-v8-stage1` at b9b91b75), imported read-only from the
worktree of `luthier-v8-stage1`; `run.py` refuses to run if the file's blob differs. Each record is read with `oh_measures.Rec(record, key, turns)`
and the measure functions, exactly as `oh_measures.measure` does. **Key:** the record's key gives no mode, so the key of each bar is taken from the
record's per-clip `keys`: the clip's tonic, minor when the scale's third step is a minor third (intervals start 2, 1), else major; passed as the
first clip's key and a turn at the first bar of each later clip (in the copy's own section order). This matters only to the two cadence measures.

## Counted tests (K = 6, alpha = .05/6 = .00833)

| Measure | Scope on these pairs (kinds made on Hooktheory) | Direction |
|---|---|---|
| DOWNBEAT_FIT | k1, k5, k6, k9a, k9b, k12, k13 (the songwriting session's scope less k10, not made here) | higher in the song |
| HELD_FIT | the same | higher |
| LINE_END_HOLD | k5 (k10 not made); lines as the record cuts them, at rests of a beat or more | higher |
| CADENCE_ARRIVAL | k1, k6, k9a, k9b (its declared scope) | higher |
| CADENCE_IN | k1, k6, k9a, k9b | higher |
| OH_COMPOSITE | all nine kinds made; the mean of the measures the record has, as `measure()` computes it (here DOWNBEAT_FIT, HELD_FIT, the old CADENCE, LINE_END_HOLD; the old CADENCE stays in because the composite that passed at home had it) | higher |

**Not counted, and why:** REFRAIN_CLIMB cannot be read: these records name no refrain or verse (every clip is kind "section"), so it is undefined on
every record; it is reported as unreadable. STRESS_BEAT, TOP_ON_STRESS, RETURN_KEPT need words; PART_CELLS, PART_MOTION and SUPPORT need parts; none
exist here. The old CADENCE is read and reported, not counted (out at home, backwards by design).

## The verdict rule (J4's, unchanged but for K)

A pair reads right when the song reads strictly above its copy (beyond 1e-12); **a tie reads wrong**. A pair where the measure is undefined on either
record is left out and counted in the result. A song **tells** when more than half its in-scope pairs read right; N = songs with a defined in-scope
pair. The counted test is a one-sided exact binomial on the songs that tell, against 0.5, at alpha .00833. Power: exact binomial at alpha against a
true telling rate of 0.8, from the realised N; counted only at 0.2 or more (N = 20 gives 0.63).
- **Passes the floor (test 2, away from home):** counted, p below alpha, and the pooled share of in-scope pairs read right 0.75 or more.
- **Out:** pooled share below 0.60, or half or fewer of the songs tell.
- **Unsettled:** neither.
Also reported, not verdicts: share by kind and strength; ties; the songwriting session's own pairs test (one-sided binomial on pairs at .005) for
comparison with its floor; each measure's readings on the 20 originals (how often a hold, an arrival, a fit is there to be damaged).

## Predictions

- DOWNBEAT_FIT passes, about 0.80; strongest on k6 and k9b; k9a weaker where the tonic already holds the downbeat note; k5 and k12 weakest (even
  rhythm and a flattened line move few downbeat notes off chord tones).
- HELD_FIT passes, about 0.80, the same shape.
- LINE_END_HOLD passes, 0.90 or more: even rhythm takes away every line-end hold.
- CADENCE_ARRIVAL and CADENCE_IN unsettled, about 0.65: k9a near 1.0 where a song has arrivals, but Hooktheory clips are short and many lines may
  close with no arrival, so many pairs tie at 0.
- OH_COMPOSITE unsettled or a narrow pass, about 0.75: the old CADENCE pulls against it on k9a.

## What a pass can and cannot say

A pass is test 2 of the plan's three for the floor: the measure sees damage on songs it was not built on. It ranks nothing (Window 90): these
measures already fail test 3 on our six rated songs (`order_harmony/PREDICTION.md`). Hooktheory transcriptions are seen songs from a site's users,
short clips, chords a beat; a pass is a floor reading on 20 songs, not a general law. Run once; if the code does not do what this file says, the first
run stays of record and both are reported.
