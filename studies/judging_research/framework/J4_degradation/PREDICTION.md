# J4: can each measure tell a song from its own damage? (rule file, judging research, 9 Dec 2026)

Written and pushed before any measure is read on a damaged copy. Before this file, one smoke test read J1's measures on song 52's
undamaged record (its values are already in J1's `result.json`); no damaged copy has been read by any measure of this window.
The maintainer's first look (9 Dec 14:22: the composite, read on every verse with its refrain, puts the original Gardener above its
copy in 11 of 14 voice kinds) is known to this window and is one song under no rule file; it is checked here, not relied on.

## The pairs

T1's set (`studies/framework/degraded/MANIFEST.json` on `luthier-v8-stage1` at 53675c82; tool `degrade.py`, writer `run_t1.py`): every copy
that was made (clean or partly; 497 of 810), each paired with its own song. 27 songs: our seven (52, 54, 55, 70, 76, the Gardener V3 and the
Gardener original, from the manifest's `source`) and the 20 real Hooktheory songs of `real20.json` (records by `hooktheory_to_record.py`,
copies by `run_t1.py`, both outside the repository; the in-repo copies were rebuilt byte for byte as a check). The Gardener records are read
with the calibration tonic 5 (D minor as F), as J1 to J3 read them; every other record with its own key.

## The measures (45), each with the direction a song should read against its damage, and what it reads

Voice only (melody, sections, lines, tonic):
- J1's columns (`J1_known_answers/run.py`, `read_row`): composite native (+) and every section (+), the share of section pairs dropped by a gate (−);
  the six terms spectral, CMP, memory, surprise, realness, fit, native and every section (+ each, 12); Module 0.4's four bands, distance outside (− each, 4);
  bands inside (+); sections inside all four (+); self-consistency whole (+) and section mean (+); the six engine-gap distances and their mean (− each, 7).
- J2's (`J2_whole_song/measures_j2.py`, on the voice): register contrast (+), density contrast (+), return (+), exact bar copying (−), spectral native and
  whole (+), memory native and whole (+) (8).
- J3's voice register change (+).
- `lib/luthier/whole_song.py` (`read`, the maintainer's one call, on the record's voice in the print-chain form): the composite on each verse with the
  refrain after it, a dropped pair counted 0, the mean over pairs (+; the maintainer's 14:22 reading); cells heard before (+; Window 108: the engine
  repeats too little); distinct line shapes over lines (−).

Voice and parts (J3, `J3_parts/measures_j3.py`; Hooktheory has no parts, so ours only): parts off the voice's rhythm (+), instruments entering and leaving
(+), the band's register change (+).

Likeness readings (distance from a corpus's typical values): the composite and its spectral, CMP and realness terms, the bands, the engine-gap distances.
Mechanism readings (a stated property of the song's shape): fit (lift and contour), memory, surprise, contrasts, return, sameness, the parts' measures.
Both kinds are reported apart (the maintainer, 14:58).

## Which pairs judge which measure (its scope, fixed by what the measure reads)

- Voice measures: kinds k1, k2, k5, k6, k7, k10, k12, k13 at both strengths; k3, k4 and k11 only where the manifest marks the pair known by design
  (song 32's k3 and k11, song 70's k11; the test-songs window's point 3). No voice measure reads chord symbols or the parts, so k8 and k9 are out of its scope.
- Parts off the voice's rhythm: k8a, k8b, and the voice-rhythm kinds k1, k5, k10. Instruments entering and leaving; the band's register change: k8a, k8b.
- No measure held reads chord symbols. k9a and k9b judge no measure; every measure is read on them and reported as a reading, which is the framework's
  harmony gap stated as a number.
- Every other pair (k3, k4, k11 not known; kinds outside a measure's scope) is reported as a reading and counted nowhere.

## The counted test and the verdicts

A pair reads right when the song reads on the declared side of its copy (difference beyond 1e-12). A tie reads wrong: a measure that reads a song and
its damage alike cannot tell them. A pair where the measure is undefined on either record is left out and counted in the result.

For each measure: a song **tells** when more than half its in-scope pairs read right. N = songs with at least one defined in-scope pair.
**K = 45, alpha = .05/45 = .00111**, fixed now for every measure. The counted test is a one-sided exact binomial on the songs that tell, against 0.5.
Power (exact binomial at alpha against a true telling rate of 0.8; run 15's SE rule is for corpus correlations, not this design) is computed from the
realised N; a measure is counted only at power 0.2 or more (N of 20 or more gives 0.21; 27 gives 0.54; our seven alone give 0).

Verdicts, per measure, over its in-scope pairs from all 27 songs:
- **Passes the floor:** counted, the binomial p below alpha, and the pooled share of in-scope pairs read right 0.75 or more.
- **Out:** the pooled share below 0.60, or half or fewer of the songs tell. This is the plan's floor ("a measure that cannot tell a song from its own damage
  is out"); it is a declaration, not a significance test, and applies at any N, including the parts' measures on our seven.
- **Weak:** neither.
Also reported, not verdicts: the share by kind and strength; ours and Hooktheory's apart (the maintainer, 15:24, point 5); k6 apart, because a random
walk may make a tune more original and a measure that rewards originality could prefer the damage (point 6); which kinds each measure is blind to
(share 0.5 or less on that kind).

## What I predict

Most voice measures read the whole song without order (bands, self-consistency, the gaps, register and density contrast read the spread, not the
sequence), so they will tie on k2 (sections shuffled) and largely on k1 (lines shuffled): k1 and k2 are where most measures go blind. k6 (random pitch)
and k12 (lines flattened) will be read by most measures, but not always in the right direction (k6 may raise surprise and spread). Of the 45, I expect at
most a handful to pass the floor (the composite read on every section and the maintainer's verse-and-refrain composite are the likeliest), most voice
measures to be weak, and the bands and engine-gap distances to be out. Passing the floor proves no ranking: it is the floor (Window 90: such measures
"detect abnormal output and rank nothing"; the test-songs window's point 1).

## What this cannot say

T1's pairs are known answers by construction, and only for damage; a pass says a measure sees broken music, not that it orders good songs (J1 is that
test, and every measure failed it). Hooktheory's 20 carry no words, stresses, parts or section names, so the voice kinds that need them, and every parts
measure, rest on our seven alone. Copies made partly are kept; the manifest names what each left undone.

## Run

`python3 run.py` once, after this file, `run.py` and the measure files it imports are committed, unmodified and pushed (the guard refuses otherwise,
before any record is read). Its first output is the run of record. If the code does not do what this file says, the first run is kept, a committed file
names the run of record, the code is fixed to the rule and rerun, and both are reported.
