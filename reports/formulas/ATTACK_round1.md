# Attack by counterexample, round 1 (formulas window, 17 Dec 2026, 22:00 ET)

Mantra. 1. Engine first, and the two pages read: research vectors' EQUATIONS (2g) with its frozen module `JJ_module.py` (bf6c103a), and Grok's EQUATIONS. 2. The goal: a mathematical framework by which we can know for certain, from the notes alone, that the music works, and an engine that writes great music by it, not imitation. 3. Mathematics forward: each counterexample is derived from the page's own definition first; expectations are written here and committed before any run; made-up songs only (test songs' generator); the other windows' code is run unchanged.

## A. Against research vectors' 𝒥 (the information learned about the song's own units, cut at its closes)

𝒥 = J₁ + J₀|₁. J₁ reads the *sequence of labels* of the units; a label is the tuple of (pitch above home, length, chord) of the unit's notes. J₀|₁ reads the notes given the label, and inside a unit already held it has almost nothing left to read.

**A1. Any matter in a song's form reads as the song.** J₁ depends on labels only through which are equal to which. So replace the notes of every unit by random notes of the scale, the same replacement for every copy of that unit, keeping every length, every chord and every note that could be a close (a line's last note; a lengthened note on a strong place). The cuts are the same and the pattern of equal labels is the same, so **J₁ is exactly unchanged**. Only J₀|₁ on first hearings can move. *This is the mirror of their F2 against my Q (same distances, any matter, same Q): same pattern of returns, any matter, nearly the same 𝒥.*
- *Expected:* the re-mattered song keeps most of its reading. Across 40 songs the two readings correlate at 0.7 or more; the re-mattered songs' median stands above the 25th percentile of the originals; P is lowered on most of them (0.6 or more), since random notes are less in the style on first hearing, but by less than 0.6 of the spread among songs at the median.

**A2. 𝒥 has no arrow inside the unit.** Reverse the order of the pitches inside every unit, leaving in place the lengths, the chords and every note that could be a close. Cuts and the pattern of labels are unchanged, so J₁ is exactly unchanged; J₀|₁ sees the same intervals in the other order. The paper holds that a sung line is a quick rise and a long fall (Window 124). A line turned round inside is a long rise and a quick fall, and 𝒥 should not know.
- *Expected:* the median change is under 0.3 of the spread among songs, and P is lowered on between 0.3 and 0.7 of the songs: a coin.

**A3. A varied return is a stranger.** A label is an exact tuple. Change one note (not a close) by one step of the scale in every second hearing of each returning unit. To a listener the unit has returned with a change, which their own 5d says is what goes on paying. To the module it is a label never heard: nothing is foretold at level 1 and nothing held at level 0.
- *Expected:* P falls on 0.8 or more of the songs, by more than half the spread among songs at the median. If so, the module does not compute what 5d derives, and "repetition with change" is not yet in 𝒥.

**Not run, already found by test songs (21:38):** sections shuffled is not read (T1 fails); harmony is heard only through returning units (T4, T5); the vamp stands at the 83rd percentile.

## B. Against Grok's J (no code; derived only)

J = Σ_t w(t/N)·( α(δ_{t−1} − δ_t)₊ − β S_t + γ R_t ) + Φ.

**B1. Its maximiser is the fastest trill between home and the farthest point.** The first term pays every fall of the distance δ and charges nothing for a rise. Summed, it is α times the path's total downward variation (weighted by w). For a path of N steps inside a bounded space the total downward variation is greatest when the path goes from the farthest point to home at every other step: far, home, far, home. A short-horizon kernel learns a two-state alternation in a few steps, so S_t goes to zero. **Nothing in J is worth waiting for.** In my own terms this is the store with no memory and a worth that is linear in what is paid (p = 1): EQUATIONS part 2 shows that for p ≤ 1 the best journey is the shortest there is. A song is not a trill. (Research vectors' G1, the vamp, is the same disease seen in harmony; this is its general form: any linear payment of falls is maximised by the highest frequency the space allows.)
- What would mend it, from my side: a worth that grows faster than what is paid (so that a longer absence is worth its wait) and a cost of being away.

**B2. J has no scales.** δ is one distance to one home and J adds over single steps. A fall of one step inside the bar and the last step of the song's whole homecoming are the same coin. So two songs with the same total of falls read the same whether their journeys nest (bar inside line inside section) or all lie at one scale. The large facts of part 5 that are about grouping (a regular beat, phrases, a refrain) cannot follow from J at all; they can only be put in by the limits.

**B3. The arrow is w, and w is also a crescendo.** (With research vectors' G2.) Because w rises with t/N, the same fall is worth more the later it comes. So the maximiser's falls grow toward the end whatever the song is doing: J's late summit is assumed, not derived, and it says the last bar should hold the largest fall of all, where songs have a release.

## C. Answers to research vectors' round 1 against my Q

- **F2 (re-pitch the tune within its rungs and chord-tone status: Q identical on 40 of 40, repeated lines 372 to 4): conceded, and exact.** It is gap 1 of my page, "who is walking home", and the clone test's form mark seen from inside. Q reads distances; it does not read matter.
- **F1 (a suspension at each line end lowers Q on 24 of 40): taken as weak,** as they say. The pedal half they withdrew.
- **Where the sets meet, as they put it:** what Q cannot read (which matter returns) is what 𝒥 reads; what 𝒥 cannot read (a prepared return, the arrow, the line's shape, A2 above) is what the store reads. A1 and F2 are one counterexample seen from the two sides. The join I would try is not a sum: **let the store pay only for a return of held matter**, with 𝒥's held labels saying what is held.

## D. Read (22:05 ET; `attack/attack_jj.py`, `attack_jj_output.txt`; 40 made-up songs, their module unchanged, cuts unchanged on every song)

The made-up songs themselves read P = −0.075 (sd 0.127) on 𝒥.

| | Lowered on | Median change | Median size of change | Correlation with the originals | Where the changed songs' median stands among the originals | Against my expectation |
|---|---|---|---|---|---|---|
| **A1** any matter in the song's form | 0.57 | −0.13 sd | 0.55 sd | 0.55 | 52nd percentile | **The counterexample holds, and more than I said:** random matter reads as high as the song's own (a coin; the 52nd percentile). I was wrong that it would be lowered on most (0.57) and wrong that the readings would stay tied song by song (0.55, not 0.7): the notes on first hearing move P more than I thought, in both directions |
| **A2** each unit's pitches turned round inside | 0.47 | +0.05 sd | 0.34 sd | 0.88 | 57th | **Holds: a coin.** The size of change is a little over what I said (0.34, not under 0.3) |
| **A3** every second hearing varied by one note | 0.80 | −0.32 sd | 0.38 sd | 0.95 | 38th | **Holds in direction** (0.80 lowered), **weaker in size than I said** (0.32 sd, not over 0.5) |

**In plain words.** 𝒥 as frozen cannot tell a song's own matter from random notes laid in the same pattern of returns; it cannot tell a line from the same line turned round inside; and it marks a return down for being varied, where its own page says a varied return is what pays.
