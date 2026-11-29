# Modules 1 to 8 of Luthier v53, and the code that implements them

A checklist extraction. It records what the specification says and what the code says, with paths and line numbers. It makes no judgement of either.

- Specification: `/home/claude/research_notes/P1 the paper's melody procedure/Luthier_v53.md`, called "spec" below. Line numbers are that file's.
- Repository (read only): `/home/claude/lutwt`. Paths below are relative to it.
- Spec landmarks: "MODULES 1–8: THE COMPUTATIONAL MODULES" at 2043 to 2148. Window 21 "Empirical calibration of the computational modules" at 2150 to 2188. Window 22 "Pop calibration and phrase architecture" at 2190 to 2222. Module 27 "The melody search" at 14558, with 27.3 surprisal at 14572, 27.5 ranking at 14584, 27.8 realness at 14596, 27.10 procedure at 14604, Table B (rejection tier) at 14642 to 14656 and Table C (weights) at 14658 to 14668.
- Spec intro to the modules (2045): each module "takes defined inputs, applies a specified algorithm, and returns a scored output. The outputs are decision aids, not verdicts."
- Version history (180 to 182): Modules 1 to 5 entered in v6, Modules 6 and 7 in v7, Module 8 in v8.

## Shared calibration file: `lib/pop/pop_calibration.json`

Top-level keys: `cal`, `mu` (15 values), `sd` (15), `real_knn` (515 values), `Z` (515 x 15). `cal.n` = 515. The keys the composite reads (values rounded to 3 places):

| `cal` key | p05 | p25 | p50 | p75 | p95 |
| --- | --- | --- | --- | --- | --- |
| `beta` | 0.478 | 0.830 | 1.058 | 1.262 | 1.567 |
| `cmp` | 0.338 | 0.444 | 0.520 | 0.578 | 0.679 |
| `mh` | 0.227 | 0.470 | 0.654 | 0.809 | 0.914 |
| `ic` | 0.333 | 0.553 | 0.667 | 0.713 | 0.888 |
| `bits` | 2.113 | 2.441 | 2.817 | 3.328 | 4.356 |
| `stray` | 2 | 4 | 8 | 12 | 20 |
| `realness` | 0.0518 | — | 0.501 | — | — |

The file also holds `sync_c/v`, `dens_c/v`, `range_c/v`, `lift`, `maxleap_c`, `steps`, `leaps`, `tempo`, `contour_c/v` and `end_c/v`.

Other model files:
- `lib/pop/pop_ppm.pkl` is a pickled `PPM` object (class at `lib/carol/measures.py:138`). It is loaded as `PPMM`.
- `lib/pop/pop_intervals.pkl` is the interval model `IM`. It is used by the generator's `iv_weight` (`songs/p32/melody_p32.py:40, 90–93`), not by any Module 1 to 8 scorer.
- `lib/pop/data/` holds only `Concreteness_ratings_Brysbaert_et_al_BRM.txt`.
- `lib/pop/popsearch.py` is the Module 28/29 lyric-line search. It has its own line composite (lines 92–93) and no Module 1 to 8 scorer.

Spec-side rejection floors, for comparison (Table B, 14644–14656, "5th/95th percentile of 862 real verse/chorus pairs"):
- β_pitch must lie in 0.58–1.88.
- CMP ≥ 0.28.
- IC_score ≥ 0.39.
- mean_bits must lie in 2.39–3.73.
- stray_spikes ≤ 7.
- realness ≥ 0.055 (median 0.287).
- M_horizon ≥ 0.42 (median 0.788).

The spec also gives per-corpus rows: pop_major (n 519), pop_minor (n 343), hymn (n 288) and folk (n 1500), each with "realness median 0.501" or 0.502 or 0.5. The spec names `corpus/rejection_floors.json` (2080) and `scorer/search/spec.py` (14606) as its sources. Neither path exists in `/home/claude/lutwt`. A search for `*scorer*`, `spec.py` outside songs and `rejection_floors*` found nothing.

---

## Module 1: The Spectral Scorer

