# T1(a), from the page to the sound: does the spectrum computed from a Lakh arrangement agree with the measured one? (rule file, judging research, 13 Dec 2026, 02:22 ET, before any matched row is read)

**Mantra: engine checked** (research vectors' page `reports/research_vectors/T1_from_the_page_to_the_sound.md` at 10461ddf, blob f5dd010e, which sets the derivation, predictions and kill rule and which this file does not amend; its code `code/t1_arrangement_spectrum.py`, blob cab7ff62, run unchanged; the arena's `studies/arena/candidates/sound.py`, the six columns of `concentrated_spectrum`; `coord/ORDER_theory_track.md`; the maintainer's 12 Dec 18:50 conditions); **goal** (know from the notes alone that the music works: here, whether what passed the arena's lock, a concentrated, sparse sound, is decided on the page the engine writes); **mathematics first** (this file and `t1_run.py` are committed and pushed before any measured Essentia value is opened and before the code is run on any Lakh file; so far only file names, sizes and the tar's folder layout have been seen).

## The maintainer's conditions (12 Dec 18:50) and how they are met
- **Zenodo 3258042 only** (Zangerle, Vötter, Huber and Yang, ISMIR 2019, "Hit Song Prediction"; CC BY 4.0): `msd_audio_features.tar.gz`, 18,640,880,384 bytes, Essentia low- and high-level JSON per Million Song Dataset track. Fetched by byte ranges and streamed; **no audio is fetched or held**. Only the `*.lowlevel.json` of tracks in the matched set below are parsed, and only the fields named below are kept, in a table outside the repository (`/home/claude/dl/t1/`).
- **The notes side:** LPD cleansed, unmerged (`lpd_cleansed.tar.gz`, Zenodo 5646574, CC BY 4.0; sha256 a1337cc2… as J4-k8 recorded; checked again here), each `.npz` filed under its MSD track ID; written to MIDI by J4-k8's `lpd_to_midi.py` recipe (pypianoroll's `to_pretty_midi` with the first tempo, programs, names and drum flags kept). Lakh MIDI itself (colinraffel.com) is refused by this session's network. Everything stays outside the repository.
- **The match:** an MSD track ID that has an LPD cleansed file and a lowlevel JSON in the tar. If an ID holds more than one npz, the first by name is used (count reported).

## The sample, fixed now
All matched IDs ordered by md5("T1:" + MSD ID); the code is run in that order until **2,000** IDs give a row on both sides (T1 returns a row, and the six measured columns are finite). Refusals on either side are counted and reported. Two cores make the full ~21,000 about six hours a variant; 2,000 is ample for the threshold (below).

## Which rows are which (decided by a field, not by looking)
The MSD's audio is distributed as short previews. A row is a **preview** if the JSON's `metadata.audio_properties.length` is 60 s or less, **long** otherwise (a row without the field is a preview). The 2,000 are split by this field. Previews are read with the code's `--preview` chain (partials cut at 11.025 kHz), long rows with its default (16 kHz). The page's primary reading is on whole recordings; if long rows are fewer than 200, there is no whole-recording test here and that is said plainly.

## What is read (the arena's names; measured from `lowlevel.<name>.mean`)
- The six columns: `melbands_flatness_db`, `barkbands_kurtosis`, `barkbands_skewness`, `melbands_crest`, `melbands_spread`, `spectral_centroid`.
- **CONC:** the arena's `concentrated_spectrum` (`_conc`: rank-normal of each column, +flatness, +kurtosis, +skewness, +crest, −spread, −centroid, mean, rank-normal again), computed **within each store** (preview, long) on the 2,000 rows, once on the measured columns and once on the computed (`conc_scores`, the page's code). Same rows, same ranking.
- Beside it, not counted: each column's own Spearman; **events a second** (computed) against Essentia's `rhythm.onset_rate`; the **low share** (computed 20 to 150 Hz) against the measured share of `lowlevel.barkbands.mean` in its first three bands (0 to 150 Hz); the **velocity-free variant** (`--flat`) of CONC.
- Velocities: if LPD's pianorolls turn out boolean, pypianoroll writes every note at velocity 64, so the primary and flat readings differ only by a constant level and the level-dependent brass and piano slopes; that is reported, not repaired. CC7 does not survive LPD, so every part's channel gain is 0 dB in both readings. Tempo: the first tempo only (LPD's conversion), so a song whose tempo changes has its seconds stretched; events a second carries that error.

## Counted tests and the verdict (the page's kill, unamended)
- **(a-preview), counted:** Spearman of computed against measured CONC on the preview rows. **The page's line is 0.3.** At 0.3 or more: (a) **passes on previews** (more than the page predicted for previews). Under 0.3: (a) **not met on previews**; the page sets its kill on whole recordings, which this data cannot supply unless the long rows suffice, so T1 is then **not killed by this run but cannot pass on this data**, and (b) does not run. Under 0.1, it is said plainly that the page and the preview agree on nothing usable.
- **(a-whole), counted only if 200 or more long rows:** the same on long rows with the default chain; **kill under 0.3**, as the page says.
- K = 1, or 2 with (a-whole). Alpha .05/K, applied to a one-sided test that the Spearman exceeds zero, printed beside; **the page's 0.3 decides the verdict**, and a 95% interval (1,000 bootstrap resamples of rows, seed 20261213) is reported with it.
- **Power, run 15's rule:** SE about 0.011 × √(9,588/N): at N = 2,000, about 0.024. The page predicts about 0.4; at a true 0.4 a reading under 0.3 is about four SE away (power near 1); at a true 0.3 the verdict is a coin toss, and the interval shows it. Counted. A smaller realised N is reported and its power recomputed (counted at 0.2 or more against a true 0.4 crossing 0.3).

## (b) cannot run as the page writes it
The arena's locked half and its yardstick G are gone (judging research 12 Dec 18:38): G's inputs were never committed. **(b) is not run in this pass whatever (a) shows.** Any stand-in (for instance the Billboard matches in this same Zenodo record, within artist, with year controls) is a new test that needs its own rule file and the maintainer's word first; it is not chosen here.

## What a result can and cannot carry (written now)
- A pass says the page predicts the preview's spectral shape across songs; part of that is genre and instrumentation (a string quartet and a metal band differ on both sides), not the arrangement's craft. It says nothing about lasting love, which only (b) would touch.
- A fail on previews can come from the preview's unknown 30 s against the whole MIDI, fans' program guesses, LPD's lost velocities and gains, or the physics. It cannot tell these apart.
- Research vectors' slopes are **not yet checked against Fletcher and Rossing and Meyer** (the page asks for that before the run of record). This run is of the code at blob cab7ff62 as it stands; if research vectors changes a slope, that is a new run under a new rule file, and this one stays as run.
- Every row is a seen song once read; nothing here touches our own songs, the bench or the engine.
- Run once. If code does not do what this file says, the first run is kept, a committed file names the run of record, the code is fixed to this file, and both are reported.

Credits: Zenodo 3258042 (Zangerle et al. 2019, CC BY 4.0); Lakh MIDI / LPD (Raffel 2016; Dong et al. 2018; CC BY 4.0); Million Song Dataset (Bertin-Mahieux et al. 2011).
