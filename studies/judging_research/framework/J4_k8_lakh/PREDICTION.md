# J4-k8: PART_MOTION and SUPPORT on Lakh's damage (k8a held chord, k8b same figure), the parts away from home (rule file, judging research, 10 Dec 2026)

Written and pushed before any Lakh file is converted to a record and before either measure is read on any Lakh record or copy. The maintainer,
9 Dec 19:32 and 20:18: judging research runs test songs' `run_lakh_k8.py --n 100` (output outside the repository) and reads PART_MOTION and any
support term on the pairs; 10 Dec 08:48, item 5. **What this window knows before the run:** the songwriting session's floor at home
(`order_harmony/RESULT_parts_cadence.md`, `RESULT_support.md`); J4's 45 measures (all out); no PART_MOTION or SUPPORT reading on any Lakh file.

## The files and the pairs

- **Source:** LPD cleansed, unmerged (`lpd_cleansed.tar.gz`, zenodo record 5646574; CC BY 4.0; downloaded this pass, outside the repository;
  its sha256 goes in the result). LPD cleansed holds only 4/4 songs; each `.npz` is a pypianoroll Multitrack (resolution 24 a beat, a tempo
  array, tracks with name, program and drum flag).
- **To MIDI** (outside the repository, `lpd_to_midi.py` in this folder): each Multitrack written by pypianoroll's own `write` (pretty_midi)
  with its track names, programs and drum flags, the first tempo, and a 4/4 time signature at time 0. File name: `<the npz's stem>.mid`,
  one flat folder. Nothing else is changed.
- **The sample:** `run_lakh_k8.py` orders files by md5 of the relative path and converts in that order until 100 convert. Writing all ~21,000
  files is not needed to reproduce that order: the npz stems are put in the same md5 order (of `<stem>.mid`) and written in that order, 400 at
  a time, until `run_lakh_k8.py --n 100` on the folder converts 100. The first 100 that convert are the same as on the whole folder.
- **Copies:** `run_lakh_k8.py` (blob as on luthier-v8-stage1 at c8673e41, with `midi_to_record.py` and `degrade.py`), unchanged, run from a
  scratch copy so that its count file is not written into the repository: k8a and k8b at T1's two strengths, seeded as T1.

## Counted tests (K = 2, alpha = .025)

`oh_measures.py` blob cf55fd62, read as is, each record by `Rec(record, "C")`. (Addendum before any conversion or reading: `midi_to_record.py`
writes no key, and `Rec` without one looks for the record's key and fails; neither PART_MOTION nor SUPPORT reads the key, so a fixed "C" is passed.)

| Measure | Scope (the songwriting session's) | Direction |
|---|---|---|
| PART_MOTION | k8a, k8b | higher in the song |
| SUPPORT | k8a | higher |

## The verdict rule (J4-oh's, unchanged but for K)

A pair reads right when the song reads strictly above its copy (beyond 1e-12); a tie reads wrong; a pair undefined on either side is left out
and counted. A song tells when more than half its in-scope pairs read right; N = songs with a defined in-scope pair. One-sided exact binomial
on the songs that tell, against 0.5, at alpha .025; power at a true telling rate of 0.8 from the realised N, counted at 0.2 or more.
**Passes the floor:** counted, p below alpha, and the pooled share right 0.75 or more. **Out:** share below 0.60, or half or fewer of the songs
tell. **Unsettled:** neither. Also reported: by kind and strength, ties, the originals' readings, the refusals.

## Predictions

PART_MOTION passes, about 0.85: k8a near 0.95 (a held chord a bar is one cell and a block chord), k8b lower (about 0.75), since many Lakh parts
already repeat a figure. SUPPORT on k8a passes, about 0.80, lower where the original bed is already thin or where only part of a section is
touched at strength 1.

## What a pass can and cannot say

Test 2 of the plan's three for parts: the measure sees damage to parts on real arrangements it was not built on. The voice is the converter's
guess (a named melody track, or the most single-line high track), the sections are 8-bar blocks unless the file marks them, and the chords
are estimated; Lakh files are fan transcriptions of seen songs. A pass ranks nothing. Run once; if the code does not do what this file says,
the first run stays of record, the fault is declared, and both runs are reported.
