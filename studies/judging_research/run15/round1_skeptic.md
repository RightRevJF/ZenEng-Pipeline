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