**Spec**
- 2047–2059. It takes a lead sheet and computes β, the spectral exponent of melodic and rhythmic fluctuation, and returns a boundary score for closeness to β ≈ 1. Output fields:
  - β_pitch: target ≈ 1.0, primary, real-music IQR 0.81–1.28.
  - β_rhythm: notated durations, ≈ 0.35, typical 0.1–0.6.
  - β_combined: 0.85 × β_pitch + 0.15 × β_rhythm, "reported for continuity", ≈ 0.9–1.0.
  - S_spectral: [0–1] from β_pitch, ≥ 0.80 strong and ≥ 0.65 acceptable.
  - direction: TOWARD_RIGIDITY above 1.35, AT_BOUNDARY 0.75–1.35, TOWARD_CHAOS below 0.75.
  - section_profile: the bridge should have the highest departure.
  - chorus_beta_rank: the chorus should be the lowest-β section.
- Window 21 (2158–2166, 2174, 2180–2182):
  - β is estimated by DFA on the pitch series and the log-duration series, with β = 2α − 1.
  - Real pitch β has IQR 0.81–1.28, which is why AT_BOUNDARY was widened in v4 to 0.75–1.35.
  - Rhythm β has median 0.35. From v4, β_pitch is primary, β_rhythm is reported against 0.1–0.6, and β_combined is weighted 0.85/0.15 for continuity only.
  - S_spectral percentiles: p10 0.42, p50 0.75, p90 0.96. v4 target ≥ 0.65 / ≥ 0.80.
- Window 22 (2202): on POP909, median pitch β is 0.93, 73% of songs fall inside 0.75–1.35, and rhythm β on notated durations is 0.06.
- Use in ranking:
  - Rejection tier, 27.5 (14586): β_pitch outside 0.58–1.88 dies. Table B (14646) gives the same band, median 1.196. Death certificate "spectral" (14683).
  - Weighted tier, Table C (14662): S_spectral weight 0.15, "from β_pitch (0.5 when the melody is too short to measure)". 27.5 (14586) also gives 0.15.
- Latest amended wording found, fix 286 (v108, Window 128): 27.52 (15692) and the window text (6978–6996).
  - The spectral reading is "the slope of the power spectrum of the tune's pitch series, taken across the first verse and the first eight bars of the chorus run together" (6980).
  - It becomes "a limit": "soft from 0.09 to 1.63, hard from -0.10 to 1.77 (the POP909 band of 0.48 to 1.57 passes 75% of kept chart songs, 19% falling below it)".
  - "The reading rises with the distance between the sections it is taken across" (15692).
- Procedure checklists still give the older targets: S_spectral ≥ 0.80 at step 14 (16055), checklist row 27 (16285) and the glossary (16645).

**Code**
- `lib/carol/measures.py:58–68`, `beta_pitch(m)`:
  - Pitch series minus its mean. Returns `None` if n < 16.
  - Takes the Hanning-windowed `np.fft.rfft` power, fits the log-log slope with `np.polyfit`, and returns `-slope`.
- `lib/carol/measures.py:70–74`, `s_spectral(b, lo, hi)`:
  - Returns 0.5 if `b is None`, and 1.0 inside [lo, hi].
  - Otherwise returns `max(0, 1 − distance/0.6)`.
- No code was found for β_rhythm, β_combined, direction, section_profile or chorus_beta_rank. Searched `lib/` and the whole repo `*.py` for `beta_rhythm|beta_combined|β_rhythm`, `section_profile` and `chorus_beta`. Zero hits.
- Calibration reads:
  - Gate: `C["beta"]["p05"]` to `C["beta"]["p95"]` (0.478–1.567).
  - S_spectral band: `C["beta"]["p25"]` to `C["beta"]["p75"]` (0.830–1.262).

**Where it is combined**
- `songs/p32/melody_p32.py`, `evaluate`:
  - 701–702: verse 1 plus refrain 1 are joined as `tune`, with the refrain set 6 quarters after the verse's last onset.
  - 703: `beta = beta_pitch(tune)`.
  - 704: gate `C["beta"]["p05"] <= beta <= C["beta"]["p95"]`, else death `"spectral"`.
  - 717: `S_sp = s_spectral(beta, C["beta"]["p25"], C["beta"]["p75"])`.
  - 722: `0.15 * S_sp`.
- `lib/luthier/old_composite.py`: 38–40 (the same gate), 51 (S_sp), 55 (`0.15 * S_sp`). Here the refrain is placed `2 * bpb` after the verse's last onset (38).
- Later variant `songs/p40/melody_p40.py:830–835`: S_sp is 0.0 when β is None, and the weight is 0.15.

---

## Module 2: The Departure Budget Scorer

