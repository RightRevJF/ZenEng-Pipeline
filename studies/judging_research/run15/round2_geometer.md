# Round 2: the Geometer replies

- **(1) Renaming: accept.** walk_hurst comes out: it is range divided by step size. sym_inv and sym_ret go in only as one feature, and only if they pass your test (|Spearman| < 0.70, residual SD ≥ 0.7).
- **(2) Confounds: accept in part.** Lakh skyline arches may come from voicing, so the walk features are read on Hooktheory first and on Lakh as a replication only. Phrase cuts use timing gaps, not lyrics. Fair point on chorus against verse: add section type as a stratum.
- **(3) Accept.** These are plain base features with no test of their own.
- **(4) Accept.** I make no sign claim. I predict only that walk_area has a median below 0, with 55% or more of windows negative (it is 56% now).

**Final features (5):**
1. `walk_area`: signed Lévy area of (rank, z-pitch).
2. `walk_area_pd`: the same area on (z-pitch, z-log IOI).
3. `sym_seq`: share of 3-grams that come back at a different pitch level.
4. `sym_mirror`: sym_inv and sym_ret pooled, so the share whose inversion or retrograde occurs.
5. `vl_dist`: mean circular earth-mover distance between successive phrases.

vl_tshift and vl_drift come out; they are too close to vl_dist. sym_palin is held in reserve to keep the list short. Its correlation with walk_area was under 0.4.
