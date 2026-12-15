# The bench's reading of PROSODY_FIT's second and third forms, FIT_NO_PITCH and FIT3 (rule file; judging research, 15 Dec 2026, 10:17 pass)

**Mantra: engine checked** (test songs' PROSODY_FIT_CHECK.md, fault A: the first form's pitch term paid a syllable for sitting high in its line; the maintainer's `fit2`, 09:25; research vectors' residual form, 09:23, coded as `fit3` at c5d3a653; `studies/bench/pr03.py` on luthier-v8-stage1 at c5d3a653, blob 2ed263c9; the first form's bench reading `pr03/`, of record); **goal** (a check the engine prints must mean what it says); **mathematics first** (this file and `../pr03_fit23.py` committed and pushed before the run; the dry pass is in `result_dry.json`).

The maintainer asked (09:25, 10:15): **FIT_NO_PITCH and FIT3 on B2, beside LIFT_SAME, rule first.** The first form's passes do not carry over.

## The readings
- **FIT2 (FIT_NO_PITCH):** per line, Spearman's rho between the syllables' stress level s (0 unstressed; 1 stressed function word; 2 stressed content word; 3 the nucleus) and m2 = z(metric weight) + z(log duration). Pitch is left to forbid 4.
- **FIT3:** the same with m3 = m2 + z(each syllable's pitch residual from the least-squares line through the line's pitches), research vectors' faithful cue (an excursion above the line's trend).
- Lines as pr03.py reads them (3 or more syllables; a line with no spread in s or m gives no reading). **Song cost** = −(mean over read lines); **place cost** = the same over lines with a syllable in the place's bars, else None. Higher is worse.
- **The reader comes from c5d3a653** (`/home/claude/lv8new`, blob checked); **the records, T1's copies and the probes stay at the bench's pin 803a4bb6**. `git diff 803a4bb6 c5d3a653` leaves `oh_measures.py`, PLACES.json, T1's copies and P03_ctrl unchanged.

## Through the bench (`bench2.py`, unchanged)
- **B2, two counted tests (FIT2 and FIT3), K = 2, alpha .025:** breaks are T1's **k5_even_rhythm s1 and s2** (the cost must rise); control **P03_ctrl** (each section's first line up a whole tone), unmoved at **1e-9**, as for the first form. Critical count 7 of 7 songs (p .008), power .8^7 = 0.21, counted. Out if more than a quarter of controls move.
- **B3 not read this pass** (the first form's B3 read NUCLEUS_PEAK, a different channel; neither new form claims a sign on arousal yet).
- **B1 and B4** printed and reported; channel of record for them **FIT3** (the author's named mend); FIT2 reported beside.

## Predictions
- **FIT2: passes, 7 of 7 songs, 14 of 14 copies; control 0 of 7.** Even rhythm flattens both of m2's terms, so m2 loses its spread or its order on most lines and the fit falls. The control cannot move FIT2 at all (no pitch term). Weak point: where even rhythm leaves m2 with no spread, the line reads None and drops out of the mean, which can move the song's cost either way; the first form kept its pitch term to hold such lines in.
- **FIT3: passes, 7 of 7, 14 of 14; control 0 of 7.** A whole line moved up a tone keeps its residuals exactly. Even rhythm removes two of three terms; the residual term stays, so the fit falls but less than FIT2's.
- **B1:** FIT3 and FIT2 **unsettled or out** (the first form read 8 of 11). **B4: fails** for both (the first form failed: song 70 and the Gardener original read best).

## What it cannot say
The stress marks are the engine's or the session's scansion, not a listener's; the nucleus is the default rule. A B2 pass says the mended code still sees even rhythm and ignores a transposed line; the control is satisfied by construction for both forms, so it shows only that the code does what it says. Nothing here reads listeners or ranks songs.

## Run once
If the code does not do what this file says, the first run stays of record, the fault is declared in RUNS.md, the code is mended to this rule, rerun, and both are reported.
