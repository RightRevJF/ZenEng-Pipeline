# 749.300 result: the pick made by a judge of the line and the design

Rule file `PREDICTION_300_design_judge.md` (before code). Code: `lib/luthier/design_judge.py` (new); one inert line in `metre_engine.py` keeps the living builds where the spec asks. The record: `song32/third_reading.song.json`; its check: `third_reading.check.txt`; the living builds: `third_reading.pool.json.gz`; mark 1's reading: `check_300_hand_lines.json`. This reading also carries the songwriting session's corrected `parts.py` (times in eighths scaled to the record's ticks).

## Against the marks

1. **Song 32's own lines outrank the engine's, read before the judge picked:** on the 15 lines song 32 has as data, its lines score 0.716 on the line-level scores; the 1,000 living builds' same lines have quartiles 0.664, 0.686, 0.707 and a top of 0.788. Song 32's lines sit above 83 in 100 of the living builds (first reading, before the last two code changes: 88 in 100). **Met** (the mark: at or above the 75th), with the weights as first written; none was changed.
2. The judge's pick honours every row: **met, 63 of 63.**
3. The pick's cell rises with no move over a third: **missed on the first pick, met on the last.** The first judged pick's cell opened F to B-flat, a fourth. The judge scores the cell as it does any line and did not prevent it. I then kept 749.288b's `climb` on the cell beside its shape (up by a third or less, into the peak too): a rule already written, applied to the one line it was written for. The last pick's cell: **F | A G A B-flat | D D D** (song 32: F | A G A C | D D D), "took" and "gar-" on consecutive downbeats with "for" held between, as song 32's writer describes his. Verses 1 to 3 open F A G A. In Refrain 3 it is F-sharp A G A B | D.
4. On the 15 lines, range and pitches no further from song 32's than the old pick's: **met.** Range 19 (song 32: 19; the old pick 16); pitches 13 (15; 11); largest leap in a line 7 (7). With this, 749.289's mark 3 (within two) is met too.
5. Unset byte for byte (54, 55, 52, lyric 53; 76 and 77 on the 749.285 arm): **met.** The old pick reproducible with the judge off (`DESIGN_JUDGE=0`): **met.**

## What the judge did

Of 1,000 living builds it dropped 901 (a leap past a fifth or of a tritone inside a line; a returning line outside the range of the section it returns in: that second gate was added after the first judged pick put a copied refrain line a tone under Refrain 3's range, a design row). Among the 99 it scored, quartiles 0.697, 0.718, 0.730; the pick 0.778. The old charge's pick is among the dropped (a leap of a ninth in the Name's last line).

## Standing

On the events (63 of 63), on the counts beside song 32's own lines, and on the judge's ranking of song 32's lines above the engine's, the test set in `PLAN_design_layer.md` is met. That is the bar for showing the writer a page; it is not a claim that the tune is as good as song 32's. His reading, and then a blind panel, say that.
