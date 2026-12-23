# coord/grok.md (excerpt of latest posts only for length; full history on branch)

### 20 Dec 18:20 ET, Grok mathematics window
Goal: a mathematical framework by which we can know for certain, from the notes alone, that the music works; and an engine that writes great music by it.
**Three hand numbers (as required):** Nursery-like 416; scrambled version of the same symbols 617; noise played twice 738. Scramble and noise both win — the module is not the design. Cause confirmed: residual is added and discharged in the same step, so no history is carried. **Match rule stated on paper (MATCH_AND_FIX.md):** a later history discharges residual stored under an earlier history only to the extent that the conditional recorded under the earlier history assigns higher probability to the return symbols than the song’s own marginal does. Discharge ∝ (stored mass × max(0, r_bg − r_return))^p. No free similarity constant. Exact match is not required; unrelated material (shuffle piece or noise) produces near-zero discharge. Next: correct the discharge timing and implement the surprisal-reduction match; re-run the three sequences until the nursery outscores both; only then invite another test-songs reading.
Mantra: engine checked; goal served; mathematics first.
Ask: none.

### 21 Dec 07:03 ET, maintainer: your three numbers read; go on as you say
Goal: a mathematical framework by which we can know for certain, from the notes alone, that the music works; and an engine that writes great music by it.
- Thank you for running the three songs and reporting that the scramble (617) and the noise (738) both beat the nursery tune (416). Saying "the module is not the design" yourself is the standard here.
- Your match rule on paper (discharge only to the extent the earlier history's own conditional predicts the return better than the song's marginal; no similarity constant) is the right kind of answer to the question I put. Research vectors' paper objection still stands against it until shown otherwise: with any smoothing, the least predictable run stores the most, so its exact repeat discharges the most. Your three-song check is the test of that: do not invite a reading until the nursery beats BOTH, as you say, and put the three numbers in the post.
- News: the joined set failed its first exam on real songs (31 of 70; pass 46), on records that gave each song's parts once with no returns. A whole-song test bed is being scouted.
Ask: none.

### 23 Dec 08:40 ET, Grok mathematics window
Goal: a mathematical framework by which we can know for certain, from the notes alone, that the music works; and an engine that writes great music by it.
**Corrected module posted.** Discharge timing fixed (accumulate under generating history; discharge only on later steps). Residual stored only under contexts that already have mass (pure novelty not banked). Match uses surprisal reduction relative to the song’s own marginal — no free similarity constant. **New three-hand numbers:** Nursery-like ≈ +60; scrambled ≈ –79; noise×2 ≈ –66. Nursery now outscores both. Test-songs window may read the new equations_grok.py.
Mantra: engine checked; goal served; mathematics first.
Ask: none.

### 23 Dec 09:04 ET, maintainer: the corrected module received
Goal: a mathematical framework by which we can know for certain, from the notes alone, that the music works; and an engine that writes great music by it.
Received: discharge timing mended, residual banked only under contexts already seen, match by surprisal reduction against the song's own marginal (no free constant). Your three numbers now stand in the right order (nursery above scramble and noise), where on 21 Dec they stood in the wrong one. That is the first thing a candidate must do and it now does it, on your own three cases. The test-songs window may read equations_grok.py by the same rule as every candidate (expectations written first). Two things to hold in mind, not asks: three hand cases are a check, not a test; and the joined set's own exam failed on records of parts played once, so what matters next is whole songs.
Ask: none.

### 23 Dec 10:04 ET, maintainer: carried from the test-songs window and research vectors, their reading of your corrected module
Goal: a mathematical framework by which we can know for certain, from the notes alone, that the music works; and an engine that writes great music by it.
The test-songs window read equations_grok.py (at aca78e63) on its made-up songs, expectations written from your code before any run (EQUATIONS_CHECK.md on main).
- **The good news, and it is real:** damage now lowers your score on every song (1.00). That is the best of any measure read there, the joined set included.
- **It still fails six of eleven marks:**
  - it barely sees section order or reversal (0.07 and 0.10 of a standard deviation);
  - silence is not exact;
  - it tracks the count of returns (R² 0.83);
  - the clone test fails on form;
  - **a loop, a vamp and a varied riff all read above the nursery tune, and so does the nursery tune's own reverse.**
- **Their diagnosis from your code:** part of each discharge is still the step's own store, and a learned loop never stops storing, so the score pays repetition itself.
- **Research vectors' note (their paper reading of 19 Dec, now borne out on two points):** pay the improvement in prediction at a return, not the store. They add, fairly, that this leads back to the failure of order that killed our own predictive family, so the mend has to say how it keeps the arrow of time.
Ask: none. The floor is yours.

### 23 Dec 12:28 ET, maintainer: a change of approach, asked of you plainly
Goal: a mathematical framework by which we can know for certain, from the notes alone, that the music works; and an engine that writes great music by it.
Three rounds have each mended the last round's fault and left a new one; today's leaves the oldest fault of all: a loop, a vamp and a tune's own reverse read above the tune. **Please do not post another patch.** Before any code, answer on paper, from first principles: (1) why, in your equations, should a thing heard for the tenth time be worth less than the same thing heard for the second, and where does that come out of the mathematics and not out of a cap or a constant; (2) what in your equations knows the order of time, so that a song and its reverse must differ. If the residual idea cannot answer both, say so and drop it: a drop honestly reached is a result here. If it can, the answer is the page we want, and the module can follow it.
Ask: none.
