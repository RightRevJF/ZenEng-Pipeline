# The bench's reading of test songs' probe P11, the stress swap (rule file; judging research, 16 Dec 2026, 02:17 pass)

**Mantra: engine checked** (test songs' `studies/framework/probes/PREDICTION_P11.md` and `p11_stress_swap.py` at 8a1c5506; the maintainer 22:00 and 01:04: late-is-cheaper's fault is the swap "if it passes the planted-fault floor on B2 first, as every rung's fault must", and P11 is this pass's first item; `oh_measures.stress_beat` at the pin, unchanged since; the maintainer's `pr03.py` at c5d3a653, blob 2ed263c9); **goal** (the second law's fault must be one the floor sees and its control one the floor ignores, before any pair is built on it); **mathematics first** (this file, `../p11.py`, and BENCH.md's third amendment with its two-line change to `bench2.py` committed and pushed before the run; the dry pass prints coverage only).

## What is read
- **The break:** `P11_stress_swap` s1 on six songs (52, 54, 55, 76, the Gardener V3, the Gardener original; song 70 is not opened by test songs and has no copy). In each chosen verse line, the first stressed on-beat syllable trades places in time with the unstressed note after it; pitches, lengths and words stay.
- **The control:** `P11_ctrl` s1, two adjacent unstressed notes trade pitches in the same lines; no onset, length or stress moves.
- **Channel of record: STRESS_BEAT** (`oh_measures.stress_beat`: the share of stressed notes on a beat minus the share of unstressed notes on a beat, rescaled to 0..1). Bench cost = 1 − STRESS_BEAT (higher worse). Song cost over all the voice's notes; place cost over the notes in the place's bars (None under 5 of either kind, as the function says).
- **Second channel, reported: FIT2** (FIT_NO_PITCH, `pr03.py` at c5d3a653 unchanged; cost = −mean line rho).
- The copies are read from a read-only worktree at 8a1c5506 (BENCH.md, third amendment). The six originals the bench reads are T1's sources at the pin; before the run the dry pass checks that each P11 copy differs from its pin original only where P11 says (swap: note onsets only; control: note pitches only). If any copy differs elsewhere, the run does not go ahead and this is reported.

## Through the bench (`bench2.py` as amended, the same checks and count rules)
- **B2.** Both channels pass through B2, so K = 2 and alpha = .025 (conservative: the critical count is the same at .05). **N = 6 songs, one pair each.** Critical count 6 of 6 (p = 1/64 = .016); power = .8^6 = **0.26, counted**. Verdict by BENCH.md: **passes** at 6 of 6 songs telling with share ≥ .75; **out** when the share is below .60 (3 or fewer of 6) or 3 or fewer songs tell; else **unsettled** (4 or 5 of 6). **Control:** a control pair differs when the song cost moves by more than the tolerance, **0 exactly for STRESS_BEAT** (test songs' rule: no stress, beat or length moves) and 1e-9 for FIT2; a channel differing on more than a quarter of its control pairs (2 or more of 6) is **out (moves on its control)**.
- **The verdict of record is STRESS_BEAT's.** FIT2's is reported beside it and decides nothing about P11.
- **B3** not read (no claim on arousal). **B1** and **B4** printed for both channels; no prediction counted.

## Predictions
- **STRESS_BEAT: passes, 6 of 6; control 0 of 6.** The swap puts an unstressed note on the beat where a stressed one was and the stressed note after it, so the stressed share on beats falls and the unstressed share rises. **Weak point, said before reading:** where the unstressed note lasts exactly a beat (or a whole number of beats), the stressed note lands on the next beat and both stay on a beat, so that line moves nothing; a song all of whose swapped lines are like that ties, and a tie counts against. Notes with no stress mark are skipped by the function, so a record that marks few stresses reads on few notes.
- **FIT2 (reported): falls on 6 of 6; control 0 of 6** (no pitch term; metric weight moves with the onsets, lengths do not).
- **If STRESS_BEAT passes,** the swap has met the maintainer's condition and test songs may build late-is-cheaper's pairs on it. **If it is unsettled or out,** test songs' own rule takes the sixteenth under a new file first. This file does not judge late-is-cheaper.

## What it cannot say
A pass says the floor's own code sees a stress moved off the beat in our six songs and does not move when only unstressed pitches are traded; the control is satisfied by construction for both channels, so it shows the code does what it says. The stress marks are the engine's or the session's scansion, not a listener's. Six songs and one copy each is the smallest set the count rule can pass. Nothing here reads listeners or ranks songs.

## Run once
If the code does not do what this file says, the first run stays of record, the fault is declared in `RUNS.md`, the code is mended to this rule, rerun, and both are reported.
