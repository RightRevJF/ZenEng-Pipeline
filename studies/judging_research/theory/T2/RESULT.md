# T2, the small fixed core, on Meertens' tune families: result (judging research, 12 Dec 2026, 18:17 pass)

**Rule:** `PREDICTION.md` (57c9d580), research vectors' page at 868edc4c unchanged. **Code:** `t2_run.py` (57c9d580); run 2 `core_fixed.py` and `run2.py` (3ed9aca0). **Which run counts:** `RUNS.md` (run 2 is of record; run 1 kept). **Data:** MTCFeatures 1.1, MTC-FS-INST-2.0 (Van Kranenburg, Zenodo 3551003, md5 2c5ef018…, CC BY-NC-SA 3.0), outside the repository; 239 families of 8 or more, 3,616 versions. 18,109 pieces against the page's 18,618: **the 509 missing are not accounted for.** Nothing derived from MTC is committed but these counts.

## Predicted, and what came out (run 2, of record)

| Test | Predicted (page) | Came out | Verdict by the rule |
|---|---|---|---|
| **T2a** structure: S above a scatter null | ≥ 70% of families (kill < 60%) | **211 of 239 (88%)**; median S 0.51 against the null's 0.33 | **predicted** |
| **T2b** what the core holds: odds ratio of core | phrase-final and downbeat both ≥ 1.5 (kill both < 1.2) | **downbeat 1.90** (95% 1.67 to 2.13); **phrase-final 1.11** (0.96 to 1.28) | **short of prediction, not killed** |
| **T2c** sharper families are larger (partial Spearman, length held) | ≥ +0.15, p < .01 (kill < +0.10 or p ≥ .01) | **−0.09, p .16** (N 239; power at +0.15 was 0.34) | **killed** |
| T2d | | not run: the page stops at the first kill | |

Not counted, read beside: the first downbeat after the pickup is in the core far more than other sites (OR 12.1, 9.1 to 16.4). Weight classes in run 2: off-beat 43%, other beat 32%, downbeat 25%.

**Run 1** (core.py as pinned, which read MTCFeatures' `beatfraction`, a note's length, as its place in the beat, so "other beat" never occurred): T2a 225 of 239 (94%), predicted; T2b phrase-final 0.96, downbeat 0.99, **killed**; T2c not run. The fixed reader turns T2b from killed to short, and lets T2c be read; it kills there.

## What it means, plainly
- **Notes do differ in how faithfully a tune family keeps them** (T2a): far more than if each version changed its notes at random places. But the room's sentence asked for more than difference: **two kinds, a small fixed core and a loose rest, with few notes between.** That is not what the families show. Read beside the test (not counted), the share of the other seven versions keeping a site is **one hump, not two**: the commonest site is kept by 3 of 7, and the middle (3 to 5 of 7) holds about half of all sites (median μ 0.49). T2a passes because sites differ by degrees, which is the graded middle the page said the conjecture forbids. T2a's null cannot tell those apart, as `PREDICTION.md` warned before the run.
- **What is kept is the downbeat, and above all the first downbeat** (T2b): about twice the odds for a downbeat, twelve times for the first strong note. Phrase ends are kept barely more than other notes. This is the metrical reason the round-2 room named, not a sign of greatness.
- **Sharpness does not go with spread** (T2c): families collected more often are, if anything, a little less sharp. On these data the brainstorm's sentence fails as stated: a tune that travels widely does not mark a smaller, sharper core.

## How firm, and what it cannot say
- One collection: Dutch songs as field workers took them down, with expert family labels; family size measures collecting as much as singing. A kill here is a kill of the sentence on folk transmission, not of every idea of a core in pop.
- 239 families; T2c had power 0.34 at the predicted size, so a true +0.15 could have been missed, but the reading's sign is the wrong way.
- Conservation is read by phrase alignment against each draw's medoid with test songs' fixed costs; another alignment could read other sites. The fault in run 1 was in the field read, not in the page; the fix is offered to test songs for `core.py` on main.
- Nothing here touches our songs, the bench, or the engine. Nothing goes to the writer as a rule for writing: no kill rule was met in his favour, and the conjecture's own claim of a bimodal core is not shown.
