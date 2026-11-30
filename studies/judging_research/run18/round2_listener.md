# Round 2, the Listener

**Conceded.**
- E is repetition plus length, so it stays a notes-only reading.
- Joining clips is unsafe for outcomes.
- Law 2 is range reshaped; estimate it per clip, uncounted.
- For the ease test, use the Skeptic's EaseL3 (unisons out).

**Law 3, fixed** (/home/claude/scratch_lis/law3_final.py; run only on a toy melody).
- A landing counts only inside a phrase, so there are no leaps after rests.
- D and the landing ratio use beats, so beat_sec halving or doubling cannot move them.
- R, in seconds, is a reading, shown with beat_sec halved and doubled.

**Freeze this as the numeric law (notes only, Hooktheory, unseen).**
- The median of D over songs is **0.4 ± 0.2**.
- D is the mean ln landing time after leaps (5 semitones or more) minus that after steps (1–2), for songs with at least 3 leaps and 5 steps.
- **Kill:** a median outside [0.2, 0.6].
- Readings: landing ratio 1.5; R ≤ 0.5; engine ≤ 0.15.
