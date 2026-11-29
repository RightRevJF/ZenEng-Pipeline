# universals16: three laws on where repeats go, on hit melodies (no outcome)

Written before any value below is computed on hits this pass (the Listener looked only at engine builds; the Geometer saw rp_ioi_same on 4,000 real clips, real 0.50 against engine 0.33, which is the first term of U1, said plainly). Judge: Hooktheory (the sung line); Lakh is a replication with no vote; the engine (fresh builds, seeds 2600 + song, 150 a song) is read beside each law.

**Melodies** (notes16.py, run 15's notes15 recipe): Hooktheory, per within-artist song the clips' notes in clip order, each clip re-zeroed and placed after the last; beat_sec = the median clip beat period; songs with beat_sec 0.3 to 1.2 s. Lakh: the first listed file's skyline (first 400 notes), beat_sec = 60 / median tempo. Engine: whole builds, beat_sec = 60 / bpm. Every law uses the song's first 60 notes (songs with fewer are dropped). Phrases cut as run 15's L1: a phrase ends at a silence of 0.3 s or more, or at a note at least 1.5 × the song's mean duration (that note ends the phrase); phrases of 2+ notes.

| Law | Measure | Held if (Hooktheory) | Killed if |
|---|---|---|---|
| U1 repeats chant | chant (as chant16) on the first 60 notes; song median over songs | median in +0.04 to +0.20 (predicted +0.12) | median below +0.04 |
| U2 a figure returns within a memory span, in seconds | figure at note i = (3 intervals from i, the 2 IOI ratios IOI[i+1]/IOI[i], IOI[i+2]/IOI[i+1] rounded to 0.01); lag = seconds from the onset of its most recent earlier exact copy to its onset; song value = median lag; slope of ln(song median lag) on ln(beat_sec) across songs, OLS with a 95% interval, in each half of songs split at the median beat_sec | the slope's 95% interval excludes 1 in both tempo halves (a law in seconds, not bars) | the interval contains 1 in either half |
| U3a heads repeat, tails move | consecutive phrase pairs with 4+ notes each: head match = the first two intervals equal; tail match = the last two intervals equal; ratio = pooled head matches / pooled tail matches | ratio at least 1.5 | ratio under 1.2 (between: unsettled) |
| U3b repeats sit early in a phrase | for each same-pitch step inside a phrase of 4+ notes, position = (step index within phrase) / (phrase notes − 2); mean over all such steps, pooled | 0.45 or less | above 0.47 (between: unsettled) |

Readings (not verdicts): U2's median lag in seconds and the share of copies within 4.8 s (the 2.4 s was fitted to run 15's seen 2.3 s phrase, so it is not a prediction); each law on Lakh and on the engine; U3 with the word-setting caveat (pickup words favour phrase heads; the engine's rhymed line ends favour tails).
