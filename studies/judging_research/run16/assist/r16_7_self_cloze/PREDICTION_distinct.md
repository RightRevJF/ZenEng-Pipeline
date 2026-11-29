# R16-8 (under the maintainer's 749.303): distinct(lines, pool_lines), beside the self-consistency score (rule file, before code)

29 November 2026, at the maintainer's 14:27 ET answer ("yes to both: distinct(lines, pool_lines) beside the self-consistency function in your new file, rule first; I copy them in under 749.303"). Notes only; no outcome; no other song read: the pool is the engine's own builds for the same lyric and design. Nothing here edits the engine.

## The functions (added to `self_cloze.py`; nothing else in it changes)
- `line_distance(a, b)`: a, b = pitch lists; intervals `clip(diff, -12, 12)`; Levenshtein distance between the two interval sequences (unit costs) divided by the longer length; 0.0 when both are empty.
- `distinct(line, pool_lines)`: mean of `line_distance(line, q)` over the pool lines q (the same line in other builds); None if `pool_lines` is empty.
- `distinct_song(lines, pool)`: `lines` = {line key: pitches}; `pool` = {line key: [pitches of that line in each other build]}; the mean of `distinct` over the keys present in both; None if none.
These are exactly `run16/assist/distinct_coherent.py`'s `lev` and `distinct`, lifted out.

## Marks (fixed now)
1. On the fourth reading's pool, with distinct_coherent.py's seeded samples (80 others a build), `distinct_song` equals that script's `distinct_all` and `distinct_15` to 1e-12 for the first 100 builds and for song 32's lines.
2. Properties: `line_distance(a, a) == 0`; `line_distance(a, b) == line_distance(b, a)`; values in [0, 1]; a transposed line has distance 0 (intervals, not pitches).
3. Speed: one build's `distinct_song` against 80 others on 33 lines under 1.0 s on this machine.
4. The existing marks of PREDICTION.md (self-consistency) still hold.
5. `test_self_cloze.py` runs all of the above and exits 0 only if all hold.
