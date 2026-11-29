# lead16: run 15's repeated-notes lead, confirmed a second time on a fresh third (counted)

Written before any outcome is read this pass. Rules: ../../chair.md.

**Formula** (formulas_ledger.json, "unison_share - inf_Hjoint", found in run 15 on md5(artist + "run15") mod 3 != 0): x = z(unison_share) − z(inf_Hjoint), each z within source over all rows (as search15). unison_share: share of a window's intervals that are 0 (repeated notes); inf_Hjoint: entropy (bits) of the joint (pitch class, duration) symbol (features15). Song values as run 15 (common15.tables()).

**Rows:** the held-out third of this pass, md5(artist + "run16") mod 3 == 0, both sources (4,864 rows before the model's artist filter).

**Prediction:** β = +0.03 per SD (run 15's first principles). SE expected 0.011 × √(9,588/N) ≈ 0.0154; power at α .00714 about 0.23: counted.
**Pass:** p < .00714, β > 0, both halves (md5(artist + "run16b") mod 2) positive, the conditional logit positive where it converges. **Killed:** +0.03 outside β ± 1.96 SE. Otherwise unsettled.

**Readings (frozen, not counted):**
- R1 each source alone (Hooktheory, Lakh).
- R2 the Skeptic's sharper fit: Hooktheory rows of the third alone, adding z(inf_Hpc) and z(beat_sec) (the song's median clip beat period from Sheet Sage's alignment, hook15.json) as controls. Read: if +0.03 lies outside its 95% range or β ≤ 0, the lead is called a renaming of pitch-class entropy and tempo.
- R3 unison_share alone and inf_Hjoint alone on the third.
- R4 FIT (Hooktheory rows of the third with a Discogs group).
- R5 sign only: within-artist Hooktheory songs that have no 4/4 clip but have 3/4 or 6-beat clips (hook15.json "threes" and "sixes"; song mean of features15 over those clips, z within that set), Hooktheory controls, all such songs (any third): the one sample this formula has never touched.
