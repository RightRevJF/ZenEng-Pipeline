# rule_trial: R13-2 as a gate on the engine's 4/4 builds (no outcome; the engine is not changed)
Builds: run 13's 4/4 survivors (eight songs, up to 400 a song). A build's value = median over its sections (12+ notes in the window) of the feature.
Gate A (rhythm figures come back, R13-2): keep a build if its rhythm_rep3 ≥ the real 4/4 clips' 25th percentile.
Gate B (fewer repeated notes): keep a build if its unison_share ≤ the real clips' 75th percentile.
Readouts for each gate, kept against all: share kept per song; realness (a model trained on real clips and the other seven songs' builds, scoring this song's builds; run 13's recipe) median shift; medians of unison_share, top_pc_share, phrase_notes, phrase_range, rhythm_rep3 (the features a gate does not use show whether one fix drags others along).
Predictions: P1 gate A keeps at least 10% of builds in at least 6 of 8 songs. P2 gate A raises median realness by at least 0.5 log-odds. P3 gate A moves phrase_notes toward the real median (it is not used by the gate). P4 gate B keeps at least 10% in at least 6 of 8. P5 gate B raises median realness by at least 0.5.
What a gate trial can say: whether the pool already holds builds that meet the rule, and what else changes when they are chosen. It cannot say the songs are better.
