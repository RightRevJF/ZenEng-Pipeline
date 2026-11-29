# R16-7 (the maintainer's number 749.310): the self-consistency peak as a function the design judge can call (rule file, before code)

29 November 2026, at the maintainer's 13:35 ET ask ("I1 as a function the judge can call, in a new file with its test, rule first"). Notes only; no outcome is read; nothing here edits the engine. The judging research writes the file on its own branch; the maintainer, who owns `lib/luthier/`, copies it there under his own rule file (his 13:35 post: one more score at weight 2 and the tie-break in place of the old charge).

## The function (`self_cloze.py`, one file, standard library + numpy, no file reads, no randomness)
- `score(pitches)` -> float in [0, 1], or None when fewer than 4 notes. `pitches` = the sung MIDI pitches in order (one line, or lines joined in song order).
  1. Symbols: intervals `clip(p[i+1] - p[i], -12, 12)`.
  2. Objective f(s) = mean over positions k of log2 P(x_k | both neighbours) − log2 P(x_k), every count taken from s with position k's own occurrence left out: P(x) = (U − 1 + 0.5) / (L − 1 + 0.5 · 25); P(x | a) = (B − 1 + P(x)) / (Bc − 1 + 1); P(x | a, b) = (T − 1 + P(x | a)) / (C − 1 + 1); padding None at both ends. (run 16's peak16 `cloze`, alphabet 25.)
  3. Neighbours: every note moved by −2, −1, +1, +2 semitones, one at a time, kept only where it changes the symbol sequence.
  4. Score = share of neighbours with f strictly below the song's f, ties counted half.
- `score_lines(lines)` = `score` of the lines' pitches joined in the order given.
These are exactly peak16's `i1` (run16/experiments/peak16/peak.py), lifted out unchanged.

## Marks (fixed now)
1. Equal to peak16's `i1` to 1e-12 on: song 32's 15 exact lines (0.8264462809917356, `pool32_peak.json`), the judge's pick on the same lines (0.7830578512396694), and 200 builds of the pool (every one equal).
2. Edge cases: fewer than 4 notes -> None; a constant line -> a number in [0, 1] (no error); the function reads no file and does not change its input.
3. Speed: a 150-note line scored in under 0.5 s on this machine (the judge scores about 100 survivors a song).
4. `test_self_cloze.py` runs marks 1 to 3 and exits 0 only if all hold.
