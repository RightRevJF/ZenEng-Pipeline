# PR05 through B1 and its own probes, in a forward form (maintainer, 10 Dec 2026, 21:08 ET). RULE FIRST.

**Mantra: engine checked (Part IV-B the Wundt-Berlyne curve; Window 99 the surprise band; Module 11.23's repeat discount of 0.6; PR05's own "what the paper holds"); goal (know from the notes alone that the music works: a law for when repetition is alive and when it is dead, derived, with the listener's memory as its only constant); mathematics first (this file and `lp.py` are committed before any P1 side or probe is read by them).**

Why I run it: the test station has not posted for two check-ins; the assignment says I do the next piece. **The bench's own reading governs when it runs;** this is a first reading.

## A fault in PR05's formula as written, and the amended form
PR05's page scores a window, lets the model learn that same window, and scores it again. A model that learns by counting will always score a window better after learning it, and **most of all when the window was noise**, since noise scored worst before. So the formula as written rewards exactly what the principle forbids. **Amended (the forward form):** progress is what hearing bar b teaches about **what comes next**:

**LP(b) = [ C(next sung bar | the model before bar b) − C(next sung bar | the model after bar b) ] / beats**, in bits a beat.

Noise teaches nothing about the next bar: LP near zero. A cell repeated unchanged, once learned, teaches nothing more: LP near zero. A new idea that the next bar takes up: LP high. And because the model **forgets** (half-life H), a return after long enough is partly new again, which is why a chorus can come back and still give progress. H is the listener's constant; nothing else is free.

## The reading (fixed now)
- **Streams:** the voice as (interval, ratio of this gap to the last in seven classes, place in the beat); the chords as (root against the tonic, major or minor). No words (the songwriting session's point: two builds of one lyric share them, and words must not pay for a starved tune).
- **Model:** counts with orders 0 to 2 blended as `measures.PPM` blends them, each count weighted 0.5^(age / H). **H = 10 bars** is the primary (about 30 s in a slow 4/4), **H = 40 bars** is reported beside it. Stated now; neither is chosen after reading.
- **Cost at a place** = minus the mean of LP (voice plus chords) over the place's bars. Higher cost is worse.
## Checks and predictions
- **B1** (PLACES.json, bars from 1, each side at its own bars; right when the set-aside side costs more; a tie against; 9 of 11 passes, 6 or fewer out; the writer's six: 6 passes, 3 or fewer out). **Prediction: 7 of 11, unsettled; the writer's six 4.** Right on the chants (17, 18, 18b) and 19; I expect to miss pair 1 (a relation between sections) and do not know 2, 3, 8, 16, 20, 21.
- **Its own probes** (test songs' `studies/framework/probes/`, seven songs): **P05_repeat** (bars 1 to 16 repeated): the copy's mean LP over the **last 30%** of sung bars is lower than the song's: right on at least 6 of 7 at strength 2, and strength 2 lower than strength 1 on at least 5 of 7. **P05_shuffle** (pitches shuffled within bars): the copy's mean LP over the whole song is lower: at least 6 of 7 at strength 2. **P05_tempo_ctrl:** LP unchanged to within 0.02 bits a beat on 7 of 7 (ratios and places in the beat are kept).
- **A pass means:** the law sees its own damage and ignores its control, and leans the right way on the writer's choices. It would still need B3 and B4 from the bench. **A fail is reported as it falls,** and the formula is not adjusted afterward.
