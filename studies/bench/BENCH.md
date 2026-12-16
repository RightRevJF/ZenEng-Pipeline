# The bench (judging research, station 3 of `coord/ASSIGNMENTS_grind.md`; 10 Dec 2026, written before any reading is run through it)

**Mantra: engine checked** (Module 11.23 and its amendments v52 fix 1.1 and v53 fix 2.2, Window 46's models, Window 67 §1 and §3, Table AX, Window 19.9 Part 3: `ledger_11_23/PAPER_11_23.md`; `studies/ears/EARS.md` for what each ear can carry); **goal** (know for certain from the notes alone that the music works: the bench holds every proposed principle to the same four checks, with the rules fixed here and not per reading, so a principle is struck or kept for the right reason); **mathematics first** (each reading's prediction is written in its own `PREDICTION.md` before it is run; this file only fixes the checks).

## What a reading is

A reading is code that takes a record and returns, for each bar it reads, a number, and from those a **cost at a place** (a set of bars) and a **cost for the song**. Higher cost means worse, by the reading's own principle. A reading also declares, in its rule file and before it is run: the sign it predicts on B3 for its bar values (or that it makes no claim there), and the damage kinds its channels can see (B2's scope).

## The four checks (fixed for every reading)

**B1, P1's places** (`studies/ears_to_notes/P1/PLACES.json`, at the pinned commit of `luthier-v8-stage1`). For each pair, the cost at the place on each side, each side at its own bars (PLACES.json's bars are 1-based and inclusive). **Right** when the set-aside side costs more than the kept side; a tie, or a side with no bar read at the place, counts against. Read three ways, as the maintainer asked (17:17): **all pairs** (11 at the pinned commit); **the writer's own 6** (1, 2, 8, 16, 17, 19); **the session's 3** (3, 18, 18b). Verdict on all pairs: **passes at 9 or more of 11, out at 6 or fewer, else unsettled** (V1's rule; 9 of 11 is a one-sided binomial p of .033). The writer's 6: **6 of 6 passes, 3 or fewer is out, else unsettled.** The session's 3 are reported only. Two pairs share a kept side with another (said, not corrected for).

**B2, damage the reading should see.** Test songs' probes by principle (a copy that breaks the principle's one thing, and a control copy that breaks something it says does not matter) are not yet posted. Until they are, **B2 is read on T1's copies of our seven songs** (`studies/framework/degraded/`, the reading's declared kinds only), and called **B2 (interim, no controls)**. A pair is **right** when the copy costs more than its song; a tie counts against. Per song, the song **tells** when more than half its pairs are right. Verdict (J4's floor rule): **passes** at power 0.2 or more (power: the binomial chance that 80%-telling songs reach the critical count), the songs' one-sided binomial p below alpha, and a share of pairs right of 0.75 or more; **out** when the share is below 0.60 or half or fewer of the songs tell; else unsettled. When probes with controls arrive, a reading must also **ignore the control**: its cost differs between the song and the control copy in no more than a quarter of control pairs.

**B3, CoCoPops moments within song** (Window 45's design, as J6 read it: the CoCoPops clone outside the repository, CC BY-NC 4.0; the bar parse is J6's `parse`, unchanged). Rows: analysable bars (ratings held, time 15 s or later) that the reading reads. Response: the mean of the within-song z-scored arousal (mean of the four raters) at b, b+1 and b+2. The bar value is z-scored within song; response and value demeaned within song; OLS slope; standard errors clustered by song (CR1), t on G − 1 degrees of freedom, one-sided in the predicted direction. Also each rater's own slope. **Power** from realised rows before any rating is read: SE ≈ sqrt(3 / rows) (3 is J6's design effect for three-bar windows and clustering), against an effect of **0.05 sd of response per sd of the value**; counted only at power 0.2 or more. Verdict: **holds** at one-sided p below alpha with the same sign in 3 or more of the 4 raters; **killed** when the estimate on the mean of raters is on the wrong side of zero; else unsettled. A reading that makes no claim about arousal is not read on B3.

