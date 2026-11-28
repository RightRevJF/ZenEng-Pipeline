# Run 15 brainstorm (28 Nov 2026, 18:50 to 19:05 ET; re-keyed on music as a universal language at Jason's word, 18:45 ET)

Three imaginers and a Skeptic, from the notes (brief: brief_for_agents.md; the paper: card_1.md). Round 1 is the proposals, round 2 the imaginers' replies to the Skeptic. No agent read an outcome.


---

# Round 1: the Geometer (three universal operator families)

Input: notes (onset, duration, MIDI pitch), first 60 notes of a window. All recipes use pitch differences only (key-free) and note order or log-duration ratios (no beats or bars). Check: 3,000 random Hooktheory clips; "R2_old" means how much of a feature a regression on step, unison, mean |interval|, turn, range, note count and 3-gram repetition already explains. Script: /tmp/claude-geo/geo2.py.

**1. Walk shape (path signature, level 2).** Let t = k/(N-1) be note rank and y = pitch z-scored within the window. Write dt, dy for successive differences and (tc, yc) for each point minus the first point.
- `walk_area` = 0.5·Σ(tc·dy − yc·dt). This is the signed Lévy area. It is negative for a rise-then-fall arch and positive for a dip-then-rise.
- `walk_area_pd` is the same calculation on the pair (y, z), where z = z-scored log2 of the IOI (the last note uses its duration), divided by N−1. It asks whether the high notes come before or after the long notes.
- `walk_hurst` = log((R16+1)/(R4+1))/log 4, where Rw is the mean pitch range over sliding w-note windows. Below 0.5, the melody pulls back toward its centre.
- Medians: area −0.11 (56% negative, so a slight lean to arches), hurst 0.45. R2_old is 0.00 for both areas and 0.56 for hurst.
- Universal claim: arches and mean-reverting walks show up across cultures (Huron; Savage et al.).
- Lag-1 interval autocorrelation would just rename turn share (r −0.63, R2 0.66), so leave it out.

**2. Self-symmetry under the group actions.** Take the interval 3-grams g_i.
- `sym_seq` = share of 3-grams that come back ≥3 notes later at a different pitch level (a melodic sequence).
- `sym_inv` = share whose inversion (−g, when −g ≠ g) occurs anywhere.
- `sym_ret` = share whose retrograde (reverse of −g, when different from g) occurs.
- `sym_palin` = corr(pitch, pitch reversed), which measures how mirror-shaped the whole window is.
- Medians: 0, 0.07, 0.17, −0.15. R2_old: 0.28, 0.11, 0.14, 0.02. sym_inv and sym_ret correlate at r 0.6, so keep one.
- Universal claim: repetition under transformation, not only literal repetition. The risk is that sym_seq renames contour repetition (r +0.24). Check by partialling out contour_rep3 and pitch n-gram repetition.

**3. Phrase-to-phrase voice leading.** Cut a phrase wherever IOI ≥ 2× the median IOI, or the rest ≥ the median IOI. Keep phrases of 3 or more notes (89% of clips have 2 or more phrases). For each phrase, take the duration-weighted pitch-class histogram. d(A,B) = Σ|c − median(c)|, where c = cumsum(A−B); this is the earth-mover distance on the 12-step circle.
- `vl_dist` = mean d between successive phrases (median 1.6).
- `vl_tshift` = share of phrase pairs where some nonzero transposition of B cuts d by more than 30% (median 0.5).
- `vl_drift` = |mean pitch change| / (window range + 1) (median 0.16).
- R2_old ≤ 0.15. The strongest link is pitch 3-gram repetition (r −0.33).
- Universal claim: successive phrases move by small "voice-leading" steps (Tymoczko).
- vl_dist and vl_tshift correlate at r 0.73. Test them as a pair, or residualise vl_tshift on vl_dist.

**What these might rename, and how to check.** In the discovery data, residualise each one on the existing grammar and keep it only if the residual standard deviation is at least 0.7 of the raw. walk_hurst may just be range ÷ step size, and vl_dist may be "fewer repeats". The areas and sym_palin look new; their sign depends on direction, so search both signs. Lakh has no key, so the Lakh replication uses all of these as they stand.


---

# Round 1, the Listener: three numeric laws (stated before looking at any pop distributions)

**Law 1. A phrase lasts one breath (seconds; notes only).**
Find phrase breaks where there is a silence of at least 0.3 s or where a note runs 1.5 times the song's mean length or more, then is followed by a new start. The median phrase lasts **4.8 s ± 1.0** (inside the 3.5-6.5 s breath band) and **at most 5% of phrases run past 9 s** (the breath cap). The median does not move with tempo: slow and fast songs, split at the median BPM, differ by under 1 s, because breath is counted in seconds, not beats. Hits: **on the value.** They are sung by a crowd, so they keep to the Western 4.5 s.
Kill: the median falls outside 3.5-6.5 s, or more than 10% of phrases run past 9 s, or the phrase length scales with the beat (tempo split gap over 1.5 s).

