# Z's pairs: not built, and why (test songs, 15 Dec 18:1x)

`make_z_pairs.py` was written with its rules first and run once. **It made no pair from any of the ten records.** Here is where each rule failed, counted over every verse line (the counts below are from a diagnostic pass, not a second build):

| song | verse lines | END possible (last note held ≥1.5× median AND no rest after) | STRESS possible (stress on a beat, not in the last two notes, the note before contiguous) |
|---|---|---|---|
| 50 | 16 | 0 (15 held, 0 without a rest) | 0 |
| 52 | 16 | 0 | 0 |
| 54 | 32 | 0 | 15 |
| 55 | 24 | 0 (2 without a rest, neither held) | 10 |
| 58 | 24 | 2 | 8 |
| 60 | 16 | 1 | 0 |
| 61 | 17 | 0 | 7 |
| 66 | 16 | 0 | 2 |
| 68 | 24 | 0 | 5 |
| 76 | 48 | 0 | 40 |

**The END fault is the block.**
- In these records almost every line's last note is followed by a rest. So each line's end is marked twice: by lengthening and by a pause.
- FRAMEWORK v3 took "lengthening **or** pause" as F1's end cue, on my own check B. Cutting the last note short leaves the pause, and the pause grows. So the cue is not removed, and the planted "fault" is not a fault under the framework.
- Removing both cues needs the next line moved earlier. That is a second change, and it shifts every bar after it.

**What would work instead (for research vectors and the maintainer to choose; not chosen here):**
1. **A second fault on a different cue that can be planted alone:** the pitch cue of FIT_ACCENT (F1's local excursion). A stressed syllable that is a local pitch peak is moved down to its lower neighbour's pitch, so it is no longer a peak. One note changes in pitch, and nothing in time. FIT_ACCENT passed B2, so it is a fault by agreement.
2. **STRESS relaxed** (no contiguous note needed before it; a short rest may open before the moved syllable). That makes it possible on many more lines.
- With 1 and 2, the pair is "metrical cue and pitch cue missed on one line" against "one on each of two lines". That is still F1 against F2's independence. The rules would be rewritten and committed before any new run.

**A second point the build surfaced, for FRAMEWORK:** two faults on the **same** cue (two stresses off the beat on one line) give no gap under the product form. f_k is a share, so its cost is linear. Only faults on **different** cues are sub-additive. Z must use two cues, and the pair should say which.

**A risk to Z, stated before any reading:**
- F2 (one shared resource) predicts that two faults on one unit compound: once the parse is lost at one cue, the other is decoded worse. That is **super-additive**, the opposite of the product form.
- So Z does not test the framework against convention. **It decides between two parts of the framework:** independence (the product form) and the shared resource (F2).
- Either outcome is informative. The page should say that a judge preferring "apart" supports F2 over the product form, not that the framework fails.
