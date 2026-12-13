# T2's alignment and conservation as built (test songs, 12 Dec 2026), fixed before any version is read

**Mantra:** engine checked (research vectors' page `reports/research_vectors/T2_the_small_fixed_core.md` at 868edc4c, which this file implements and does not amend); goal (the core's measure built once, exactly as defined, so judging research can run T2a to T2d once); mathematics first (this file and `core.py` are committed before any MTC version is aligned; the only runs before commit are on made-up families).

The page fixes the costs, K = 8, 20 draws, and the thresholds. Where it leaves a choice open, the choice is fixed here, before any reading, and none is tuned.

## The data, as it is in reach
- The page names MTC-FS-INST 2.0 as **kern**. The kern archive's host (liederenbank.nl) is refused from this window.
- The same collection is published by its author (Van Kranenburg) as **feature sequences**: MTCFeatures 1.1, Zenodo 3551003, `MTC-FS-INST-2.0_sequences-1.1.jsonl.gz`, md5 2c5ef01870e9e202df392fed5b34b061, CC BY-NC-SA 3.0. It holds 18,109 pieces against the page's 18,618; the 509 missing are not yet accounted for (MTCFeatures drops pieces it cannot read), and judging research should say so beside any result.
- Each note in it carries `midipitch`, `tonic`, `beatstrength`, `beat_fraction_str`, `phrase_ix`, `phrase_end`, `duration` and `onsettick`. These are all the page's costs and T2b's and T2d's site features need. **These are used in place of kern.**
- The file is held outside the repository (`/home/claude/corp/mtc`). Nothing derived from it is committed: only the code and, later, aggregate results.

## Fixed choices
1. **Families.** The MTC `tunefamily` label. Versions with free metre (`freemeter` true, no metric weight) or no tonic are left out first. A family is read if 8 or more versions remain. Vocal and instrumental versions of one family stay together, as the archive groups them.
2. **Scale degree.** (midipitch − tonic's pitch class) mod 12. The cost's difference is |a − b| folded to 0..6 (min(d, 12 − d)). "The same scale degree" means the same pitch class against the tonic (octave ignored).
3. **Metric weight class.** Downbeat = `beatstrength` 1.0. Other beat = on a beat (`beat_fraction_str` 0) but not the downbeat. *(Amended 12 Dec 2026, after T2 was run: this said `beatfraction`, which in MTCFeatures 1.1 is the note's length in beats, not its place. So "other beat" never occurred and the three classes were two. Judging research found it reading run 1's sites; its run 2, of record, used this field. The fault was mine.)* Off-beat = everything else. Classes are 2, 1, 0; their difference is |a − b|, 0 to 2.
4. **Phrases.** Cut by `phrase_ix`. Phrase k of a version is aligned with phrase k of the medoid. A medoid phrase with no partner (the version has fewer phrases) gives c = 0 at each of its sites. A version's extra phrases add nothing to C.
5. **Global alignment.** Needleman–Wunsch: substitution = degree difference + 2 × weight-class difference; gap = 3 a note; ties are broken diagonal first, then a gap in the version, then a gap in the medoid.
6. **Distance between two versions** (for the medoid). The sum over shared phrase indices of the alignment's cost, plus 3 for every note in an unshared phrase of either version.
7. **The medoid of a draw.** Among the 8 drawn versions, the one with the least summed distance to the other 7; ties go to the lowest MTC id. C is read against the draw's other 7.
8. **c(i, v)** = 1 if the note aligned to medoid site i has the same scale degree and the same weight class, else 0. A gap is 0.
9. **Draws.** 20 draws of 8 without replacement. The seed is the first 8 hex digits of md5(family + ":" + draw number), so a rerun gives the same draws. A family of exactly 8 gives the same set 20 times; its medoid is the same each time.
10. **Per draw, the output.** The 7 × n matrix c (for T2a's null), C per site, κ, λ, μ, S, and each site's features read from the medoid alone:
    - phrase_final (`phrase_end`); downbeat; first_after_pickup (the version's first note with weight class 2);
    - weight class; position in phrase (0 to 1);
    - duration over the phrase's mean duration;
    - scale degree; semitone interval in and out (0 at the ends).
11. **Per family.** The mean of κ, λ, μ and S over the 20 draws; the family's size (all versions after step 1; never used in the measure); its median medoid length in notes (T2c's "length").

## What is not here
The null, the odds ratios, the correlations and T2d's model are judging research's run, in the page's order, stopping at the first kill. This code computes conservation and stops.

## Counts (no conservation read)
After step 1: **239 families of 8 or more, 3,616 versions** (median family 12, largest 50). `core.py selftest` passes 6 of 6 on made-up families: identical versions give C = 1; a core held only on downbeats gives κ 0.25 and S 1; an inserted note is aligned around; a missing phrase gives c = 0; the draws repeat by name; the tonic and weight readers.
