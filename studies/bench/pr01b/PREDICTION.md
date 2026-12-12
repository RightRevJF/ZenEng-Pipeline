# The bench's reading of PR01b, the voice kept clear with register in the formula (rule file; judging research, 12 Dec 2026)

**Mantra: engine checked** (Module 9.14; 27.42, 27.43; PR01's page and the bench's PR01 run, `../pr01/RESULT.md`: CLEAR saw its band probe 14 of 14 and moved on the octave-down control on 5 of 7, OVER moved on the doubling control on 54 and 55; PR01b's page, `reports/research_vectors/principles/PR01b_the_voice_clear_with_register.md` on research-vectors; `principles/CONSTANTS.md`; test songs' probes P01b_N1, P01b_N2_up, P01b_N2_down and the mirror P01_band_ctrl2 with its direction written from each original before scoring, `studies/framework/probes/MANIFEST.json` at the pin 803a4bb6); **goal** (know from the notes alone that the music works: a part-writing law with register inside it must see its own damage and ignore a control that keeps every distance, before it is more than a print); **mathematics first** (the page's formula and prediction were written before any copy was read; this file fixes how the bench reads PR01b, before `pr01b.py`, `pr01b_more.py` or `bench2.py` has read any record, place, probe or mark by it).

The checks are `../BENCH.md` with both amendments (pin 803a4bb6, unchanged); the harness is `../bench2.py`, unchanged. The maintainer's order of 10:35 and `coord/ORDER_songs_first.md` put PR01b second, after PR06.

## What this window knows before the run (said plainly)

The bench's PR01 run (11 Dec) read PR01's band on these seven songs and their P01_band copies; PR01b changes the band (asymmetric, level-dependent), so its numbers are not known here. No PR01b reading has been taken on any record, probe, place or mark. The mirror's predicted directions were written by test songs from the originals before any scoring (CLEAR rises: 52, 70, 76, V3, original; falls: 54, 55).

## The reading, exactly (the page's formula; every choice the page leaves open is fixed here)

**The voice, the accompaniment, drums, Δ:** as the bench's PR01 rule file (`../pr01/PREDICTION.md`), unchanged: sung lead notes with duration above 0; accompaniment = test songs' `acc_streams()` (no "harm" in the name, no event with words) plus a print-chain record's own `bass` line; drum parts left out; Δ = floor(0.030 × quarter bpm × 12 / 60) ticks, which is 0 on every record we hold (the same onset).

**Register** (Glasberg and Moore 1990): f = 440 · 2^((p − 69)/12) Hz; **z(f) = 21.4 · log10(4.37 f/1000 + 1)** bands.

**Level:** L = 40 + 40 · vel/127 dB, vel the accompaniment event's velocity; **an event with no velocity is read at vel 80** (the print-chain record's own bass line carries none; said now).

**Cover.** For each sung note n (pitch p, f_v) and each accompaniment event a overlapping it in time (a starts before n ends and ends after n starts), for each pitch q of a (f_a):
- q above the voice (q > p): covers when **z(f_a) − z(f_v) < 1** band (the steep side).
- q at or below the voice (q ≤ p): covers when **d = z(f_v) − z(f_a) < R**, with **R = 27 / (24 + 0.23 / f_a(kHz) − 0.2 · L_a)** bands (the shallow side; a denominator at or below zero is unlimited reach). A unison (d = 0) covers.
- **Fusion as PR01:** |p − q| mod 12 in {0, 7}, |on_n − on_a| ≤ Δ, and parallel (the voice's next sung note moves by dv ≠ 0 and the part's next event, its pitch nearest q, moves by exactly dv).
- cover(n) = 1 when any such q covers or fuses.

**CLEAR = 1 − Σ dur(n)·cover(n) / Σ dur(n)**; the cost is 1 − CLEAR (the covered share of sung time).

**OVER, mended as the page says.** For two parts a and b, share(a→b) = the share of a's onsets with an onset of b within Δ; **a and b link when share(a→b) ≥ 0.8 or share(b→a) ≥ 0.8, pitch distance ignored.** In each link the part with fewer onsets is the **doubling** (equal counts: the later name in sort order). **A doubling links only to its source:** a part that is the doubling in links to two or more parts that do not themselves link keeps only the link with the greatest share(doubling→source) (ties: the source with more onsets, then the earlier name). Streams are the connected parts over the links kept. STREAMS(t) = 1 + the streams with an event sounding at tick t; **OVER = the share of sung ticks with STREAMS(t) > 3.**

