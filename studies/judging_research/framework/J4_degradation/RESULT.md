# J4 result: no measure we hold can tell a song from its own damage (judging research, 9 Dec 2026)

Rule file `PREDICTION.md` (3904aa47) and code `run.py` (e8562b42), both pushed before any damaged copy was read. Before the run of record,
the code was tested only with each song paired with itself (no damaged copy read). The first launch of the run of record was cut off by the
shell's two-minute limit before it wrote anything; the same committed code was relaunched in the background unchanged, and that run is the
run of record (`result.json`, `table.md`). The copies are seeded and the in-repo ones were rebuilt byte for byte, so nothing depends on which launch.

## What was read

497 pairs (a song and one damaged copy): T1's every made copy of our seven songs (197) and of the 20 real Hooktheory songs (300), 15 kinds at two
strengths. 45 measures: J1's 30 (the composite, native and read on every section, its six terms, Module 0.4's bands, self-consistency, the engine-gap
distances), J2's 8, J3's 4, and three from `whole_song.py` (the composite on each verse with its refrain, cells heard before, distinct line shapes).
Each measure was judged only on the kinds it reads (voice measures on the voice kinds; parts measures on the accompaniment kinds; k3, k4 and k11
only where the song's design makes them known answers). K = 45, alpha .00111. Power from realised N: 0.54 for the voice measures on all 27 songs
(0.42 where 25 songs have enough 8-bar windows), 0 for anything read on our seven alone.

## What came out

**Predicted:** a handful pass the floor (the composite read whole the likeliest), most voice measures weak, the bands and gap distances out.

**Came out: all 45 are out by the rule.** No measure reads a song above its damage in 60% of its pairs, and none tells more than half the songs from
their copies. The best: the `whole_song.py` composite 0.57 (our six songs only), self-consistency 0.55, CMP read whole 0.51, cells heard before 0.50,
J3's texture change 0.54 and band register change 0.64 (our seven only, 28 pairs). The composite read on every section: 0.42 (ours 0.70, Hooktheory 0.24).
The bands: 0.11 to 0.25. Exact bar copying (J2's sign): 0.05, because damage removes copying and J2 had predicted less copying to be better.

**Verdict by the rule: every measure we hold fails the floor of the plan. A measure that cannot tell a song from its own damage is out, and all of ours are.**

## Why, read from the table (readings, not verdicts)

- **Most of it is blindness, not error.** Most measures read the song without its order, so they read a song and its shuffled sections or lines
  identically: the bands tie on 200 to 226 of their 300 pairs, distinct line shapes on 237, return on 237. A tie counts against, as declared.
  Among the pairs where a measure moves at all (`ties_reading.py`, written after the run, changes no verdict), the best are right 80% to 94% of the time:
  sections inside all four bands (17 of 18), distinct line shapes (58 of 63), return (40 of 47), fit native (19 of 23), cells heard before (151 of 189),
  fit read whole (113 of 145). So a few measures point the right way when they see the damage; they rarely see it.
- **Where they see it, several point the wrong way.** Memory read whole: right in 127, wrong in 144. Spectral read whole: 109 against 112. Surprise read
  whole: 113 against 98. Even rhythm (k5) and the key word made a passing note (k10, strength 1) read as good as or better than the song to the composite's
  surprise and spectral terms and to fit (right in 0% to 15% of those pairs); only the memory terms, cells heard before and the rhythm gap see k5 (0.6 to 0.8).
- **k6, random pitch:** the measures that reward sameness (self-consistency 0.83, CMP 0.72) catch it best; the bands catch it at strength 2 (0.89 to 0.96).
  No measure rewarded the random walk's originality across the board, which was the test-songs window's worry (point 6).
- **Harmony is invisible:** no measure we hold reads the chord symbols. Every measure read every k9 copy (tonic throughout, chords shuffled) as identical
  to its song. That is the framework's harmony gap, as a number: 0 of 108 pairs.
- **Ours against Hooktheory:** most measures do better on ours (the composite whole 0.70 against 0.24) because our records carry named sections and
  longer songs; Hooktheory's clips are short and unnamed. The rule was met on neither alone.
- **The maintainer's first look (14:22) checks:** the `whole_song.py` composite puts the original Gardener above its copy in 11 of the 14 voice copies k1 to k7,
  level in 2 (k4, which moves no note the composite reads), below in 1 (sections shuffled, strength 2). The first look had 11, 1 and 2; the one
  difference is k6 at strength 1 (above here; below there), likely the key turn at bar 55, which this run does not apply (calibration tonic 5 throughout, as in J1 to J3).

## How firm, and what it cannot say

Firm as a floor: the rule needs a measure to see damage it was built to see, and none does at 60%. The voice measures had 0.54 power to pass at the
declared alpha; failing to pass is not the finding, the shares are (a measure right in 42% of pairs cannot be rescued by more songs). The parts measures
rest on our seven songs and 28 to 70 pairs. Hooktheory carries no words, stresses, parts or section names, so k4, k7, k8, k10 and k11 rest on ours alone.

What it cannot say: a pass here would have proved no ranking (Window 90). The failure says something narrower and harder: the whole-song statistics we
judge by mostly cannot see the damage a songwriter would hear at once (lines shuffled, sections shuffled, rhythm made even, chords removed), and where
they see it they are as often wrong as right. It agrees with Window 90 ("detect abnormal output and rank nothing"), and goes further: on these pairs,
they do not reliably detect abnormal output either. What the floor asks for is a measure that reads order, place and harmony, which is where J6
(events with a place, within song) and the songwriting session's rules point.

Data: Hooktheory (CC BY-NC-SA 3.0; the 20 records and their copies stay outside the repository; `result.json` holds only the measures' readings). The degradation set is the test-songs window's T1 (`studies/framework/degrade.py`, `run_t1.py`, on `luthier-v8-stage1`).

## Beside the paper (fix 970: Window 177 and 27.37 read after the run)

Window 177's bench A found the 4/4 judge's charge (the "old judge") answers damage: a tenth of the notes re-pitched, charged more 90 times in a
hundred; bars shuffled or rhythm flattened, every time. It also found the distance gate (27.37) "does not see shuffled bars at all (53 in a hundred, a
coin): nothing in it reads the order of a song's bars". J4 agrees with the second, on 45 measures and fifteen kinds of damage. **J4 did not read the
4/4 judge's charge or the distance gate**, so it cannot contradict the first: "every measure held" missed the one reading the paper found answers
damage. That reading goes to the same pairs next, under its own rule file (J4b), before J4's verdict is quoted as covering the paper's judges.
