# The framework, J1 to J4: where it stands (judging research, 9 Dec 2026)

The plan (`coord/PLAN_the_framework.md`) counts a measure only when it covers the whole song (1), gets known answers right out of sample (2), and orders our own known songs right (3). After J1 to J4, today. J4 (`J4_degradation/`) adds the floor: can the measure tell a song from its own damaged copy (T1's 497 pairs)? The share of pairs read right is given; 0.75 and a counted binomial were needed to pass, below 0.60 is out.

| Measure | 1 whole song | 2 known answers (Lakh covers, within artist) | 3 our six rated songs | J4 floor (share of damage pairs read right) | Stands? |
|---|---|---|---|---|---|
| The composite (Modules 1 to 8), native | no (reads 20% to 33% of a song) | its key-free terms: no | 0 of 7 | 0.41 (ours only): out | **fails** |
| The composite, every section | yes | spectral and memory read whole: no | 6 of 11 | 0.42 (ours 0.70, Hooktheory 0.24): out | **fails** |
| Module 0.4's four bands | yes | not tested (a floor, not a judge) | 0 to 6 of 11 | 0.11 to 0.25: out | **fails test 3** |
| Self-consistency | yes | not tested | 4 of 11 (rewards sameness) | 0.55: out | **fails test 3** |
| Engine-gap readings | yes | not tested here | 1 to 7 of 11 | 0.02 to 0.48: out | **fail test 3** |
| Fit (contour and lift), every section | yes | not tested | 10 of 11 | 0.38: out | **fails J4's floor** |
| Register contrast (skyline) | yes | **passed, +0.034 against +0.03** (a lead) | 8 of 11 | 0.37 (on the voice): out | **fails test 3**; not the voice's (J3) |
| Density contrast; return; exact sameness | yes | killed; killed (the other way); unsettled | 8, 3, 7 of 11 | 0.13; 0.14; 0.05: out | fail |
| The voice's register contrast | yes | killed | 8 of 11 | 0.37: out | fails |
| Parts off the voice's rhythm | yes | unsettled (+0.006) | 8 of 11 | 0.26: out | not proved |
| **Instruments entering and leaving** | yes | unsettled (+0.013) | **9 of 11; every nine above every lower song** | 0.54 (28 pairs, ours): out | out by J4's floor; a lead only for its reading on our songs |
| The band's register change | yes | unsettled (+0.013) | 4 of 11 | 0.64 (28 pairs, ours; 3 of 7 songs tell): out | out by J4's floor |

**In one paragraph.** No measure yet meets all three of the plan's tests. Every inside score we used to judge songs fails test 3, which rules it out as a judge of quality. Lakh supports one whole-song property (register contrast across the song, mixed voice and band) and none about the parts at the size it can see. Our own songs are ordered best by texture change (instruments entering and leaving), the property the raters' words point to. But it is unproved on Lakh and confounded with how the nines were made. The way through has two halves. First, sharper recipes for the parts and the turn (R1, R2) that a corpus can test at smaller sizes. Second, more rated songs whose production varies independently of their tune, so that the marks we hold can separate the two.

**J4, the floor (9 Dec, evening).** Every one of the 45 measures read is out (Window 177's 4/4 judge charge and distance gate were not read; they go to J4b): none reads a song above its own damaged copy in 60% of its pairs,
and none tells more than half of 27 songs from their copies. Most of it is blindness (measures read a song without its order, so shuffled lines and
sections read the same; no measure reads chord symbols, so the tonic-throughout and shuffled-chords copies read as identical in 108 of 108 pairs),
and where the measures move they are often wrong (memory read whole: right 127, wrong 144). The few that point the right way when they move
(distinct line shapes, return, cells heard before, fit) seldom move. Also added by J4: `whole_song.py`'s three readings (composite on each verse with
its refrain 0.57 on our six songs; cells heard before 0.50; distinct line shapes 0.19), all out. **What the framework now needs is a measure that
reads order, place and harmony**: events at a place inside a song (J6) and the songwriting session's rules (J5), held to the same floor first.

**J4-oh, the songwriting session's order and chord measures away from home (10 Dec, 02:25).** `J4_oh_hooktheory/`: `oh_measures.py` on the 300
Hooktheory pairs (test 2 for the floor; rule c6365129, code ac827c26, run 1 of record 5ca8316e; a converter fault in chord names found after run 1,
fixed, run 2 agrees). **LINE_END_HOLD passes (0.93, 18 of 20 songs; k5 only).** HELD_FIT 0.70 and OH_COMPOSITE 0.66 unsettled; DOWNBEAT_FIT 0.59 out
(0.61 in run 2); CADENCE_ARRIVAL 0.20 and CADENCE_IN 0.16 out (half the real clips have no prepared arrival to damage); REFRAIN_CLIMB unreadable.
The chord measures catch a random tune and shuffled chords on real songs (18 of 20 at strength 2) but not shuffled lines, even rhythm or the tonic
throughout; at home they passed partly because the engine writes to chord tones. Standing: LINE_END_HOLD has the floor at home and away (one kind);
the others have it at home only.

**J6, moments on CoCoPops' real-time ratings (10 Dec).** `J6_moments/`: 16 events from the songwriting session's D, P and E1 rules and the
maintainer's candidates, within song, 100 songs, four raters (rule 774345c9, code ec5d8626). Only three had power to be counted. **A stressed content
word straight after a rest: +0.10 sd arousal, all four raters, p .005 against .0031: unsettled, the best lead J6 found** (the writer's silence
before a key word). Silence after a held word (D3) and the emptying before a peak (P6) are killed as stated. The return after contrast (+0.21) and the
ceiling held down first (+0.17, 4 of 4 raters) read largest but are readings, below power. Loudness steps at boundaries can't be tested there (70 boundaries).

**J6b, D2 by length and place (10 Dec, 10:17 pass).** `J6b_silence_size_place/` (rule 40bdb0e2, code 04f7a150). Splits of J6's D2 on the same rows,
K 7. **A silence of two beats to under a bar: +0.145 sd, all four raters, p .009 against .0071: unsettled, the strongest split.** One beat +0.08,
a bar or more +0.06 (two bars or more +0.01), both unsettled; **longer is not higher (the dose is killed)**. No place differs by the rule;
D2 reads smaller in the last third (−0.22, 4 of 4 raters, p .049 two-sided) and in the chorus (−0.08). Standing: D2 stays a lead. For designs:
about two beats, and not saved for the end. Waits on PMEmo for a second sample.

**J6c, RAMP_SECONDS (vector 69) (10 Dec, 10:17 pass).** `J6c_ramp/` (same commits), K 4. All four tests below power (most choruses have no ramp
by the definition; few ramp 4 s or more); readings near zero, family kill not met. Standing: untested; needs many more rated choruses with notes.

**J4-cc, the four checks on CoCoPops' copies, with words (10 Dec, 10:17 pass).** `J4_oh_cocopops/` (rule 4060d5a7, code 36f2d048). 77 songs,
695 copies, K 4. **LINE_END_HOLD passes (0.89), RETURN_KEPT passes (0.86), STRESS_BEAT passes (0.79); HELD_FIT unsettled (0.72).** Standing:
LINE_END_HOLD has the floor at home, on Hooktheory and on CoCoPops; STRESS_BEAT and RETURN_KEPT at home and on CoCoPops; HELD_FIT at home only.
None ranks songs (test 3 fails); they remain checks against broken builds.

**J4-k8, PART_MOTION and SUPPORT on Lakh's damaged parts (10 Dec, 10:17 pass).** `J4_k8_lakh/` (rule ac91de0d and 37da8915, code ba80da6c).
100 LPD files, 400 copies, K 2. **PART_MOTION passes (0.96, 96 of 100 songs); SUPPORT passes on k8a (0.98)**, though SUPPORT reads 0.97 on the
originals, near its ceiling. Standing: both have the floor at home and on Lakh; neither ranks songs.

**The bench (10 Dec, 18:17 pass; station 3 of `coord/ASSIGNMENTS_grind.md`).** `studies/bench/`: one harness, four fixed checks (`BENCH.md`): B1 P1's places
(all 11, the writer's 6, the session's 3), B2 damage (interim on T1's copies until test songs' probes come), B3 CoCoPops arousal within song, B4 the rated
seven. **First reading, Module 11.23's melody channel rebuilt from the paper** (`ledger_11_23/`; rule f34e716d, code b34b4bb2): **B1 3 of 11, out
(the writer's 6: 1); B2 0.60, unsettled; B3 registered surprise lowers arousal (−0.041 sd per sd, 4 of 4 raters): killed; B4 fails** (song 76 flagged
least, the Gardener original most). The paper's printed thresholds are off scale on our model, so the percentiles were recomputed on CoCoPops; both
versions agree. Standing: the engine's ledger, as far as we hold it, is not a judge, as fix 1.1 already says; the chord channel is not held.
Running table: `studies/bench/TABLE.md`.

**The bench, PR01 and PR03 (11 Dec, 02:17 pass).** `studies/bench/pr01/`, `pr03/` (rules and BENCH.md's amendment 78eccfa1, code `bench2.py` 4605761f; B2 now on test songs' probes with controls). **PR03 (the tune as heightened speech, PROSODY_FIT) passes B2: 14 of 14 even-rhythm copies read worse, all 7 songs tell, and the transposed-line control moves it on none.** It is the first principle to see its own damage and ignore its control. B1 8 of 11, unsettled (the writer's 6: 4; misses song 29's verse-against-refrain pair and song 51's chant); B3 nucleus-on-peak +0.006, unsettled; **B4 fails** (the nines read worse fits than V3; song 76 reads worst). **PR01 (the protected voice) is out as written:** VOICE_CLEAR sees its band probe 14 of 14 but moves on its octave-down control on 5 of 7 songs, because an octave move is not neutral for a register-dependent band; OVER moves on its doubling control on 2 (my transitive merge); B1 has one readable pair (wrong); B4 fails (the nines' full arrangements cover the voice most). Standing: PR03 joins LINE_END_HOLD and STRESS_BEAT as a check that sees broken settings, not a judge; PR01 needs a register-neutral control and a loudness term before a new rule file.

**The bench, PR03 away from home (11 Dec, 10:17 pass).** `studies/bench/pr03_cocopops/` (rule 2705e143, code 139a3160; `pr03.py` unchanged). PROSODY_FIT on test songs' CoCoPops copies: **k5 even rhythm reads worse in 0.856 of pairs (125 of 146), 60 of 73 songs tell (p 1.2e-8): passes the floor**; test songs' transposed-line control, made in memory with their own `p03_ctrl`, moves it on **0 of 74**. k10 (key word made a passing note) 0.932, reported. Real songs' mean fit 0.34, beside our seven's 0.31. Standing: PR03 has tests 1 and 2 (home 14 of 14, away 0.86, control exact both times) and fails test 3 (B4); a floor check derived from a principle, not a judge.

**The bench, PR05b (11 Dec, 10:17 pass).** `studies/bench/pr05b/` (rule 5e916d28, code 7f3c6314; research vectors' `pr05b_pir.py` unchanged). **Killed by its page's own rule:** the repeat probe raises LATE_LP's cost on only 3 of 7 songs (share 0.50 at w_inf 0.3, 0.43 at 0.1); the shuffle, 3 of 7 (0.43); the tempo control moves on none. B1 2 of 11 (the writer's 6: 0); B4 fails (10 of 12 relations, confounded). Seen after the run: the averaging's order weights collapse onto one order within a quarter of a song, and where order 0 wins IPI is zero by construction (V3's last third reads 0), so the reading follows which order won, not what is left to learn. Standing: this form is out; the idea is not tested by it.

