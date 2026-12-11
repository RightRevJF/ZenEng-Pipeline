# The bench's reading of PR05b, learning progress as predictive information (rule file; judging research, 11 Dec 2026)

**Mantra: engine checked** (Part IV-B, the Wundt-Berlyne curve; Window 99; Module 11.23's repeat discount of 0.6; PR05's page and the maintainer's forward form, which failed its repeat probe 2 of 7, `studies/information/PR05/RESULT.md` on luthier-v8-stage1; PR05b's page, `reports/research_vectors/principles/PR05b_learning_progress_as_predictive_information.md`, and its code `reports/research_vectors/code/pr05b_pir.py`, research-vectors at 3e64ee1c; the constants post, `principles/CONSTANTS.md` at dd607e55); **goal** (know from the notes alone that the music works: a law for repetition and novelty over a whole song, derived and not fitted, put through the same four checks as every principle; the maintainer's order of 02:33, "the PR05 form through B2 to B4", in the proper form research vectors owed him); **mathematics first** (the page's form, constants and prediction were written before any song was read; its code checks itself on made-up sequences only; this file fixes how the bench reads it before `pr05b.py` or `bench2.py` has read any record, place, probe, rating or mark).

The checks are `../BENCH.md` with its amendment of 11 Dec, fixed for every reading; the harness is `../bench2.py`, unchanged, with the worktree at the pin b89fa0af.

## The reading, exactly

**The principle's code is read unchanged:** `pr05b_pir.py`, blob 2e2c60ca (the same at 3e64ee1c and at research-vectors' head dd607e55), copied outside the repository; `pr05b.py` refuses if the blob differs. Its `symbols` (interval clipped to ±12, inter-onset ratio class among ¼, ½, 1, 2, 4; 125 symbols) and `ipi_series(seq, w_inf)` (Bayesian averaging over orders 0 to 3, PPM-Decay memory: 15 events at 1.0, then 0.6 decaying with half-life 3.5 s to w_inf) give one IPI in bits for each sung note from the fourth to the last but one.

**Events:** the record's sung notes as `oh_measures.Rec` lists them (lead or melody, duration above 0, in time order), each as (onset in seconds, MIDI pitch). **Seconds** from ticks at 12 a quarter: a production record's `qbpm` (quarter notes a minute); a print-chain record's `bpm`, read as the dotted quarter in x/8 with x a multiple of 3 (the engine's own reading, `song_from_lyric.py`: a 6/8 bar is two beats) and as the quarter otherwise; the Gardener's `tempo` list, each mark from the start of its section (form order, 36 ticks a bar), `quarter` where given, else `dotted_quarter`; a record with none, 120 quarters a minute (said now; none of the seven is such).

**w_inf = 0.3 is the reading of record**, as research vectors favoured it before any reading (06:35: Dowling's results say a song's phrases are not forgotten in 3.5 s). **w_inf = 0.1 is read the same way and reported** (`../pr05b_w01/`, the same code with W = 0.1); it decides only the page's own kill rule below.

**Channels.**
- **LP** (of record for B1 and B4): cost = minus the mean IPI over all the song's read events. At a place: minus the mean IPI of the events whose onset falls in the place's bars (1-based inclusive in PLACES.json, read 0-based through `oh_measures.Rec`'s bars); no event there: None (counts against).
- **LATE** (LATE_LP): cost = minus the mean IPI of the events whose onset is at or after 70% of the last sung onset's time (the page's last 30%, pooled over events). Not read at places (a whole-song reading; None).

## Through the bench

- **B1:** LP at the place, BENCH.md's three ways. The page: the set-aside side has the lower LP at the place (higher cost).
- **B2, two counted tests**, each with the tempo control, **P05_tempo_ctrl** (every tempo mark up 10%; symbols and their order unchanged, only the seconds the memory decays over):
  - **LATE on P05_repeat s1 and s2** (bars 1 to 16 repeated from the middle, or from bar 17, to the end): the cost must rise.
  - **LP on P05_shuffle s1 and s2** (pitches shuffled within every other bar, or every bar): the cost must rise.
  - **The control's tolerance is 0.01 bit**, the page's own line for an event that teaches nothing (DEAD: IPI under 0.01 bit). The page calls the control "unchanged", but under its own form memory decays in seconds, so a 10% tempo change cannot leave IPI exactly the same; 0.01 bit is the smallest change the page itself counts as information. A control pair differs when the song's cost moves by more than 0.01; more than a quarter differing puts the test **out** (BENCH.md's amendment).
  - Pairs, telling, power and verdict: BENCH.md's B2 rule.
- **B3: not read** (the page makes no claim on arousal).
- **B4:** the song's LP cost.

**Counted alpha-tests: B2 LATE and B2 LP, K = 2, alpha = .025.** The critical count is 7 of 7 songs telling (p .0078); power .8^7 = 0.21 (counted).

**The page's own kill rule, reported beside the bench's verdict:** PR05b is **killed** if the repeat probe tells on fewer than 6 of 7 songs at **both** w_inf, or if the tempo control moves LATE or LP by more than 0.01 bit on any song at w_inf 0.3.

## Predictions

- **B2 LATE (repeat): passes at both w_inf.** Sixteen bars heard again and again become a learned cell: each repeated note was certain from the last, so IPI falls toward zero in the copy's last third, while the original's last third still brings new lines (verses' words change the rhythm; bridges and key turns change the intervals). Share about 0.85 at 0.3; a little lower at 0.1, which forgets faster and so relearns.
- **B2 LP (shuffle): passes, less firmly.** A bar shuffled afresh each time cannot be learned, so the weight moves to order 0 and IPI goes to zero there; but a shuffle of a bar's few pitches keeps the pitch set and much of the rhythm term, so some songs may not tell. Share about 0.75.
- **Control: moves on none of 7 at 0.01.** Beyond the 15-event buffer the memory weight is already small at the ages a 10% tempo change shifts.
- **B1: unsettled or out, 5 to 7 of 11.** The chant pairs should read **wrong**: a kept chant is a cell repeated, which this form scores as teaching nothing (songwriting's warning of 06:37: PR05b reads the voice only, and song 60's kept chant is set apart partly by the chords under it). Pairs set aside for crowding or rush may read right.
- **B4: no prediction from the page.** Expected, said now: fails, as every reading so far; nothing in the form tracks arrangement.

## What this reading cannot say

The voice alone (chords and parts are left out by the page's form), events as interval and rhythm-ratio symbols with no words. The order limit (3) and both w_inf are stated, not read from listeners. B2 is seven songs at two strengths of two probes. A pass says the code sees its own law (repetition learned, noise not learnable) and ignores tempo; it is not evidence that learning progress is what makes a song good. Run once each at 0.3 and 0.1; if the code does not do what this file says, the first run stays of record, the fault is declared, and both runs are reported.