**Law 2. Total information has a sweet spot (bits; tested on uptake, an inverted U).**
For each section (chorus or verse) compute T = H(chroma, duration) x the length left after stripping repeated runs. Working memory holds about 4 chunks of 7±2 items. At about 3.5 bits per note, a section that can be learned from one hearing holds about 25-35 new notes, which comes to roughly 100 bits. The folk band is 80-144 bits, with a geometric middle of 107. Location: **T* = 100 bits, tolerance ±25.** Hits: **inside the band, on its low side** (median section 70-100 bits, between the child band and the folk band), because a hit has to be learned in one hearing. Within an artist, distance from T* (|log(T/100)|, standardized) predicts lower uptake: **β = -0.04 ± 0.03 log-odds per SD.** Add a squared term to test the inverted U; the peak should fall between 75 and 130 bits.
Kill: the sign is zero or positive on the held-out third, or the fitted peak falls outside 60-160 bits, or uptake rises steadily with T (that would mean more information is simply better).

**Law 3. Rhythm runs on a few simple ratios (count; notes only, free of key and metre).**
Across adjacent notes, **at least 86% of duration ratios round to 1:1, 2:1 or 3:1** (either order, ±15% tolerance on the seconds). **Four or fewer distinct durations cover at least 90% of a melody's notes.** **Rhythm repeats more than pitch**, by **20 ± 10 points** of repetition fraction (71 vs 51). Hits: **inside, meaning simpler.** I expect 1:1 alone above 55%, because pop sets syllables on an even grid, and rhythm repetition near 75-80%.
Kill: simple ratios fall below 80%, or more than 25% of songs need 5 or more durations to cover 90% of their notes, or rhythm repetition is not above pitch repetition in at least 70% of songs.

Note: the Lakh skyline and quantization will push Law 3 toward the simple ratios. Read Law 3 on Hooktheory first, and treat Lakh only as a replication.


---

# Round 1, the Inventor: three peak objectives

Each note-to-note step becomes one key-free, metre-free symbol: the interval (clipped to ±12) paired with the duration ratio (log2, half-octave bins). L_NR counts positions not covered by an earlier copy of 2 or more symbols.

**The trap, measured.** On 300 Hooktheory windows (first 32 beats, timing only), one-sided −T (card T3) puts real melodies at the **81st** percentile. That is pure repetition reward. Plain shuffles are a poor control: they score *higher* on a balanced objective (52-57%).

**O1, the information band.** T = H(symbol) × L_NR, and O1 = −|ln(T/T\*)| with T\* = 80 bits (the folk band floor; a window is shorter than a song). Below T\*, any edit that breaks a repeat raises T and scores better, so a copier cannot be a peak.
- Measured: real windows reach the 40th percentile (27th at T\*=112); an exact two-bar copy reaches about the 1st at either target.
- (a) Real minus engine 4/4: **+20 points** (about 40 vs 20).
- (b) Covered vs uncovered within artist: **d = +0.03**.

**O2, expectation and memory.** S̄ is mean per-note surprisal from two models mixed as IDyOM does:
- an order-2 symbol model trained on other artists only (both sources pooled);
- a within-song model counting earlier symbols.

O2 = −|S̄ − 2.5 bits|. The target is the folk midpoint 2.25 × 1.1 for intervals. Repeats lower S̄, but going below 2.5 is penalised.
- (a) **+15 points**.
- (b) **d = +0.025**.

**O3, a form-matched control.** Keep the repeat skeleton (which positions copy which) and redraw the free symbols from the song's own pool, 10 times. Δ = percentile(real) − mean percentile(surrogates), using corpus log-probability. Repetition cancels, leaving whether the notes inside the form are locally best.
- (a) Real Δ ≈ +8, engine ≈ 0: **+8 points**.
- (b) **d = +0.02**.

**Strange idea: time's arrow.** Score each melody against its retrograde (same notes, reversed) using O2's forward-trained model. No neighbours, no target.
- Hits win **62%** of the time; the engine **55%**.
- Covered vs uncovered: **d = +0.02**.

**Cost.**
- O1 in pure Python took **0.030 s per melody** (about 150 neighbours). For 15,000 that is about 4 minutes on 2 cores (multiprocessing.Pool).
- O2 and O3 are table lookups. An edit touches at most 3 symbols, so the corpus-model change is O(1) and the memory recount is O(L) in numpy. O3's 11 runs are about 25M lookups.

Scripts: /tmp/claude-inv/peak.py, run2.py. No outcome or covers file was read.


---

# Round 1, the Skeptic

**Power first.** Inventor's predicted d of +0.02 to +0.03 cannot be tested here. On the held-out third (about 5,000 songs, roughly 1,000 covered), the standard error of d is about 0.035, so a true +0.03 gives z < 1. A counted test needs a predicted size of at least about 0.10, or it belongs in the notes-only pile.

