# Run 15: data

All downloads outside the repo (/home/claude/dl), rebuilt this pass on a fresh machine and checked against earlier runs where a hash was recorded:
- Hooktheory.json.gz (Sheet Sage), sha256 917b7cd5…e0c, checked. CC BY-NC-SA 3.0.
- LPD-5 cleansed (Zenodo 5646574). CC BY 4.0. Discogs-VI 20240701 main.zip (Zenodo 13983028), downloaded, not read this pass (FIT comes from the data pack via run12's frozen fitness.py; its output hash matched run 12's, sha256_out 68d2688a…).
- Rebuilt caches: run 11's measures (build_cache11.py), run 12's Lakh notes side (outcome keys removed; sha256 4be56290… matched run 12's), run 12's Lakh measures (5,865 songs, as run 12), run 13's and run 14's feature caches, fitness.json.
- This pass (notes only): tables15.json (real bar cells and forms), hook15.json, lakh15.json (features15), geo15.json (the Geometer's family), notes15.json (note lists), peak15.json (peak scores), engine builds b_50 … b_66 (1,500 each, main 6285b5bd, read only).
- Seen, said plainly: every within-artist Hooktheory and Lakh song has been joined to the outcome before. This pass's held-out third (md5(artist + "run15") mod 3 == 0) is recorded in formulas_ledger.json. The McGill hold-out was not touched.
- The 3/4 and 6/8 records (songs 68, 69) were set up and then not used: the metre work was retired at Jason's word at 18:45 ET.
