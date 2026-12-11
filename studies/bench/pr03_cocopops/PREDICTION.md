# PR03 away from home: PROSODY_FIT on the CoCoPops songs' even-rhythm copies and a transposed-line control (rule file; judging research, 11 Dec 2026)

**Mantra: engine checked** (as `../pr03/PREDICTION.md`: Window 25's stress template; Windows 69, 124, 182; 27.22 fix 109; fixes 844 and 899; 27.28 fix 161, which prints stresses but scores no correspondence; PR03's page at research-vectors f89f69a0); **goal** (know from the notes alone that the music works: a check derived from speech that sees broken settings on our seven songs must also see them on real songs it was not built on, or it is our engine's habit and not a law); **mathematics first** (the formula and its prediction are PR03's page and `../pr03/PREDICTION.md`, both written before any song was read; this file fixes the test away from home before `pr03.py` has read any CoCoPops record, original, copy or control).

The maintainer, 11 Dec 02:33: "PR03 away from home: judging research, read PROSODY_FIT on test songs' 770 CoCoPops copies (k5 and its control), the same rule. If it holds there it joins the floor checks that have passed away from home."

## What this window knows before the run

PR03 through the bench on our seven songs (`../pr03/RESULT.md`): B2 14 of 14, control 0 of 7. J4-cc on these same CoCoPops copies (`studies/judging_research/framework/J4_oh_cocopops/`): STRESS_BEAT reads k5 at only 0.66 and k10 at 0.91; LINE_END_HOLD reads k5 at 0.86 to 0.92. PROSODY_FIT has not been read on any CoCoPops record.

## The rows

- **Originals and breaks:** test songs' CoCoPops records and copies, rebuilt this pass outside the repository by `studies/framework/run_cocopops.py` (blob bf44b185, `cocopops_to_record.py` fc8b4c50, `degrade.py` e46fc2f3) from the CoCoPops clone at 0958afa6 (CC BY-NC 4.0). Its printed counts are identical to `studies/framework/degraded/COCOPOPS_COUNT.md`. 77 songs. **Breaks: k5_even_rhythm s1 and s2** (every made copy, clean or partly), as PR03's B2 declares.
- **Control:** test songs have made no P03_ctrl on CoCoPops, so this run makes it in memory with **test songs' own function, `probes.p03_ctrl`** (`studies/framework/probes/probes.py`, blob 7c3e94b7, read-only), on `degrade.Rec(record, key, turns)`: the first line of every section up a whole tone, rhythm and words kept, checked with test songs' own `probes.check` (voice rhythm and words unchanged). A structural check before this file (no PR03 reading) found it applies on all 77 records (557 section first lines moved).
- **The reading:** `studies/bench/pr03.py` as committed at 4605761f, unchanged: `analyse(record, oh_measures.Rec(record, key, turns))` with key = the record's `key.key` and turns with integer bars (as J4-cc); `song_cost(A, "FIT")` = minus the mean PROSODY_FIT over read lines. CoCoPops records carry `stress` True, False or **None (CMUdict did not know the word): `pr03.py` reads None as unstressed (s = 0)**; said now, not changed. Lines are the record's (section, line); words by `word_start`.

## Counted test (K = 1, alpha = .05)

**B2 away from home, FIT, k5 s1 and s2**, by J4-cc's floor rule (the rule every floor check away from home has met): a pair is **right** when the copy's cost exceeds the song's by more than 1e-12; **a tie counts against**; a pair whose cost is undefined on either side is left out and counted. A song **tells** when more than half its pairs are right; N = songs with a defined pair. One-sided exact binomial on songs that tell against 0.5 at alpha .05; power by the exact binomial against a true telling rate of 0.8 at the realised N, counted only at 0.2 or more.
- **Passes the floor:** counted, p below alpha, pooled share of pairs right **0.75 or more**, and the control rule met.
- **Out:** share below 0.60, or half or fewer of the songs tell, **or the control rule broken**.
- **Unsettled:** neither.

**The control rule** (BENCH.md's amendment): a control pair differs when the song's FIT cost moves by more than **1e-9**; more than a quarter of the 77 differing puts PR03 **out** on B2 away from home.

Also reported, deciding nothing: share by strength; ties; the pairs binomial; the share right on **k10** (the key word made a passing note; not in PR03's declared scope); the mean FIT on the 77 originals beside our seven's.

## Prediction

- **Control: 0 of 77 move.** Pitch enters FIT only as a z within the line, and p03_ctrl moves whole lines, so every line's z is unchanged. The one way it could move: if `degrade.Rec`'s lines are not the record's (section, line), a PR03 line could be moved in part. I do not expect it.
- **Breaks: passes, share about 0.80**, lower than at home (14 of 14). Even rhythm sets the duration term of m to zero in every line and moves onsets off their metric places. Real songs fit speech less tightly than ours (STRESS_BEAT on the originals averaged 0.56), so a copy can sometimes fit as well as or better than its song, and some lines are read differently when the evened onsets change bars. If the share falls between 0.60 and 0.75 PR03 is unsettled away from home, and that would say its home pass leans on the engine's own setting habits.
- k10 (reported): below k5, about 0.65, since one syllable a line moves.

## What a pass can and cannot say

Test 2 of the plan's three, with words, on 77 seen Billboard songs: PR03 sees broken settings on real songs it was not built on, and ignores a line's register. It would join LINE_END_HOLD, RETURN_KEPT, STRESS_BEAT, PART_MOTION and SUPPORT as a floor check, and the maintainer would add it to `build_checks.py` (prints only). It ranks nothing: it fails B4 on our rated songs. Stress marks are CMUdict's dictionary stress, not a singer's; unknown words read as unstressed. Run once; if the code does not do what this file says, the first run stays of record, the fault is declared, and both runs are reported.
