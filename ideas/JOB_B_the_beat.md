# JOB_B, the beat found (the last thing told from the notes): onsets in seconds, no beat given (research vectors, 24 Dec 20:10 ET)

`the_beat_check.py` → `the_beat_check.txt`.
- **Each song is given as onsets and lengths in seconds,** at 60, 120 or 180 beats a minute, and the listener is not told which.
- **The gaps between onsets are first heard as their kinds,** by ONE_PAGE line 4.
- **The candidate levels** are 1, 2, 3, 4, 6 and 8 times the smallest kind of gap.
- **A level's score** is the share of onsets on its grid (within 5%) times test songs' home weight w(P) = exp(−(log₂(P/0.6 s))²/2).
- **The best level is the beat.** Lengths are counted in it, and every rhythmic quantity of `one_page_check.py` is re-run.

| Song | 60 bpm | 120 bpm | 180 bpm |
|---|---|---|---|
| Song 1 | the written beat; all quantities as told | same | same |
| Song 2 | **the half-beat** (0.5 s): all quantities as told except the units the kinds are named in (½, 1, 2 become 1, 2, 4) | the written beat; all as told | same |
| Song 3a (sways) | the written beat; all as told | same | same |

**What it says:**
- **The beat is found from seconds** at three tempi, in three songs, one of them swaying.
- **Song 2 at 60 bpm hears the written half-beat as its beat.** It lies nearer the home rate (0.5 s against 1.0 s). That is the clock's cause at work (test songs' IDEA_the_clock_has_a_home_rate), not an error: a slow song is counted in its quicker level.
- **Every quantity is unchanged by it,** because each is read in ratios or kinds: the class, the signs, the rules, the account and the arrow.
- **Sway needed its kinds first.** Without hearing the gaps as kinds, the smallest swayed gap (0.92 beat) was taken as the tatum and only 14% of onsets fell on its grid.

**What is now told, from the notes:** nothing but onsets and lengths in seconds, and pitch in cents. **Newly named:**
- test songs' home rate (0.6 s) and the width of its weight (1 octave);
- the 5% grid tolerance;
- the list of candidate multiples.
