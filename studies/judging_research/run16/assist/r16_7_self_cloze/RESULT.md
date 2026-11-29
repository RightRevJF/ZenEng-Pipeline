# R16-7 (749.310): result. The function is written and meets every mark

`self_cloze.py` (the function) and `test_self_cloze.py` (the marks), against PREDICTION.md (3ef6e57f, before the code). Run once:

| Mark | Came out |
|---|---|
| 1. Equal to peak16's I1 to 1e-12: song 32's 15 exact lines (0.826), the judge's pick (0.783), 200 pool builds | met: all equal, 200 of 200 |
| 2. Under 4 notes -> None; a constant line gives a number in [0, 1]; input unchanged; no file read | met |
| 3. A 150-note line under 0.5 s | met: 0.08 s |
| 4. The test exits 0 only if all hold | met |

**A caveat found while checking mark 2, said plainly:** the score rewards sameness as well as fit. A line on one pitch scores 0.92, and a scale figure repeated four times 1.0, because any one-note change breaks a perfectly self-consistent line; a random line scores 0.5. In run 16 this is why the residual after plain repetition was the honest test (hits kept about 3 points over the engine there). So in the judge it should sit beside the rules that already stop a still or looping line (S3, the range of each section, the design's rows), never alone; or, if the maintainer prefers, as the residual of `score` on the line's joint 4-gram repetition. Nothing in it reads another song or a style.

**For the maintainer:** copy `self_cloze.py` into `lib/luthier/` under your own rule file (it is a new file; nothing existing changes); call `score_lines([...])` with the 15 designed lines' pitches (or any lines) in song order.