**Spec**
- 2061–2063. It takes the chord chart, lyric sheet and structural map, and returns "a scored departure profile across all six dimensions". It flags overspend and underspend and assesses whether allocation suits the genre. No output table is given under the module.
- Elsewhere:
  - Step 14 (16055): "B_budget ≥ 0.70".
  - Checklist row 28 (16286): "B_budget ≥ 0.70 and no OVERSPENT flags".
  - Glossary (16646): "B_budget | Budget balance score from the Departure Budget Scorer. Target ≥ 0.70."
  - Window 21 (2174): "The engine's departure-unit costs and per-moment ceilings (Windows 19.5–19.10) were not tested and remain this engine's calibration."
- Not in the composite (Table C, 14660–14668).

**Code**
- No function named for Module 2, `B_budget` or OVERSPENT/UNDERSPENT was found. Searched the whole repo `*.py` for `B_budget|OVERSPENT|UNDERSPENT`. Zero hits.
- Nearest code, which cites Window 19.9 and not Module 2: `lib/luthier/departure_reading.py`. Its docstring (1–16) reads: "749.303: a build read in the paper's own terms (Luthier v53)… Window 19.9 s2 the cross-dimensional table (0 to 3 DU)… s3 total budget and per-moment ceiling by type… s4 the Tradeoff Rule's practical test".
  - `BUDGET` table (19–21): (total budget, per-moment ceiling) by type.
  - `read(rec, design, kind)` (91–182) prices each phrase melodic (124–137), rhythmic (138–155), harmonic and arrangement (108–114, from the design's `departures.chosen`).
  - It sums DU per phrase (157) and returns a `tradeoff` dict (160–166): `over` (phrases above the ceiling), `hook_spend`, `peak_spend`, `peak_at_hook`, `payload_delivered`, `spent_elsewhere`. It also returns a Part XII contour `checklist` (167–179).
  - Numbers the file invented are marked `MINE` (37 onward).
  - No calibration file is read. Its constants are inline.
- Not combined in any composite found.

---

## Module 3: The Room State Engine

**Spec**
- 2065–2076. It samples the audience's autonomic state live from wearables' DFA α2 and classifies the room by α2_room:
  - UNDER-ENGAGED: below 0.910.
  - WARMING: 0.910–0.994.
  - OPTIMAL: 0.995–1.069.
  - INHIBITED: 1.070–1.119.
  - DYSREGULATED: 1.120–1.149.
  - CLINICAL FLAG: 1.150 or above.
- Each state has an intervention. Glossary: α2_room (16649), SI_room (16650).
- Not in the composite.

**Code:** none found. Searched the repo `*.py` for `room_state|Room State|alpha2_room|α2_room`, and `lib/` for `room.?state|alpha2|α2|wearable`. No hits in code.

---

## Module 4: The Memory Horizon Calculator

**Spec**
- 2078–2088, with v10 wording. It finds four-note hook motifs of contour and rhythm.
  - A return is exact when both recur, and varied when one recurs fully and the other in all but one place.
  - Within-hook return is the share of hook notes covered by a motif that already occurred earlier in the hook. Cross-section return is the share of other sections' notes covered by a hook motif. M_horizon is their mean.
  - Calibrated on 862 real verse/chorus pairs: median 0.79, 5th percentile 0.42.
  - The v3–v9 five-note exact detector "is retired".
- Output fields:
  - M_horizon: ≥ 0.70, strong ≥ 0.82, floor 0.42.
  - scale_count: ≥ 2.
  - resolution_flag: RESOLVED / OPEN_ENDED / NO_RETURN.
  - homecoming_score: > 0.50.
  - complexity_discovery_index: ≥ 0.30.
- Window 21 (2174): revised in v10, targets ≥ 0.70 (strong ≥ 0.82) with a floor of 0.42 in the rejection tier. The v4 table row (2183) "describes the retired detector". Window 22 (2202): M_horizon median on POP909 is 0.50.
- v44 history row (217) and 15554: the weight "stays at 0.10 and a floor of 0.42 joins the rejection tier". AUC with hits is 0.52.
- Latest amendment, Module 4 amended (v62, Window 80, song 17 fix 5), at 2090: "the measure rewards rhythmic uniformity".
  - The same pitches read 0.79 in eighths and 0.29 in a varied rhythm. Song 16 reads 0.806 against 0.7.
  - "The measure is kept as the floor it was calibrated as … and is not read as a ranking between paths". A return counting rhythm and contour separately "is named as the next version of the detector, not built here".
  - Repeated at 14544 (27.4, 14th amendment), 15519 (which names `scorers.memory_horizon` and `fixtures/memory_v62.json`), 3963 and the glossary at 17449.
- Use:
  - Rejection, 27.5 (14586): M_horizon below 0.42 dies. Table B (14652): median 0.788. Certificate "memory" (14687).
  - Weight, Table C (14664): M_horizon 0.10. 27.5 (14586) also gives 0.10.
- Older checklist targets: row 29 (16287), "M_horizon ≥ 0.50 and scale_count ≥ 2". Row 34 (16292), complexity_discovery_index ≥ 0.30. Glossary (16647), ≥ 0.50.

**Code**
- `lib/carol/measures.py:104–135`:
  - `_cells(m)` (105–112): every four-note window gives (index, 3-step contour sign tuple, 4 rounded durations).
  - `_match(a, b)` (114–120): "exact" when contour and rhythm are both equal. "varied" when one is equal and the other differs in at most one place.
  - `m_horizon(hook, other)` (122–135):
    - `within` is the share of hook notes covered by a cell that matches an earlier, non-overlapping hook cell (`hc[:max(0, j-3)]`).
    - `cross` is the share of `other` notes covered by a cell matching any hook cell.
    - Returns `((within+cross)/2, within, cross)`.
- No code was found for scale_count, resolution_flag, homecoming_score or complexity_discovery_index. Searched the repo `*.py` for `homecoming|complexity_discovery|scale_count`. The only hits are prose comments in `songs/p64/*` that use "homecoming" as a word, not as a score.
- The files `scorers.memory_horizon` and `fixtures/memory_v62.json` named at spec 15519 are not in the repo.
- Calibration read: `C["mh"]["p05"]` (0.227).

**Where it is combined**
- `songs/p32/melody_p32.py`: 707 `mh, _, _ = m_horizon(qh, qv)` (hook = refrain 1, other = verse 1). 708 gate `mh < C["mh"]["p05"]` gives death `"memory"`. 722 `0.10 * min(1, mh)`.
- `lib/luthier/old_composite.py`: 43–44 (gate), 55 (`0.10 * min(1, mh)`).

---

## Module 5: Cross-Session Drift Detection

**Spec**
- 2092–2105. It watches a catalog or performance history for named drift patterns. Each has a detection rule and an intervention:
  - CATALOG_DRIFT_RIGID: β_combined > 1.2 in ≥ 4 of the last 7 songs.
  - CATALOG_DRIFT_CHAOTIC: β_combined < 0.8 in ≥ 3 of the last 7.
  - BRIDGE_FLATLINE: bridge departure = 0 in ≥ 3 of the last 5.
  - FORM_LOCK: the same form in ≥ 5 consecutive songs.
  - PAYLOAD_THINNING: the payload score declining over 6+ sessions.
  - MEMORY_COLLAPSE: M_horizon < 0.3 in ≥ 4 of the last 6.
  - IC_ENTROPY_INVERSION: in ≥ 3 of the last 5.
  - DISCOVERY_DEFICIT: complexity_discovery_index < 0.20 in 5+ of the last 7.
- Checklist row 35 (16293). Not in the composite.

**Code:** none found. Searched the repo `*.py` for `CATALOG_DRIFT|MEMORY_COLLAPSE|BRIDGE_FLATLINE|DISCOVERY_DEFICIT`, and `lib/` for `drift|CATALOG_DRIFT|MEMORY_COLLAPSE|FORM_LOCK`. No hits in code.

---

## Module 6: The Emotional Payload Scorer

**Spec**
- 2107–2118. It evaluates the lyric for tension density, image-field paradox, pole completeness and residual mystery. Outputs and targets:
  - P_payload: ≥ 0.65.
  - pole_completeness: 1.0.
  - resolution_flag: UNRESOLVED / RESOLVED_AT_TAG / RESOLVED_EARLY / OVERRESOLVED, with target RESOLVED_AT_TAG or UNRESOLVED.
  - image_paradox_score: ≥ 0.40.
  - sentimentality_score: < 0.20.
  - concrete_word_ratio: > 0.50.
- Step 14 (16055) and row 30 (16288): P_payload ≥ 0.65 and sentimentality_score < 0.20. Glossary at 16648. Not in the composite.

**Code**
- No scorer named for Module 6 was found. Searched the repo `*.py` for `P_payload|payload_score|sentimentality|image_paradox|pole_completeness`. Zero hits.
- Nearest code, which cites Module 28 and not Module 6: `lib/carol/lyricsearch.py`.
  - Docstring (1–9): "concreteness -> a small hand lexicon (approximation; flagged)", "cliche table -> not available; a hand list".
  - `CONCRETE` set (32).
  - In `score_line`: `conc` is the share of content words in `CONCRETE` (162), and `imagery = max(0, 0.5 + 0.5*conc − 0.15*max(0, gen−1))` (164). It enters that line composite at 0.05 (172–173).
- `lib/luthier/lyric_people.py` (people in a lyric, "Advice only") imports from `studies/lyric_research/measures.py`, not from `lib/carol/measures.py`.
- Not combined in the melody composite.

---

## Module 7: The Characteristic Motion Profile (CMP)

**Spec**
- 2120–2134. How a melody arrives at and leaves its structural tones, synthesised from Schenkerian analysis, raga grammar and maqam theory.
  - Formula: `CMP_score = (A_approach × 0.30) + (A_asym × 0.25) + (G_gravity × 0.25) + (B_line × 0.20)`.
  - CMP_score: ≥ 0.50 acceptable, ≥ 0.58 strong (v4).
  - A_approach: structural tones reached by step or neighbour, ≥ 0.60.
  - A_asym: ascent and descent differ, ≥ 0.15 (v4; real median 0.14).
  - G_gravity: metric emphases on structural tones, ≥ 0.55.
  - B_line: stepwise descent across section apexes, ≥ 0.65 for URLINIE_PRESENT.
  - urlinie_flag: PRESENT / INTERRUPTED / ABSENT.
  - BASS_URLINIE_PRESENT (v16): check the bass when URLINIE_ABSENT. Also at 12767–12773 and 16702.
- Window 21 (2174): the v3 floor of 0.65 was revised to the v4 floors CMP ≥ 0.50 (strong ≥ 0.58) and A_asym ≥ 0.15. Percentiles at 2184–2188: CMP p50 0.49, A_approach 0.62, A_asym 0.14, G_gravity 0.59, B_line 0.67.
- Window 22 (2202): CMP median on POP909 is 0.48, "floor 0.50 unchanged".
- Use:
  - Rejection, 27.5 (14586): CMP below 0.28 dies. Table B (14647): median 0.398. Certificate "cmp" (14684).
  - Weight, Table C (14663): CMP 0.15, "capped at 0.6 → 1.0". 27.5 (14586) gives "0.15 × CMP (scaled to 0.6)".
- Older checklist targets: step 14 (16055), step 15 (16056) and row 31 (16289), "CMP_score ≥ 0.65; A_approach ≥ 0.60".

**Code**
- `lib/carol/measures.py:76–102`, `cmp_score(m, beats_per_bar, tonic_pc, phrase_bars=4)`:
  - Strong notes are those with onset on a bar line (78).
  - `A_approach`: share of strong notes approached by ≤ 2 semitones (80).
  - `A_asym`: `|mean up − mean down|/3 + |#up − #down|/#intervals`, capped at 1. It is 1.0 if the melody only rises or only falls (82–87).
  - `G_gravity`: share of strong notes on pitch classes {0, 4, 7} above `tonic_pc` (88–89).
  - `B_line`: after the global apex, the share of successive phrase apexes (phrases of `phrase_bars` bars) that fall by 0–4 semitones. It is 0.5 if fewer than 2 apexes (91–100).
  - Score `0.30*appr + 0.25*asym + 0.25*grav + 0.20*bl` (101). Returns `(score, dict(A_approach, A_asym, G_gravity, B_line))` (102).
- No code was found for urlinie_flag or BASS_URLINIE_PRESENT. Searched the repo `*.py` for `URLINIE|urlinie`. Zero hits.
- Calibration read: `C["cmp"]["p05"]` (0.338). Later scripts also read `C["cmp"]["p75"]`.

**Where it is combined**
- `songs/p32/melody_p32.py`: 705 `cmp_, _ = cmp_score(qh, 3, TCAL)` (refrain 1 only, 3 quarters to the 6/8 bar, `TCAL = 5`, line 24, "pop major read in F", line 16). 706 gate `cmp_ < C["cmp"]["p05"]` gives death `"cmp"`. 722 `0.15 * min(1.0, cmp_ / 0.6)`.
- `lib/luthier/old_composite.py`: 41–42 (gate, on the refrain), 55 (`0.15 * min(1.0, cmp_ / 0.6)`).
- Later variant: from `songs/p35/melody_p35.py` onward, for example `songs/p37/melody_p37.py:570` and `songs/p40/melody_p40.py:835`, the term is `0.15 * min(1.0, cmp_ / C["cmp"]["p75"])`. `songs/p37/melody_p37.py:558` computes CMP on the whole `tune` with 4 beats to the bar. The `/0.6` form appears in `old_composite.py`, `template/melody_p28.py` and songs p21–p34.

---

## Module 8: The Tension Timeline Scorer

**Spec**
- 2136–2148. A tension profile over the song's timeline from six acoustic features, after Barchet et al. 2024 (TenseMusic). It is "the only module that operates on rendered audio rather than notation".
  - Formula: `T_composite = 0.25×loudness + 0.20×pitch_height + 0.20×tonal_tension + 0.15×roughness + 0.10×tempo_flux + 0.10×onset_frequency`.
  - Flags: BRIDGE_ALIGNED, PEAK_MISALIGNED, CONTRAST_INVERTED, RELEASE_INSUFFICIENT (T does not drop ≥ 0.20 within 8 bars after the bridge) and TAG_NOT_RESOLVED.
- Step 17 (16058): render the demo and run Module 8. Rows 32–33 (16290–16291), 54 (16095), 176 and 178 (16443, 16445), 12987 (SOLO_OVERPOWERING) and the glossary "Inverse T_peak" (16801).
- Not in the composite.

**Code**
- No scorer named for Module 8 was found. Searched the repo `*.py` for `T_composite|TenseMusic|BRIDGE_ALIGNED|PEAK_MISALIGNED|tempo_flux`. Zero hits. A search of `lib/` for `tension.?timeline|loudness|onset_frequency|tonal_tension` turned up no Module 8 code.
- Nearest code, which cites fix 836 and not Module 8: `lib/luthier/band.py:232–250`. It computes roughness (Sethares 1993, six harmonics a note) of everything pitched at each sung onset, and reports the median, the 90th percentile and the roughest bars. Its comment reads "A ranking, not a test: it has no kept reference."
- `lib/luthier/cocopops_parse.py:16` has a chord-degree `TENSION` table used in corpus parsing.
- Not combined in the melody composite.

---

## The composite (the ranking that combines Modules 1, 4 and 7)

**Spec**
- Rejection tier, then the weighted tier: 27.5 (14586) and 27.10 steps 4–5 (14614–14616).
- 27.5 wording (14586): `composite = 0.15 × S_spectral + 0.15 × CMP (scaled to 0.6) + 0.10 × M_horizon + 0.15 × constraint fit + 0.20 × surprisal profile + 0.25 × realness`. Realness is "capped at the real-chorus median of 0.29".
- 27.3 amendment (v24, Window 46), at 14576: "IC_score keeps its place … at a reduced weight (0.20 → 0.15); the 0.05 goes to the harmonic-expectation term". Also at 2901 and 2905.
- Table C (14660–14668):

  | Component | Weight |
  | --- | --- |
  | S_spectral | 0.15 |
  | CMP (cap 0.6) | 0.15 |
  | M_horizon | 0.10 |
  | fit | 0.15 |
  | IC_score | 0.15 |
  | realness (full credit at 0.29) | 0.25 |
  | expectation (Cheung score of the hook chord loop; "varies across candidates only when the harmony is searched") | 0.05 |

- 27.16 (15576): opening originality as a band, "weighted 0.03 in the composite".
- Fix 296 (v108), at 15692: "THE COMPOSITE DOES NOT REWARD THE LIFT … That mark is removed from the term; the rest of the composite is unchanged".
- 27.37, fix 211 (v95), at 15662: "the composite orders the gate survivors so that a run has one reproducible first pick, and it claims nothing more".
- `studies/production/song32/HOW_SONG_32_WAS_MADE.md:159–164`: "0.25 realness; 0.15 each for spectral, CMP, fit and surprise; 0.10 memory horizon; a 0.05 constant". At 203: "Among the survivors, the old composite chose."

**Code**
- `songs/p32/melody_p32.py`, `evaluate(c)` (668–725):
  - 669–699 are song 32's own deaths: final-stress-offbeat, range, leap > 7, tritone, reduced peak, feminine tail, A5 once on EARTH, no F♯ before MARY, verse 4 ≥ E5, verse contour, breath > 7.0 s, alignment < 0.444.
  - 700–716 are the Table B gates in order: spectral, cmp, memory, surprisal (on `ic` only), realness.
  - 717–721 compute S_sp, lift and fit.
  - 722–723 compute the composite. 724–725 return the readings.
- `lib/luthier/old_composite.py` is the same composite lifted out ("749.306 … lines 668 to 725 … nothing is new", 1–3). `score(V, H, bar, tonic_pc, verse_cap)` is at 36–57. `WEIGHTS` dict at 19: `spectral=0.15, CMP=0.15, memory=0.10, fit=0.15, surprise=0.15, realness=0.25, constant=0.05`. The formula is written inline at 55. Its caller is `lib/luthier/design_spec.py:148–160` (when `DESIGN_PAPER=1`), where a death becomes "the composite's gate: …".
- `lib/luthier/luthier_judge6.py` (stage 1, fix 752; imports `luthier_judge5`, which is in `songs/p58…p67/`, not in `lib/luthier/`) and `lib/luthier/luthier_judge7.py` (Mahalanobis gate and pick). Neither reads β, CMP, M_horizon, IC or realness. `_BETA` in `songs/p*/luthier_judge4.py:139` is a regression coefficient array.

The composite's components as `songs/p32/melody_p32.py:722–723` and `lib/luthier/old_composite.py:55` state them:

| Component | Weight | Term as coded | Function that computes it | Calibration read |
| --- | --- | --- | --- | --- |
| realness | 0.25 | `min(1.0, real / C["realness"]["p50"])` | No function. Inline in `melody_p32.py:713–715` and `old_composite.py:48–49`. `feature_vec` (`lib/carol/measures.py:187–201`, 15 features listed in `FEATS` at 184–185) is z-scored with `mu`/`sd`. The mean distance to the 10 nearest rows of `Z` gives `real` = the share of `real_knn` at or above that distance. | `mu`, `sd`, `Z`, `real_knn`; gate `cal.realness.p05` (0.0518); cap `cal.realness.p50` (0.501) |
| spectral | 0.15 | `S_sp` | `beta_pitch` + `s_spectral` (`measures.py:59, 70`) | gate `cal.beta.p05`/`p95`; band `cal.beta.p25`/`p75` |
| CMP | 0.15 | `min(1.0, cmp_ / 0.6)` | `cmp_score` (`measures.py:77`) | gate `cal.cmp.p05` |
| fit | 0.15 | `fitv` = mean of 4 items: refrain contour in {arch, ascending, wave, descending}; lift ≥ 4 gives 1.0, ≥ 2 gives 0.5, else 0; verse contour in {flat, wave, arch}; verse max ≤ cap | `contour` (`melody_p32.py:290`; `old_composite.py:20–35`) | none (verse cap `CAP["Verse 1"]` = 70, `melody_p32.py:29`) |
| surprise (IC) | 0.15 | `ic` | `PPM.symbols` + `PPMM.bits` + `ic_profile` (`measures.py:145, 168, 171–181`; floor ≤ 2.5 bits full, spike /2.0, stray spikes > floor+2 outside ±2 of the peak, `1 − stray/8`, mean of three) | `pop_ppm.pkl`; gate `cal.ic.p05` (0.333) |
| memory horizon | 0.10 | `min(1, mh)` | `m_horizon` (`measures.py:122`) | gate `cal.mh.p05` (0.227) |
| constant (Table C's "expectation" slot) | 0.05 | `0.05 * 0.5` | none (a fixed 0.5) | none |

The weights sum to 1.00.

Later variant: `songs/p40/melody_p40.py`, `composite(c, old_fit=False)` at 825–835 and copies through p67. Its docstring reads "the composite, with 296's fit term (no mark for the lift)". The lift item is dropped unless `old_fit=True`, CMP is scaled by `C["cmp"]["p75"]`, and the weights are unchanged.

Gates in the spec that p32's `evaluate` does not apply: mean_bits and stray_spikes (Table B, 14649–14650). `ic_profile` computes `mean` and `stray` (181), but `evaluate` gates only on the combined `ic` score (712). This is recorded as a difference in what each text states.