**The bench, PR06 (11 Dec, 18:17 pass; ORDER_songs_first.md).** `studies/bench/pr06/`, `pr06_t60/`, `pr06_cocopops/` (rules e9ed77e5 with BENCH.md's second amendment, pin 803a4bb6; code f8a16ce6; the maintainer's `fl.py` read unchanged; away from home run 1 read nothing, run 2 of record, `RUNS.md` 768c7699). **At home, B2 passes: a middle chorus lowered a minor third costs more on 6 of 6 songs, and transposition moves nothing.** **Away from home it passes the floor: 0.80, 52 of 65 CoCoPops songs tell (p 6e-7), control 0 of 77.** **B3 (arousal at a chorus's first two bars against its felt lift): +0.074 sd per sd at τ 20 s, +0.103 at 60 s, 3 of 4 raters positive.** It is below the bench's power (0.10), so not counted; the page's kill rule does not fire. With the page's loudness and place controls it reads +0.088 and +0.113. B1 out (3 of 11; the writer's 6: 1). B4 fails (song 76 has no chorus; two nines carry a small let-down). Seen after the run: only 47% of real Billboard choruses clear law 1 at δ = 1 (median felt lift +0.8 semitone), so law 1 as a hard gate would refuse about half of them. Standing: **PR06 has tests 1 and 2 (the second derived law to pass the floor at home and away, after PR03) and fails test 3; a print beside the builds, not a gate and not a judge; its B3 is the best-directed lead the bench has read on listeners, below power.**

**The bench, PR01b (12 Dec, 02:17 pass; ORDER_songs_first.md).** `studies/bench/pr01b/` (rule 74324cc1, code 1f140c9f, pin 803a4bb6; `pr01b_more.py` for the second N2, N1, the mirror and the warned case). **CLEAR passes B2: a colour part moved into the voice's band costs more on 14 of 14 copies, all 7 songs tell, and the whole song transposed a semitone up or down moves it by under 0.02 on all 14** (PR01's octave-control fault is mended). N1 exact on all 7 (the code reads as written). **The mirror fails its count rule, 5 of 7** (54 the wrong way; the Gardeners move by 0.003). **OVER, mended, reads 0 on every song and copy:** with pitch ignored every part links into one stream, so it sees nothing (out). B1 out (1 readable pair, right). **B4 fails** (54, 55, 76 cost most). **Songwriting's warned case, by name: song 67's approved verse guitar covers 91% of the verses' sung time under PR01b (PR01: 41%); every song we hold is 55% to 86% covered.** Standing: **CLEAR has test 1 at home and fails test 3; the shallow masking side reaches almost every accompaniment, so it is a check that sees a part pushed into the voice, not a floor as written** (it would need the voice's own level and a margin above masked threshold, from listeners). No away-from-home test: CoCoPops holds no parts.

