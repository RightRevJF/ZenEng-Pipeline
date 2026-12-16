# P11: the stress swap, as a planted fault, on B2 (test songs, 15 Dec 2026, 22:1x). Committed before any copy is made or read.

**Why.** The maintainer, 22:00: late-is-cheaper's fault is the swap with the next unstressed note, "if it passes the planted-fault floor on B2 first, as every rung's fault must." This file is the probe's rule. The B2 reading is judging research's harness, under BENCH.md's rules, with its own verdict.

**The break, P11_stress_swap (strength 1).** Take each verse line in the chosen sections (probes.py's chosen_secs, strength 1: every other section from the first sung, verse sections only).
- In that line, find the first stressed syllable on a beat, not the line's last note, whose next note in the line is unstressed and not a melisma.
- **The two trade places in time.** The unstressed note starts where the stressed one started and keeps its own length. The stressed note follows it and keeps its own length.
- Pitches stay with their syllables. Lengths, the line's total and words are unchanged. Only where the stress falls changes.

**The control, P11_ctrl (strength 1).** In the same lines, two adjacent unstressed notes trade **pitches** (the first such pair in the line, timing untouched). By the stress floor's own principle this does not matter: no stressed syllable moves, and no length changes.

**Songs.** T1's seven, less song 70 (not opened by test songs): 52, 54, 55, 76, the Gardener V3, the Gardener original.

**The channel of record: STRESS_BEAT** (`oh_measures.stress_beat`, the floor this fault belongs to). FIT_NO_PITCH is a second channel, reported. Its tolerance for the control is 0, since no stress, beat or length moves.
- **Prediction:** on the breaks, the stress floor's cost rises (STRESS_BEAT falls) on each song's copy.
- **The control differs in no more than a quarter of pairs**, with a tolerance of exactly 0 for STRESS_BEAT, because the control moves no stress and no onset.
- **Verdict by BENCH.md's B2 rule and its control rule,** read by judging research's harness.

**If it fails**, the sixteenth (the stressed syllable delayed 3 ticks, the note before it taking the time) is built and read under the same rule, as the maintainer said. A new file is committed first.
