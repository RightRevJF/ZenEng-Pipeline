# Song-shape geometry demonstrations (synthetic curves + music21 Bach chorales)

All results are demonstrations (OUR INFERENCE), not findings about songs.

## Setup (once, about 1 minute; small packages only, no data download)

    cd /home/claude/shape_sims/geometry
    python3 -m venv --system-site-packages .venv
    .venv/bin/pip install --no-build-isolation iisignature
    .venv/bin/pip install fdasrsf ripser diptest

Versions used: fdasrsf 2.7.5 (BSD-3), iisignature 0.24 (MIT), ripser 0.6.15 (MIT),
diptest 0.12.0 (GPLv2+), music21 10.5.2 (BSD-3), numpy 2.5.3, scikit-learn 1.9.1.

## Run (run demo3 before demo3b, demo3c, demo4; it writes chorale_paths.npz)

    .venv/bin/python demo1_curves.py            # ~12 min (1d is 20 elastic replicates)
    .venv/bin/python demo2_palette_paths.py     # ~1 min
    .venv/bin/python demo3_chorales.py 120      # ~5 min (elastic matrix ~100 s)
    .venv/bin/python demo3b_signature_null.py   # ~1.5 min
    .venv/bin/python demo3c_stability.py        # ~1 min
    .venv/bin/python demo4_sliding_window_tda.py  # <1 min

Outputs from the run of 2026-11-28 are in demo*_output.txt.
Seeds are fixed in each script; numbers should reproduce up to library versions.

## Files
- common.py: SRVF elastic distance (common warp for all channels, no rotation,
  no scaling), Karcher-style alignment, phase coordinates, path signatures and
  Levy areas, path descriptors, dist-dip, cluster index, silhouette, Gaussian
  and Gaussian-copula nulls, IAAFT / joint-IAAFT / AR(1) / circular-shift surrogates,
  shared-shape strength R.
- demo1: one-channel curves (k-means artefact; phase-only variation; planted
  shapes with timing jitter; Type I error of elastic dist-dip).
- demo2: six-channel synthetic palette paths (null; planted lead-lag types).
- demo3/3b/3c: 120 Bach chorales, three proxy channels (soprano register,
  onset density, soprano-bass consonance), 32 time bins.
- demo4: sliding-window persistence (Perea-Harer style) as a recurrence score.
