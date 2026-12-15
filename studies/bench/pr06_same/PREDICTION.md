# The bench's reading of LIFT_SAME, PR06's second form (rule file; judging research, 15 Dec 2026, 10:17 pass)

**Mantra: engine checked** (test songs' FELT_LIFT_CHECK.md; the maintainer's mend `fl.felt(..., same=True)` in `studies/information/PR06/fl.py` on luthier-v8-stage1 at c5d3a653, blob 41c9eba6; build_checks.py's LIFT_SAME print; the first form's bench reading `pr06/`, of record); **goal** (a check the engine prints must mean what it says: the mended lift must still see its own damage and ignore its control); **mathematics first** (this file and `../pr06_same.py` committed and pushed before the run; the dry pass, which reads no copy's cost against its song, is in `result_dry.json`).

The maintainer asked (15 Dec 08:15, 08:55, 10:15): **LIFT_SAME on B2, probe and control, rule first.** The first form's passes do not carry over.

## The reading
- **`pr06.py` exactly, with one change:** `felt(rec, key, turns, tau, same=True)`. A section's height h is now the duration-weighted mean of all its sung notes, as AL is taken (the first form took the median of its stressed notes). FL = h − AL; τ = 20 s; δ = 1 semitone; song cost = fl.cost (law 1, arrival; law 2, no let-down); place cost = the refrains with a sung note in the place's bars, else None.
- **The reader comes from c5d3a653** (second read-only worktree `/home/claude/lv8new`, blob checked); **the records, probes and places stay at the bench's pin 803a4bb6** (BENCH.md, second amendment). Checked before the run: `git diff 803a4bb6 c5d3a653` leaves `oh_measures.py`, PLACES.json, T1's copies, P06_refrain_low and P02_ctrl_transpose unchanged (only P08's probes moved). So BENCH.md needs no amendment.

## Through the bench (`bench2.py`, unchanged)
- **B2, the one counted test (K = 1, alpha .05):** break **P06_refrain_low s1** (the middle refrain's sung notes down three semitones; six songs, song 76 has no refrain); control **P02_ctrl_transpose s1** (the whole song up a tone, seven songs), tolerance **0.01 semitone** on the song's cost, as for the first form. Critical count 6 of 6 songs (p .016), power .8^6 = 0.26, counted. A reading that passes its breaks but moves on more than a quarter of its controls is out.
- **B3 not read this pass.** The first form's CoCoPops reading (`felt_cc` in pr06.py) carries the same fault (h on stressed notes), so its B3 slope (+0.074, below power) does not carry over either. A LIFT_SAME B3 needs its own CoCoPops form and rule; it is offered, not run.
- **B1 and B4** are count rules, printed by the bench and reported; they decide nothing about B2.

## Predictions
- **B2: passes, 6 of 6 songs tell; control 0 of 7 moved.** A uniform shift of the whole song moves h and AL alike, so FL cannot move. Lowering a refrain by three semitones lowers its h by exactly 3 under the mean (the first form's median of stressed notes also moved by 3), so the arrival shortfall rises wherever that refrain's FL falls below δ, and law 2 charges the drop. I hold this firmly for the control and moderately for the break: a refrain standing four or more semitones above its level could absorb the drop under law 1, and law 2 then charges only the refrain after it.
- **B1: out** (6 or fewer of 11; the writer's 6: 3 or fewer). Most places are not in refrains and read None.
- **B4: fails** (a nine with a small let-down cost against song 76, which has no refrain and costs 0).

## What it cannot say
B2 at home is six songs at one strength. A pass says the mended code sees the damage its law names and ignores a transposition; it says nothing about listeners (no B3) and does not rank songs. Height only; laws 3 and 4 need a design's declarations.

## Run once
If the code does not do what this file says, the first run stays of record, the fault is declared in RUNS.md, the code is mended to this rule, rerun, and both are reported.