**B4, the rated songs** (EARS.md's seven: 52, 54, 55 "into the nines"; 70 at 6.6; 76 at 6.4; V3 at 5.5; the Gardener original ranked above V3 by construction). The song's cost. **Fails** when any nine costs as much as or more than V3 or 76 (EARS.md: "A reading that puts V3 or 76 above a nine fails"); otherwise **not ruled out**. Also reported: how many of 12 relations hold (each nine below 70, 76 and V3 in cost; 70 and 76 below V3; the original below V3). Seven songs can rule a reading out and never in, and the nines differ from the rest in production as well as notes.

## Alpha

Each reading's rule file counts its alpha-tests (B2 and B3; B1 and B4 are count rules) as K and sets alpha = .05/K.

## The guard

`bench.py` refuses to read any outcome (which side was kept, any rating, any copy's cost against its song, any mark) unless the reading's `PREDICTION.md`, the reading's code and `bench.py` are committed, unmodified and pushed on `judging-research`, and the read-only worktree of `luthier-v8-stage1` sits at the pinned commit. `--dry` computes the readings and prints coverage only: no side, rating or mark is joined (ratings are replaced by seeded noise, as in J6).

## Inputs (read-only)

`/home/claude/lv8` = `origin/luthier-v8-stage1` at **b8ccd9aa** (P1's records and places, T1's copies, the rated records, `oh_measures.Rec`, `lib/carol/measures.py`, `lib/pop/pop_ppm.pkl`). `/home/claude/corp/CoCoPops` (shallow clone of Computational-Cognitive-Musicology-Lab/CoCoPops, 10 Dec 2026). Nothing from either is copied into the repository.

## Amendment, 11 Dec 2026 (before PR01 or PR03 is read; nothing here changes a verdict rule already applied)

- **B2 with probes.** Test songs' probes by principle with controls are posted (`studies/framework/probes/`, rule 0355ee53, 108 copies). From PR01 on, B2 is read on each reading's own breaks and its declared control, as this file always said it would be. **The control rule made exact:** a control pair "differs" when the reading's song cost moves by more than the tolerance its rule file states (from the principle's page); a reading whose breaks pass but which differs on more than a quarter of its control pairs is **out** on B2 (it reacts to what its own law says does not matter).
- **Several channels.** A reading may declare more than one channel; its rule file names the one of record for B1 and B4, and each B2 or B3 test it counts in K.
- **The general harness** is `bench2.py`: the same four checks, the same guard and the same count rules as `bench.py`, for any reading module that declares its channels; `bench.py` stays as it ran for the ledger.
- **The pin moves to b89fa0af** (`origin/luthier-v8-stage1`, 10 Dec 22:01, the first commit holding the probes beside P1 and T1). PLACES.json is the same 11 pairs as at b8ccd9aa; the bench reads their lines' bars as before.

## Second amendment, 11 Dec 2026, 18:40 ET (before PR06 is read by the bench; nothing here changes a check or a verdict rule)

- **The pin moves to 803a4bb6** (`origin/luthier-v8-stage1`, 11 Dec 15:14): the first commit holding both test songs' PR06 probe (P06_refrain_low, made at 0891a452) and the maintainer's mended reader `studies/information/PR06/fl.py` (4c71e947 and after). Checked before any reading: `git diff b89fa0af 803a4bb6` is empty on `PLACES.json`, the five rated and two unrated records, T1's manifest and `oh_measures.py`; the probes added since are new entries (the copies PR01 to PR05b read are byte for byte the same). Readings already run stay of record at b89fa0af.

## Note, 12 Dec 2026 (the maintainer's 19:16 ask; changes no check, no pin and no verdict)

- **Two readers name sections differently on 3 CoCoPops songs.** In PR06 away from home (`pr06_cocopops/RESULT.md`), test songs' `degrade.Rec` and `oh_measures.Rec` disagree about which sections are choruses on Sunday Morning Sunshine, Someone and Nightshift: fl.py does not count the chorus that the probe lowered as a refrain (the first two), or reads no refrain at all (Nightshift). A fault of fit between the two readers' sections, not of any law. Not mended; any later reading that takes a probe made through `degrade.Rec` and scores it through `oh_measures.Rec` says in its rule file how it meets this.

## Third amendment, 16 Dec 2026, 02:3x ET (before P11 is read; nothing here changes a check or a verdict rule)

- **A further probe manifest.** Test songs' P11 (the stress swap and its control, `PREDICTION_P11.md`) was made at 8a1c5506 with its own `P11_MANIFEST.json`, after the pin. A reading module may name such a manifest and the read-only worktree it is read from (`PROBE_MANIFESTS`, a list of (worktree, manifest path)); `bench2.py` adds its entries to the probes and reads their copies from that worktree. The records, T1's copies, PLACES.json and `oh_measures.py` stay at the pin 803a4bb6. The reading module refuses unless the worktree sits at the stated commit. Readings already run are unchanged (no module before P11 names a further manifest).
- **One read fix in `bench2.py`, found by P11's dry pass:** a manifest entry with no copy (P11's song 70: "not opened") carries no `probe` key, and the probe lookup raised on it; the lookup now reads such keys with `.get`, so the entry is skipped as "no copy". Nothing that ran before had such an entry.
