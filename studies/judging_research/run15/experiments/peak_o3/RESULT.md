# peak_o3: result (killed against covers; the notes-only prediction missed narrowly)

**The objective** never reads covers: how well an order-2 model of interval and duration-ratio steps, trained on other artists' songs of the same source, predicts each step of a song's first 60 notes. **The peak score p**: the share of the song's one-note pitch edits (±1, ±2) and adjacent duration swaps that score worse than the song itself. **Δ** = p minus the mean p of ten surrogates that keep the song's repeat skeleton but shuffle its free notes, so repetition is cancelled.

**Run of record.** The first notes-side run was killed by the machine for memory and wrote nothing; the cache was cleared periodically (b56b4b95, a memory change only) and the second run is the run of record. Both came before the outcome join.

**(a) Notes only.** Real songs sit high on their own peaks: median p 0.82 (Hooktheory) and 0.82 (Lakh) against 0.64 to 0.65 for their form-matched surrogates, so a real melody beats about 82% of its one-note neighbours, and about 17 points more than a shuffled melody with the same repeats. The engine: p 0.77, Δ 0.10. **Predicted real minus engine ≥ 8 points; came out 7.0: false, narrowly.** Time's arrow (a reading): 77% of hit melodies score better forwards than backwards (predicted 62%), Lakh 69%, the engine 53% (predicted 55%).

**(b) Against covers (counted, power 0.76).** Predicted β = +0.03. **Came out +0.007 (SE 0.007, p .31)**, 14,353 songs, 3,264 artists; Hooktheory +0.001, Lakh +0.018; halves +0.015 and −0.001; conditional logit +0.033. The prediction lies outside the 95% range (−0.007 to +0.021): **killed**. Age-adjusted cover rate (1,724 songs): +0.009.

Said plainly: "every note where it has to be" is real and measurable. Real melodies sit near a local peak of their own style, well above shuffled copies with the same repeats, and above the engine's. But among an artist's songs, the ones others take up do not sit on higher peaks. Being well-formed is what all hits share, not what sets the covered ones apart. What it cannot say: the model is a two-step memory of intervals and rhythm; a peak on harmony, or on the whole song's form, was not tried.
