# J4-k8 result: PART_MOTION and SUPPORT both pass the floor on Lakh's damaged parts (judging research, 10 Dec 2026)

Rule file `PREDICTION.md` (ac91de0d, key addendum 37da8915, both before any conversion) and code `run.py` (ba80da6c), pushed before any copy
was read. One run, of record: `result.json`, `table.md`. `oh_measures.py` blob cf55fd62, read as is.

## What was read

LPD cleansed, unmerged (zenodo 5646574, CC BY 4.0; sha256 a1337cc2a6ed16f7ba31dc1bc0d203a670e39499f9199e457de17591e6231c1a; 21,425 files),
written to MIDI by `lpd_to_midi.py` in `run_lakh_k8.py`'s md5 order (the first 400). Test songs' `run_lakh_k8.py --n 100` ran unchanged from a
scratch copy: 100 files converted of 102 read (2 refused: no track that could be the voice). Copies: k8a (held chord a bar) and k8b (same figure
throughout), two strengths, all 400 made clean. Everything outside the repository. K 2, alpha .025, power 1.0 on 100 songs.

## Came out

| measure | predicted | share right | songs that tell | verdict |
|---|---|---|---|---|
| **PART_MOTION** (k8a, k8b) | about 0.85 | **0.963** (385 of 400; 15 wrong, 0 tied) | 96 of 100 | **passes the floor** |
| **SUPPORT** (k8a) | about 0.80 | **0.980** (196 of 200; 0 wrong, 4 tied) | 97 of 100 | **passes the floor** |

By kind: PART_MOTION k8a 0.94 (s1) and 1.00 (s2); k8b 0.94 and 0.97. SUPPORT k8a 0.97 and 0.99. On the 100 originals: PART_MOTION averages
0.75; SUPPORT 0.97 (nearly every sung bar of a Lakh arrangement has four or more accompaniment attacks).

## What it means, and how firm

- **Test 2 for the parts, away from home:** both measures see damage to parts in real arrangements they were not built on, and more firmly than
  predicted. PART_MOTION had the floor at home; it now has it on Lakh too. SUPPORT had passed at home on k8a.
- **SUPPORT sits near its ceiling on real songs (0.97)**, so it can catch a bed that has been stripped out, as k8a does. It cannot tell a good bed
  from a busy one, and it cannot rank anything.
- Limits: the voice is the converter's guess, the sections are 8-bar blocks, the chords are estimated, and LPD's binarised notes all carry one
  velocity. Lakh files are fan transcriptions of seen songs. A pass ranks nothing; test 3 (our rated songs in the right order) is still failed.

Data: Lakh Pianoroll Dataset (Dong et al. 2018, from Raffel's Lakh MIDI; CC BY 4.0), outside the repository.
