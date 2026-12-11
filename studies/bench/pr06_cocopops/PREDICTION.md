# PR06 away from home: felt lift on the CoCoPops songs, a middle chorus lowered a minor third, and the whole song up a tone (rule file; judging research, 11 Dec 2026, 18:45 ET)

**Mantra: engine checked** (as `../pr06/PREDICTION.md`: 27.22 fix 110; Window 90; PR06's page; the maintainer's reader `studies/information/PR06/fl.py`); **goal** (know from the notes alone that the music works: a section law that sees its damage on our seven songs must see it on real songs it was not built on, or it is our engine's habit; the maintainer's order of 14:46, "PR06 away from home on CoCoPops (section labels; probe and control made in memory)"); **mathematics first** (the formula and kill rule are the page's; this file fixes the test before `run.py` or `pr06.py` has read any CoCoPops record, probe, control or rating by PR06).

## What this window knows before the run

No PR06 reading has been taken on any CoCoPops record. A structural check before this file (no FL, no cost, no rating): `cocopops_to_record.convert` takes 77 of CoCoPops' 100 rated songs (23 refused: the metre changes, or 12/8); `degrade.Rec` names their sections from the labels, and **72 of the 77 have two or more chorus sections**, so test songs' probe can act on 72 (5 have none or one).

## The rows

- **Originals:** each rated CoCoPops song (`*.varms.hum`, the clone outside the repository, CC BY-NC 4.0) converted in memory by test songs' `cocopops_to_record.convert` (blob fc8b4c50), unchanged. The converted records carry no tempo, and fl.py would read them at 90 a minute: **each record is given `qbpm` = 60 / the song's own seconds per quarter** (the median over consecutive time-stamped bars, J6's parse of the same file, `pr06._sec_per_quarter`), set on the original before the probe and control are copied from it, so all three are read at the song's tempo.
- **Break: test songs' own `probes.p06_refrain_low`** (blob 6e9cbe65, read-only, at the pin 803a4bb6) on `degrade.Rec(record, key, turns)`: the middle chorus (chorus ⌊n/2⌋+1 of n) has every sung note lowered three semitones; checked with `probes.check` (voice rhythm and words unchanged), as test songs make it at home.
- **Control: test songs' own `probes.p_transpose`** with k = 2 (P02_ctrl_transpose: voice, parts, chords and key up a whole tone).
- **The reading: the maintainer's fl.py** (blob e82231c8) unchanged, `felt(record, None, None, τ)` and `cost(F, δ = 1)`, exactly as `../pr06/PREDICTION.md` says.

## Counted test (K = 1, alpha = .05), τ = 20 s of record

**The probe away from home**, by the floor rule every check away from home has met (J4-cc, PR03 away): a pair is **right** when the copy's cost exceeds the song's by more than 1e-12; **a tie counts against**; one pair a song, so a song tells when its pair is right. One-sided exact binomial on songs that tell against 0.5; power by the exact binomial against a true telling rate of 0.8 at the realised N, counted only at 0.2 or more.
- **Passes the floor:** counted, p below .05, share right 0.75 or more, and the control rule met.
- **Out:** share below 0.60, or half or fewer of the songs tell, or the control rule broken.
- **Unsettled:** neither.

**The control rule** (BENCH.md's amendment): a control pair differs when the song's cost moves by more than **0.01 semitone**; more than a quarter of the controls read differing puts PR06 **out** away from home. The largest move of any section's FL is reported.

**Reported, deciding nothing:** the same at τ = 60 s; the originals' refrains' FL; **the bench's B3 slope with the page's controls** (bar loudness: CoCoPops' rms in the bar over the song's rms sd; place: bar index over the song's bars; both as covariates, demeaned within song, CR1 by song), at both τ, beside the bench's form recomputed here (it should equal `../pr06/` B3 at τ 20 and `../pr06_t60/` B3 at τ 60).

## Prediction

- **Control: 0 moved.** FL is a pitch less a weighted mean of earlier pitches; a whole-song transposition moves both alike.
- **Probe: passes, share about 0.85.** The lowered chorus loses about 3 semitones of FL, which law 2 (and law 1 where its FL falls under δ) charges. Two ways a pair can read wrong or tie: (a) the middle chorus stood two or more semitones above the chorus before it and four or more above its own level, so after lowering it still meets both laws (a tie); (b) the next chorus's AL falls (the lowered chorus is in its memory) and a let-down it carried against the middle chorus disappears, which can offset the charge. Real choruses mostly repeat one tune at one height, so (a) and (b) should be rare. Both τ alike.
- **B3 with controls (reported):** the slope small and positive, near the bench form's.

## What a pass can and cannot say

Test 2 of the plan's three for one law, on 72 seen Billboard songs: PR06 sees a lowered chorus on real songs and ignores transposition. Like PR03 it would join the floor checks that have passed away from home; it ranks nothing, and the page's kill rule still waits on B3. The probe is the law's own break (a chorus lowered), so a pass shows the reader works away from home on real section labels and real tempos more than it shows that listeners hear felt lift. CoCoPops' melodies are transcriptions of the lead vocal; its stress marks are CMUdict's dictionary stress. Run once; if the code does not do what this file says, the first run stays of record, the fault is declared, and both runs are reported.
