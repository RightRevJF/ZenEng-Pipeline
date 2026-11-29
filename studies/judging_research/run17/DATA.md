# Run 17: data

All downloads outside the repo (/home/claude/dl), rebuilt this pass on a fresh machine and checked against earlier runs where a hash was recorded:
- Hooktheory.json.gz (Sheet Sage), sha256 917b7cd5…e0c, checked. CC BY-NC-SA 3.0.
- LPD-5 cleansed and metadata (Zenodo 5646574). CC BY 4.0. Discogs-VI main.zip was not downloaded: FIT comes from the data pack via run 12's frozen fitness.py (output sha256 68d2688a…, matched run 12's; the committed fit.json was restored unchanged).
- Rebuilt caches: run 11's measures (sha256 d6d445329221ccf9…, matching run 12's record; run 16's note "d6d44533" was a typo), run 12's Lakh notes side (4be56290…, matched), run 12's Lakh measures, run 15's hook15, lakh15, tables15, geo15, run 16's geo16.
- This pass (notes only): geo17.json (the pitch-graph and 1/f family; 14,747 clips, 5,845 Lakh songs), peak17_hook.json (O1 for 13,159 clips), peak17_lakh.json (5,485 Lakh songs), peak17_engine.json (1,500 real clips, 1,500 engine sections), notes17.json; engine builds d_50 … d_66 (seeds 3600 + song, 1,500 each), main 5867ab47 (lib tree c8b590f3, unchanged since run 15), read only.
- Installed: statsmodels 0.15.0. Its conditional logit failed with a covariance error on three of the six fits (reported as not available, which by the rule does not block a pass).
- Seen, said plainly: every within-artist Hooktheory and Lakh song has been joined to the outcome before. This pass's held-out third (md5(artist + "run17") mod 3 == 0) is recorded in formulas_ledger.json. The McGill hold-out was not touched.