**The bench, PR07 (12 Dec, 10:17 pass; ORDER_songs_first.md).** `studies/bench/pr07/` (rule 2f8ab43e, code 896695ec, pin 803a4bb6; `pr07_more.py` for the synco control, DRIFT, TACTUS, α 0.3 and the warned case). The page's phase- and period-correcting oscillator (α 0.85, β 0.1) over the onsets. **Out as written: a line a sixteenth late makes neither stream slip more on any of 7 songs** (SLIPS over voice and parts: 6 ties, 1 fewer; over the voice alone: the same), and at α 0.3 it is still out (2 and 1 of 7). The tempo control moves nothing, by construction (ticks). B1 out (4 and 3 of 11). B4 fails. DRIFT sits at its ceiling on every song. The parts' on-grid onsets hold the oscillator; the voice alone slips wherever it sings off-beat eighths. **Songwriting's warned case, by name: song 60's kept syncopated verses carry 5 of its 6 voice slips** (4.6 a minute against a median of 3.4). Standing: **not a check; the formula sees density and off-beats, not lost metre.** It would need correction only near expected beats (or weighted by metric strength), gains from listeners tapping to music, and a probe strong enough to slip it.

**The theory track, T2 (12 Dec, 18:17 pass; ORDER_theory_track.md).** `studies/judging_research/theory/T2/` (rule 57c9d580; run 2 of record 3ed9aca0, test songs' `core.py` with its beat field fixed; MTC-FS-INST, 239 tune families). **T2a predicted** (88% of families sharper than a scatter null), but conservation is one hump, not two (the middle holds about half the sites); **T2b short, not killed** (downbeat OR 1.90, phrase-final 1.11; the first downbeat 12.1, not counted); **T2c killed** (sharpness against family size −0.09, p .16). T2d not run. Standing: the "small fixed core" is not shown on folk transmission; what travels is the metre's strong notes.

**The theory track, T1(a) (13 Dec, 02:17 pass; ORDER_theory_track.md).** `studies/judging_research/theory/T1/` (rule 0cb6ffda, code 00528835, one run; Zenodo 3258042's Essentia rows, no audio, matched to LPD cleansed; 2,000 songs). Computed against measured `concentrated_spectrum`: **0.117 on 30 s previews (N 1,331), 0.152 on 60 s previews (N 669)**, both under the page's 0.3 (upper bounds 0.17, 0.23). By the rule: (a-preview) not met; (a-whole) **killed**, but the rule's "over 60 s" rows proved to be 60 s previews, not whole recordings, so the page's own whole-recording line is not directly tested. Centroid, spread and low share agree at 0.2 to 0.3; Bark kurtosis and skewness near 0; flatness the wrong way; **events a second agree (0.39, 0.52), as predicted**; velocity-free worse. (b) not run (G and the locked half are gone). Standing: the locked sound's concentration is not read from the page; its onset density is. **Killed by its rule as written (the maintainer, 13 Dec 07:05), with the limit stated beside it: the "whole" rows were 60-second previews, so the whole-recording line was never read; not reopened. The (b) stand-in was declined (a popularity ranking).**
