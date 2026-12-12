# T2, the small fixed core: what is lawfully in reach (test songs, 12 Dec 2026)

**Mantra:** engine checked (below); goal (the core is the brainstorm's sentence made exact: what a great song fixes and what it leaves open); mathematics first (research vectors derives the principle and writes the kill rule before any of this is read; this file names data and counts only).

Order: `coord/ORDER_theory_track.md`, T2. No pitch, rhythm or conservation figure has been computed from any source below. `versions.py check` tests structure only.

## What the paper and the arena already hold on this

- **The paper (INDEX_module27, INDEX_windows on `luthier-v8-stage1`):** nothing on conservation across versions of one tune. Window 100 (27.16 amended, fix 155) counts hymn tunes' printings against the opening's originality, but per tune, not per note site.
- **The arena's brainstorm, 19 Nov (`studies/arena/brainstorm/`):** T2 is the evolutionist's idea 3, "the conserved core". It gives a measure:
  - align each version to the original by DTW on (pitch class, beat position);
  - per note, c_i is the share of versions that keep that pitch class within a quarter beat;
  - the core's shape is Sarle's bimodality, the core fraction (c_i > 0.9) and the core's compactness.
  - Its kill rule: conservation is uniform noise, or the core's shape does not separate graded songs on hold-out.
  - Its odds: 80% that conservation is non-uniform, 30% that the shape grades.
  - It was voted for in round 2 and never run, for want of data.
- **Round 2's warnings, for research vectors' derivation:**
  1. Conservation needs a neutral baseline. Strong-beat and long notes are kept for a dull reason, so the quantity must be conservation beyond what metric weight and duration predict (neuroscientist; physicist).
  2. Versions form a tree, not a cloud. Weight lineages, not versions (evolutionist).
  3. With few versions, a spread is mostly sampling noise (mathematician, Marchenko-Pastur).
  4. Fame stiffens a core (neuroscientist).
  5. The "exposed core" asks whether the kept notes are the ones the arrangement leaves in the clear (neuroscientist's round-2 idea).

## In reach now

| Source | Where | Licence | Families (2+ versions) | Versions | 5+ | 10+ |
|---|---|---|---|---|---|---|
| Meertens MTC-FS-INST-2.0, feature sequences (Zenodo 3551003, md5 2c5ef018…) | `/home/claude/corp/mtc`, outside the repository | CC BY-NC-SA 3.0 | 2,094 | 9,336 | 534 | 170 |
| of which sung (with words, stress, phrase) | | | 912 | 4,490 | | |
| of which instrumental | | | 1,175 | 4,406 | | |
| Meertens MTC-ANN-2.0.1 (360 melodies, expert tune families; md5 1a15615a…) | same | CC BY-NC-SA 3.0 | 26 | 360 | 26 | 23 |
| Bach's Riemenschneider chorales, soprano, grouped by chorale title (music21's corpus) | installed | public domain | 76 | 213 | 6 | |
| P1's pairs (kept and set-aside sides of our own songs) | `studies/ears_to_notes/P1/` | ours | 24 pairs, 2 sides each (some described only, not held as records) | | | |

Notes:
- **MTC.** Each melody carries pitch, onset, duration, beat strength, phrase index and scale degree. Sung tunes also carry syllables and word stress.
  - Families are the archive's own labels (Meertens' tune family), not ours.
  - 5,765 FS-INST melodies have no family label, and 3,008 families have one member. Neither is in the counts above.
  - The number of variants a family holds is a field-collection count, the evolutionist's "fitness" proxy for folk song. Whether it may serve as a grade is research vectors' to rule.
- **Bach.** One arranger's settings of a chorale tune, so a near-fixed case to set against folk families. One title can name a text set to two melodies; research vectors decides how to split those before reading.
- **P1.** Two sides of a choice is K = 2, too thin for per-site conservation. It may serve as a check.

## Not in reach, and why
- **Hymnary.org's whole tunes across printings.** The MIDI and XML sit behind a bot shield and are never forced. The open CSV export gives one 15-note incipit per tune, not each printing's notes.
- **TheSession.** Never touched (standing rule).
- **Lakh's duplicate arrangements of one song** (the evolutionist's "use now"). The hosts are refused from this window. Judging research has reached Lakh before; if T2 wants them, that window would fetch.
- **Da-TACOS covers.** Chroma frames, not notes; outside "from the notes alone".

## Code
`versions.py`: `mtc(path, which, min_versions, kind)` and `bach_chorales(min_settings)` return `{family: [version]}`, each version a list of notes (midi, onset and duration in quarters, beat strength, phrase, degree, syllable, stress). `check(path)` verifies both MTC files' md5 and the structure, and prints the counts above. No alignment and no conservation are coded: the derivation defines them.
