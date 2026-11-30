# Run 18: data

All downloads outside the repo (/home/claude/dl), rebuilt this pass on a fresh machine (18:21 to 18:36 ET) and checked:
- Hooktheory.json.gz (Sheet Sage), sha256 917b7cd5…e0c, checked. CC BY-NC-SA 3.0.
- LPD-5 cleansed and metadata (Zenodo 5646574). CC BY 4.0. Discogs-VI main.zip not downloaded (FIT comes from the data pack via run 12's frozen fitness.py; output sha256 68d2688a…, matched run 12's; the committed fit.json, rewritten by the script, was restored unchanged).
- Rebuilt caches: run 11 measures (d6d445329221ccf9…, matched), run 12 Lakh notes side (4be56290…, matched; rebuilt from data/lakh_songs_discogs_run07.json with the outcome keys dropped), run 12 hook measures (f73e6a74…, matched), run 12 Lakh measures (counts match; only meta.seconds differs), run 15's hook15 (14,747 clips), lakh15 (5,845), geo15, tables15; run 16's geo16; run 17's geo17, peak17_hook (13,159), peak17_lakh (5,485).
- This pass (notes only): geo18.json (near misses, ROOM, LOCK, nz_abs_int, leap7; 14,747 clips, 5,845 Lakh songs); engine builds e_50 … e_66 (seeds 4600 + song, 1,500 each; survivors 349 to 651), main 344ef437 (metre_engine.py blob 5037d14a, unchanged since run 15), read only.
- Installed: statsmodels 0.15.0 (its conditional logit failed with a covariance error on two of the search's three confirmations; reported as not available, which by the rule does not block).
- Seen, said plainly: every within-artist Hooktheory and Lakh song has been joined to the outcome before. The run 18 held-out third (md5(artist + "run18") mod 3 == 0) is recorded in formulas_ledger.json. The McGill hold-out was not touched.