## Through the bench (`../pr01b.py` through `../bench2.py`, and `../pr01b_more.py` for the second N2, N1, the mirror and the warned case)

Two channels: **CLEAR** (cost of record for B1 and B4); **OVER** (reported on B1 and B4, its own B2 test).
- **Place cost and song cost:** as PR01 (sung notes whose onset bar is in the place; all sung notes). A record with no accompaniment is not read (cost None).
- **B2 CLEAR (counted):** breaks **P01_band s1 and s2** (cost must rise); control **P01b_N2_up**, tolerance **0.02** (the page's). **The control rule is read on all 14 N2 pairs:** `pr01b_more.py` reads **P01b_N2_down** by the same tolerance, and CLEAR is **out (moves on its control)** when more than a quarter of the 14 move by over 0.02 (4 or more), whatever bench2 says on the 7 up pairs alone.
- **B2 OVER (counted):** breaks **P01_fourth s1 and s2** (OVER must rise); control **P01_fourth_ctrl** (the octave doubling), tolerance 1e-9 ("unchanged").
- **N1 (P01b_N1), a check of the code, not a test:** CLEAR reads only sung time and OVER's links ignore pitch, so both must move by no more than 1e-9 on all 7. Any move is a code fault: it is declared in a committed `RUNS.md`, the code is mended to this rule, and both runs are reported.
- **The mirror (P01_band_ctrl2), a count rule, not counted in K:** right when the CLEAR cost moves by more than 1e-9 in the direction written in the manifest before scoring ("CLEAR rises" = the cost falls). **Holds at 6 or 7 of 7** (the page), else fails. Seven songs give no significance at alpha (6 of 7 is one-sided p .0625); this is a check of direction.
- **B3: not read** (no claim on arousal; CoCoPops holds no parts).
- **B4:** the song cost, read and reported; the page says B4 is not a test of this law and makes no ordering claim.

**Counted alpha-tests: B2 CLEAR and B2 OVER, K = 2, alpha = .025.** Critical count 7 of 7 songs telling (p .0078); power .8^7 = 0.21, counted.

## The songwriting session's warned case (06:37; the maintainer, 10:35: report it by name)

**Song 67's verse guitar, which the writer approved in words** (design 6: `songs/p77/lyric67.design6.song.json` at the pin). `pr01b_more.py` prints, over the sung notes of the sections whose names begin "Verse": the PR01b cost with all the accompaniment, the PR01b cost with the guitar alone, and PR01's cost with the guitar alone (`../pr01.py`, as run; the session's figure was 41%). **Printed, not a verdict.** The session's warning predicts PR01b's guitar-alone cost **above PR01's**; this window predicts the same (the guitar sits 0 to 7 semitones under the baritone, inside the shallow side's reach of about 2 bands).

## Predictions (the page's, made exact)

- **B2 CLEAR: passes on its breaks** (P01_band lowers CLEAR on 7 of 7 at both strengths) **and holds its control** (N2: all 14 within ±0.02). N1: 0 of 7 move.
- **The mirror: holds** (6 or more of 7 in the written direction).
- **B2 OVER:** the control moves on **0 of 7** (the mend's purpose). The breaks can rise only where the original keeps two or more pitched streams under the voice once links ignore pitch; with pitch ignored more parts link than under PR01, so the breaks are **not predicted to pass**: unsettled or out (PR01 read 10 of 14 with both Gardeners tied).
- **B1: out for want of parts** (as PR01: only pair 16 has accompaniment on both sides; readable 1).
- **B4: no prediction.** Reported.

## What this reading cannot say

Timbre and attack are not in the notes; level enters only through velocity by a stated mapping with no calibration. A pass on B2 says the code sees the law it was written for and ignores a change the law calls harmless; it does not say an ear minds what the law forbids. B1 cannot carry PR01b; B4's seven songs differ in production as well as notes and can rule a reading out as a judge, never in. The warned case is one song approved in words, not by hearing.
