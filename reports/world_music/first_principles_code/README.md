# First-principles derivation code (pass 6)

The simulations behind `../6_first_principles.md`. None of them reads song data: measured values enter only as checks in the report.

| Folder | Field | Rerun |
|---|---|---|
| `oscillators/` | coupled oscillators and neural resonance (Q1, Q2) | see the rerun table at the top of the notes; each script runs in seconds except `grfnn.py E2` (about 4 min) |
| `information/` | information theory and memory (Q3, Q4) | `python3 -I <script>`; `q3_cache_focus.py` takes about 5 min |
| `psychoacoustics/` | hearing and vocal physiology (Q4, Q1, Q2) | `python3 -I q4_hierarchy.py --quick`, `q4_operating.py`, `q1_q2_metre.py` |
| `speech/` | speech timing coupled to a beat (Q1, Q2) | `python3 derive.py && python3 run_all.py > run_all.log && python3 run_early_late.py` (about 20 min). Two early/late columns in `results_q2.json` and `run_all.log` are stale; use `results_early_late.json` |
| `rhythm_math/` | combinatorics and Fourier analysis of rhythm (Q1 to Q3) | `python3 derive.py` (about 50 s; `--quick` about 20 s). Run from inside the folder |

Seeds are fixed. Nothing under `lib/` or `tables/` is read or changed.

**Known path caveats:** several scripts still write to or import from `/home/claude/fp_sims/...`, the folder they were first run in. These are `oscillators/devil.py`, `fixedpoint.py`, `anticip.py`, `grfnn.py` and `asym.py`, and every script in `information/`. Before rerunning, either change that path to this folder or link `/home/claude/fp_sims` to it (`ln -sfn "$PWD" /home/claude/fp_sims` from here). Scripts that import sibling modules must be run from their own folder without `-I`: `oscillators/gamma.py`, both `derive.py` files and the speech scripts. The speech README's note that the code lives outside the repository is out of date.
