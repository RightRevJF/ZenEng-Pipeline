# Run 16: data

All downloads outside the repo (/home/claude/dl), rebuilt this pass on a fresh machine and checked against earlier runs where a hash was recorded:
- Hooktheory.json.gz (Sheet Sage), sha256 917b7cd5…e0c, checked. CC BY-NC-SA 3.0.
- LPD-5 cleansed (Zenodo 5646574, 555 MB). CC BY 4.0. Discogs-VI 20240701 main.zip (Zenodo 13983028) downloaded, not read (FIT comes from the data pack via run 12's frozen fitness.py; output sha256 68d2688a… matched run 12's; the committed fit.json was restored unchanged after the rebuild).
- Rebuilt caches: run 11's measures (sha256 d6d44533… matched), run 12's Lakh notes side (sha256 4be56290… matched), run 12's Lakh measures (songs block as before; only meta.seconds differs), run 15's hook15, tables15, lakh15 and geo15.
- This pass (notes only): geo16.json (the new operator family and the chant score; 14,747 clips, 5,845 Lakh songs), notes16.json (song melodies; the engine from this pass's fresh builds), engine builds b_50 … b_66 (seeds 1600 + song, step 1) and c_50 … c_66 (seeds 2600 + song, the frozen tests), 1,500 each, main 5889d0a3 (lib tree c8b590f3, unchanged since run 15), read only; peak16_songs.json.
- Installed: statsmodels 0.15.0 (the conditional logit; see experiments/RERUN_NOTE.md).
- Seen, said plainly: every within-artist Hooktheory and Lakh song has been joined to the outcome before. This pass's held-out third (md5(artist + "run16") mod 3 == 0) is recorded in formulas_ledger.json; 2,989 of its rows were in run 15's discovery set. The McGill hold-out was not touched (and holds chord charts, not melodies).