**Geometer.**
- (1) Renaming: walk_hurst is range divided by step size (R2_old 0.56). sym_inv and sym_ret may be ch_rep or 3-gram repetition again. vl_dist correlates with "fewer repeats" (r −0.33). Check: each one needs |Spearman| < 0.70 with pc_entropy, ln_notes and ch_rep, and a residual SD of at least 0.7 after partialling out repetition.
- (2) Confounds: Lakh skylines are the top note of piano, guitar or strings, so their arches and "phrases" can come from voicing rather than the sung line. Phrase cuts follow lyric lines, which is the engine's own word setting. Chorus windows arch differently from verse windows.
- (3) These are plain base features. Add them to the grammar and let the pooled search judge them. A separate counted test would spend alpha for nothing.
- (4) Sharpen: no sign-only claims, since the walk_area sign was left to "search both signs".

**Listener.**
- Law 1 (breath) and Law 3 (simple ratios): notes-only readings.
  - Law 3 is nearly guaranteed, because Hooktheory is entered on a grid and Lakh is quantised.
  - Rhythm-minus-pitch repetition is a plain difference, close to run 13's rhythm_rep2. The search covers it, and the ledger forbids re-picking it.
  - Law 1 breaks on Hooktheory tempo halving and doubling (a BPM entered at double or half speed), so use the tempo-split check.
- Law 2 is the only fixed-number outcome claim here, and it is worth counting. But:
  - T scales with note count, so partial out ln_notes.
  - A chorus section and a whole Lakh song are not the same length.
  - Lakh has no key, so H(chroma) needs an estimated key.
  - Fix: compute on the first 60 notes, with T\* = 100 bits fixed now, not 80 (Inventor) or "anything within 60 to 160". The kill rule needs β ≤ −0.10 per SD.

**Inventor.**
- O1 is Listener's Law 2 again. Merge the two into a single test.
- O2 measures surprisal against other artists, which is typicality again, and run 13's realness score went the wrong way. Its 2.5-bit target mixes units (a unigram chroma entropy against a conditional joint surprisal). Make it notes-only.
- O3 (a form-matched control) is the best idea of the round, because repetition cancels by design. Two fixes:
  - Train its corpus model within each source.
  - Use note counts, not "32 beats", because beats depend on the metre.
- Time's arrow is partly true by construction: a model trained on forward melodies prefers forward order. Notes-only.

**Hits vs folk.** A folk-derived number may not be where hits sit. Fix the tolerances now:
- "On the value" means the hit median is within ±10% of the folk value.
- "Inside the band" means at least 80% of hits fall inside it.

Listener's "70 to 100 bits" lies partly below the folk floor, so it is not "inside". Pick one claim. Compare per-note H and repetition fractions, which barely depend on length, not raw T.

**Budget (K = 3, bar .05/3 = .0167):**
1. The pooled formula search, confirmed once on the held-out set.
2. The merged information band, |ln(T/100)| on 60-note windows, within artist, with ln_notes and ch_rep partialled out.
3. O3's Δ, covered vs uncovered within artist.

The age-adjusted cover rate is a replication, not a fourth count. Everything else is a reading.


---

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


---

# Round 2, the Listener: reply to the Skeptic

**Accepted:** Law 1 and Law 3 become notes-only readings. I drop rhythm-minus-pitch, because it is already in the ledger. I add the tempo-split check, and drop songs whose beat falls outside 0.3-1.2 s. Law 2 uses the first 60 notes, a key estimated for Lakh, and ln_notes and ch_rep partialled out. **Rejected:** nothing. One caveat: partialling out ch_rep removes part of what T measures, so the test is harsher.

**Law 1 (on the value):** the hit median phrase is 4.8 s ±10% (4.3-5.3 s). Kill: the median falls outside that range, or the slow and fast halves differ by more than 1 s.

**Law 2 (on the value):** T* = 100 bits on 60 notes (about 3.5 bits per note x 30 non-repeated notes). The hit median is 90-110 bits. For uptake I predict β = -0.10 per SD of |ln(T/100)|. Kill: β above -0.10, or p ≥ .0167. My honest prior was -0.04, so I expect a near miss.

**Law 3 (inside the band):** at least 80% of hits cover 90% of their notes with 4 or fewer durations. Kill: under 80%.


---

# Round 2, the Inventor

**I accept all five points.**
- **Power:** d stays +0.03 (likely null); I won't inflate it.
- **O1:** merge it into Law 2.
- **O2:** drop it.
- **O3:** apply both fixes.
- **Time's arrow:** a reading only.

**O3 recipe.**
1. Take the first 60 notes (at least 12).
2. Symbol per step: interval (±12 clip) × round(2·log2 duration ratio)/2.
3. Model: order-2 Witten-Bell with backoff, trained within each source, scored from the other 4 of 5 artist folds.
4. f = mean log2 P(symbol | previous two).
5. p = share of the brief's neighbours scoring worse (ties half).
6. Ten surrogates (seeded by song ID): an LZ parse marks copies of 2 or more symbols. Shuffle free pitches, then free durations, then re-copy.
7. Δ = p(real) − mean p(surrogates), within artist, with ln_notes and ch_rep partialled out.

**Predictions:** real **+8 points** above the engine; uptake **d = +0.03**.

