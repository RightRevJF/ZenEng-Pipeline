# JOB_B, the frame found (the lack after the ear): pitch classes as peaks at the ear's 20 cents (research vectors, 24 Dec 19:30 ET)

`the_frame_check.py` → `the_frame_check.txt`.
- **The songs are given in cents,** not scale steps: a made-up reference pitch, with every note sung within ±12 cents.
- **The listener folds octaves** and takes the pitch classes as the peaks of the heard spread, each value blurred by 20 cents. This is the same peaks test as JOB_B_exactness, at test songs' tolerance.
- **Each note becomes a step on the frame it found.** The ear prices intervals in cents by K₀.

| Song, frame it was sung in | Classes found | Gaps found (cents) | Steps recovered | Rest; last note | Mean ear cost against the rest |
|---|---|---|---|---|---|
| Song 1, major | **7** | 108 192 192 107 200 202 198 | **exactly** | written 3; written 2 (off) | 4.54 bits |
| Song 2, major | **7** | 108 200 192 98 198 214 190 | **exactly** | written 1; on it | 4.20 bits |
| Song 1, seven equal steps (171 cents) | **7** | 164 163 178 172 174 170 180 | **exactly** | written 3; written 2 | 4.80 bits |
| Song 2, seven equal steps | **7** | — | **exactly** | written 1; on it | 5.09 bits |

**What it says:**
- **The frame is found from the notes,** whatever it is. Seven classes in both frames, the steps exactly as written, and the same rests and endings as JOB_B_the_ear.
  - A song uses only the classes it sounds. Song 2 in the major frame happens to sound all seven.
- **The ear then tells the two frames apart, where the steps cannot.**
  - The same notes cost more sung in seven equal steps: song 1 costs 4.80 bits a note against 4.54, and song 2 costs 5.09 against 4.20.
  - The equal frame has no exact fifth (its nearest is 695 cents) and no simple thirds.
  - Every rhythmic and grouping quantity is identical between the two frames, as it should be.
- **The mean costs here differ a little from JOB_B_the_ear** (4.54 against 4.28 for song 1). The ±12 cents of singing moves some intervals to a different nearest ratio within the 20-cent tolerance. The figures here are the ones from cents.

**Now told, from pitch:** only that octaves fold, plus test songs' 20 cents and K₀. **The major scale is no longer told.**
