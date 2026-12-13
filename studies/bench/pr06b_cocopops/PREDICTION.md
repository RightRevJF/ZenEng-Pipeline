# PR06b's B3 on CoCoPops: a refrain after a higher section, open against closed (rule file; judging research, 13 Dec 2026, 18:17 pass)

**Mantra: engine checked** (PR06b's page, `reports/research_vectors/principles/PR06b_a_refrain_after_a_lift.md` on research-vectors at 5e8440dd; PR06's bench reading and its CoCoPops run, `../pr06/`, `../pr06_cocopops/`; J6's parse, `studies/judging_research/framework/J6_moments/run.py`, unchanged; `../BENCH.md` B3); **goal** (know from the notes alone that the music works: does a refrain after a higher section that ends open keep its height in the ear, and one after a section that ends on I sound let down?); **mathematics first** (the page's derivation and prediction were written before any song was read; this file fixes the reading, the power and the verdict before `run.py` has read any song by PR06b, and before any rating is joined).

The maintainer's posts of 13 Dec 12:10 and 15:45 ask for PR06b's B3 after PR10, on data already held, **power read first; under 0.2 it is a reading only, said before the run.** CoCoPops is the clone outside the repository (Computational-Cognitive-Musicology-Lab/CoCoPops, CC BY-NC 4.0; re-cloned 13 Dec 2026 at depth 1, the same corpus the bench has read since 10 Dec). Nothing from it is copied into the repository.

## What this window knows before the run (said plainly)
PR06's B3 on CoCoPops (11 Dec) read FL at refrains' first two bars and was below power (0.10), slope +0.074. That used every refrain; this test reads only those after a higher section, split by the section's last chord. No count of such refrains, no last chord and no rating has been read for this test.

## The reading, exactly (the page's B3 prediction; every choice it leaves open is fixed here)

**Songs:** every `*.varms.hum` file that J6's `parse` reads with at least two notes (`words_and_stress` and `features` as J6, unchanged). **Sections:** J6's instances (`S["insts"]`, in bar order) and labels; a **refrain** is an instance whose label starts with "chorus" or "refrain" (as `pr06.felt_cc`).

**For each refrain R** after the song's first instance, L is the instance just before it.
- **Height:** the median midi of all sung notes in an instance's bars (J6's `info[iid]["med"]`, "median sung pitch" as the page writes). An instance with no sung note has none.
- **L is higher** when both have a height and h(L) ≥ h(R) + 2 semitones.
- **L's last chord:** the last chord of J6's harmony spine (`S["chords"]`, Roman numerals) whose bar lies in L's bars; if L has none, the last chord before L's last bar ends. **On I** when its degree is 1 with no accidental (I or i). No chord at all: R is not grouped.
- **OPEN:** L is higher and its last chord is not on I. **CLOSED:** L is higher and its last chord is on I. Every other refrain is **ordinary** (it serves only as another refrain to compare against).

**Response, by rater** (each of the four raters and their mean): arousal z-scored within song over J6's analysable bars (`bars[b]["ok"]`: ratings held, time 15 s or later); a refrain's value is the mean of that z over its first two bars that are analysable (none: the refrain is not read). For a grouped refrain, **d = its value − the mean value of the song's other read refrains** (all kinds); a refrain with no other read refrain in its song is not counted. **Song-level:** where a song has more than one refrain in a group, its d's are averaged, so each song counts once per group.

## The tests (K = 2, alpha = .025 each)
1. **OPEN not lower (non-inferiority at −0.05 sd):** the mean of the songs' d on the mean of raters, one-sided t on N − 1 degrees of freedom against −0.05; holds when (mean + 0.05) / SE gives p below .025.
2. **CLOSED lower:** the same, one-sided against 0; holds when the mean is below 0 with p below .025.
3. **The page's kill (a sign rule, not counted in K):** the split is wrong if the OPEN group's mean d is at or below the CLOSED group's.

**Power, from realised N, before any rating is read** (the `--dry` pass counts the groups from notes and chords only and computes power; its output is committed before the run): SE = 1.0 / sqrt(N songs in the group) (the sd of d across songs taken as 1 sd of arousal, fixed now), against an effect of **0.25 sd** (the page names no effect size; 0.25 is a modest one, fixed now; the page's margin of 0.05 is far smaller than any effect these groups could see). Power = Φ(0.25 / SE − z(0.975)). **A group at power under 0.2 is a reading only:** its test is not counted, and the kill is not applied unless both groups reach 0.2. At an effect of 0.25 a group needs 21 songs to reach 0.2, and **I expect both groups to be well under that** (PR06 on CoCoPops found few refrains after a higher section); if so, this whole run is a reading, and it is said so here, before the run.

## Predictions (written before any reading)
- **Counts:** OPEN about 5 to 20 songs, CLOSED fewer (popular songs' bridges and pre-choruses mostly end open, on V or IV); both under power 0.2.
- **Direction (held weakly, a reading only):** the page's sign: OPEN's mean d above CLOSED's. I give it no better than even odds: PR06's own refrain slope was below power, and a two-bar arousal reading after a high section is moved by loudness and density as much as by height.

## Reported (decides nothing)
Each rater's mean d per group; the number of refrains and songs per group; the ordinary refrains' count; each grouped refrain's song, label, h(L) − h(R), L's last chord and d on the mean of raters.

## What this cannot say
About 100 songs; few refrains in either group; ratings of arousal by four people on recordings, so loudness, density and production move them as much as the notes. The split by last chord and median height is the page's simple form, not PR04's tension, which this does not compute. Run once; if the code does not do what this file says, the first run stays of record, the fault is declared in `RUNS.md`, the code is mended to this file, and both runs are reported.
