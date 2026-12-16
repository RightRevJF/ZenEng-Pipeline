# P11, the stress swap, on B2: result (judging research, 16 Dec 2026, 02:17 pass)

Rule of record 46bf1c43 (`PREDICTION.md`, BENCH.md's third amendment, `../p11.py`), committed and pushed before the run. One run, `result.json`. Provenance checked before the run (`provenance_output.txt`): each of the 12 copies differs from its pin original only where P11 says (the swap: onsets only; the control: pitches only).

| | Predicted | Came out | Verdict by the rule |
|---|---|---|---|
| **STRESS_BEAT (of record), breaks** | 6 of 6 | **6 of 6 songs, 6 of 6 pairs, no ties; p .016, power 0.26** | **passes** |
| STRESS_BEAT, control (tolerance 0) | 0 of 6 | **0 of 6** (every move exactly 0) | ignores its control |
| FIT2 (reported), breaks / control | 6 of 6 / 0 of 6 | 6 of 6 / 0 of 6 | passes (decides nothing about P11) |
| B1, STRESS_BEAT / FIT2 | no claim | 7 of 11, the writer's 6: 3 / 10 of 11, 6 of 6 (FIT2 reproduces `pr03_fit23` exactly) | reported |
| B4 | no claim | fails for both (STRESS_BEAT 2 of 12 relations; FIT2 5 of 12) | reported |

Cost rises on the swap (1 − STRESS_BEAT): song 52 +0.021, 54 +0.077, 55 +0.081, 76 +0.128, the Gardener V3 +0.049, the Gardener original +0.065. The weak point named before reading (an unstressed note a whole beat long leaves both notes on a beat) tied no song; song 52, with 4 lines swapped, moved least.

**What it means.** The stress swap is a fault the stress floor sees, in every one of the six songs, and the control (unstressed pitches traded) moves it by exactly nothing. **The maintainer's condition for late-is-cheaper's fault is met: test songs may build the pairs on the swap.** FIT2 sees the same break and ignores the same control.

**How firm.** Six songs, one copy each, is the smallest set the count rule can pass (6 of 6 is the critical count; power 0.26). The control is satisfied by construction (STRESS_BEAT reads onsets and stress only), so it shows the code does what it says, not that a listener ignores the traded pitches.

**What it cannot say.** The stress marks are the engine's or the session's scansion, not a listener's. A pass on B2 says the floor sees a stress moved off the beat; it does not say a listener hears a late stress as cheaper or dearer than an early one, which is late-is-cheaper's own question. Nothing here ranks songs (B4 fails for both channels).
