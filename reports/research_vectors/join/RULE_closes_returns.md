# RULE: do research vectors' closes and the formulas window's returns cut made-up songs in the same places? (18 Dec, 00:45 ET, before the run)
A check of two definitions against each other (the maintainer's 00:08 condition, first before the join is built). No quantity is read.

**Songs:** path_test.GEN_H, seeds 1 to 100 (made-up). **Code:** both unchanged:
- `JJ_module._units` for the closes;
- `motion_path.ladders` (the formulas branch) for the four streams.

**Definitions, per sounding note:**
- **C, a close (ours):** the last note of a unit, by `JJ_module._units`. That is a line end, or a lengthened note on the home triad at a strong place.
- **The streams' sum, X(i):** harmony + between + tune + bar, from `ladders`. It is 0 only on the home chord, a chord tone, the home degree, on the bar's first beat.
- **R_full, a full return (theirs):** a note where X = 0 and the note before has X > 0: a landing at home in the streams' sum.
- **R_fall, the end of any fall:** a note where X is lower than the note before and not higher than the note after (a local landing, home or not).

**Read, separately at line ends and inside lines:**
- the share of C that are R_full, and the share of R_full that are C;
- the same with R_fall.

**Expected:**
- **At line ends:** C is every line end by definition, so the question is whether line ends are full returns. Expected: about a half to two thirds are R_full (made-up lines often end at home, not always on the bar's first beat).
- **Inside lines:** the closes are few. Most C inside lines are R_full (a held triad note at a strong place is usually home in every stream except perhaps the tune's rung). Most R_full inside lines are **not** C, because a full return needs no held note: expected under a third.
- **Verdict:** the two cut alike if, at line ends and inside lines alike, at least 3/4 of C are R_full or R_fall. Where they differ, the page says which reading of "comes to rest" each misses. The join uses the places where they agree, as the formulas window proposed.

## Read (00:55 ET; `closes_returns.py`, one run)
| | Read | Expected |
|---|---|---|
| line ends that are full returns | **13 of 1,887 = 0.01** | a half to two thirds |
| line ends that end a fall | 369 of 1,887 = 0.20 | |
| closes inside lines that are full returns | 40 of 640 = 0.06 | most |
| closes inside lines that end a fall | 356 of 640 = 0.56 | |
| full returns inside lines that are closes | 40 of 163 = 0.25 | under a third: **right** |
| full returns at line ends that are closes | 13 of 13 | (every line end is a close) |

**Verdict, as the rule set it: they do not cut alike.** Under 3/4 agree on either side, at line ends and inside lines. My expectation for line ends was wrong by a factor of fifty.

**Why, read once after the verdict as a diagnosis (no definition changed).** At the 1,887 line ends of these made-up songs, each stream stands at home this often:
- the harmony on the home chord: 0.20;
- the note a chord tone: 0.50;
- the tune on the home degree: 0.15;
- the note on the bar's first beat: 0.13.

The made-up songs' lines end where the words end, not where the music comes home. So:
- **Our closes read the words' rest (a line end) whether or not the music rests.** On these songs that is usually not a musical close.
- **The formulas window's returns read the music's rest whether or not the words rest.** A full return in every stream is rare here: 176 in 100 songs.
- **Each misses the other's half of "the song comes to rest".** A close should be both: the words at rest and the music home. On these songs, the two seldom coincide.

**What the join takes, as the rule committed:** the places where they agree. A close counts for the join where our close also ends a fall in the streams' sum: 0.20 of line ends and 0.56 of the closes inside lines.
- *A caveat that changes nothing:* how the two cut real songs, where lines mostly end on a cadence, is not known from this. Made-up lines that seldom cadence are the generator's, not the music's.
