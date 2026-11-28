# Card 1: McBride et al., information and motor constraints in melody

## 1. Citation
John M. McBride, Nahie Kim, Yuri Nishikawa, Mekhmed Saadakeev, Marcus Pearce, Tsvi Tlusty (2025). "Information and motor constraints shape melodic diversity across cultures." arXiv:2408.12635. I read **v4** (24 Jul 2025) in HTML at https://arxiv.org/html/2408.12635. Licence: CC BY-NC-SA 4.0. Data and code are at a Zenodo record. I did not open it.

Reading note: I read the HTML in 100k-character chunks through a summarising fetch tool, covering the main text, Methods and all SI sections. Numbers below come from the text. Values that appear only in figure panels (e.g. Fig. 5B, 5D) are not available to me.

## 2. What they did
- 113 symbolic corpora, about 36,000 melodies, mostly monophonic. For choral pieces they kept the top voice. The corpora are 62 Folk (30 European, 16 Native North American, 16 other), 39 Art (all European except one Turkish), 7 Child and 5 Teaching. 12 corpora were newly coded.
- They used "viewpoints": Pitch, Chroma (pitch mod 12, after transposing to an estimated tonic), Melodic-Interval, Duration/IOI and IOI-ratio.
- Per song they computed: unigram entropy per viewpoint, Gini inequality, pitch–rhythm mutual information (corrected for shuffling), within-song repetition, between-song predictability (IDyOM trained on 10 melodies, truncated at 50 notes) and total information.
- A parameter-free simulation of scale size (10^8 sequences) was compared with empirical scale-size frequencies.
- **No pop corpus.** Western popular music appears only as a cited result (ref. 84, Parmer & Ahn): "similar results" on intermediate complexity.

## 3. Model and equations
- Entropy: H = −Σ pᵢ log₂ pᵢ, in bits per note. 0 ≤ H ≤ log 𝒜.
- Gini (Eq. 1): 𝒢 = Σᵢ θ(pᵢ)/(i/𝒜) − ½, with p sorted ascending and θ the cumulative probability.
- Lower bound for a melody of length ℒ (Eq. 2): ℋ_lower = (1 − 𝒜/ℒ)·log(ℒ/(ℒ−𝒜+1)) + ((𝒜−1)/ℒ)·log ℒ.
- Joint entropy (Eq. 3): H(C,D) = H(C) + H(D) − I(C,D). Corrected mutual information: I* = I − I_shuffled, averaged over 10 shuffles.
- Repetition: recursively remove repeated substrings (minimum length 2, at least 2 repeats), leaving length ℒ_NR. Repetition fraction = 1 − ℒ_NR/ℒ.
- **Total information: 𝒯 = H(Chroma, Duration) × ℒ_NR** (bits).
- **Scale-size model** (Results, Fig. 5C–F; Methods):
  - Draw L melodic intervals from the *pooled empirical Folk interval distribution*. This is not a parametric cost function. Its scalar-motion shape is taken from data.
  - L is sampled from 13–45, the 90% range of ℒ_NR. Pitch range O ∈ {0.5, 1, 1.5, 2}. The result is folded to chroma.
  - A melody is kept if H(Chroma) < 2.8 bits, the 95th percentile of Folk.
  - Each alphabet size 𝒜 is scored by KDE likelihood with a uniform mixture: P′ = 0.999·P + 0.001/5 over 0–5 bits, bins of 0.005 bits.
  - Fit to observed scale-size frequencies: **r = 0.99, p < 10⁻⁶, n = 10**. The fit has no free parameters.
- **SI generative fits:**
  - Best pitch model is IS3: intervals restricted to a scale, with a power-law bias toward small intervals. Search ranges: 3 ≤ A ≤ 12, 15 ≤ L ≤ 50, 1 ≤ O ≤ 3. Best-fit A, L, O and n are not reported in the text.
  - Best rhythm model is SI4: P(IOI) ∝ b(IOI)ⁿ, with 4/4 metrical weights b = 4 (beat 1), 3 (beat 3), 2 (beats 2 and 4), 1 (off-beat). n is not reported.
  - No uncertainties are given for any fitted parameter.

## 4. Numbers usable as pop predictions (all from non-pop corpora)
- Folk H(Chroma), 95% range: **1.7–2.8 bits/note**.
- Total information 𝒯, IQR: **Folk 80–144 bits**, Child 40–93, Art 245–673. Art complexity rises with composer birth year (SI Fig. 17).
- Non-repeated length ℒ_NR, 90% range: **13–45 notes**.
- Repetition: **rhythm 71%, pitch 51%** on average.
- Pitch–rhythm entropy trade-off across Folk corpora: r = −0.66 (n = 62), or −0.34 without Densmore (n = 45). It is weak within corpora. Pitch entropy exceeds rhythm entropy in 78% of corpora.
- I*(pitch, rhythm) = **0.05–0.15 bits**. The coupling cuts the variance of joint entropy by a factor of **2.6**.
- H(M-Int) ≈ **1.1·H(Chroma)**. H(S-Int) ≈ 0.9·H(Chroma). Chroma is about 0.2 bits below Pitch. Octave folding is recoverable 95% of the time (85–99%).
- Information rate is about **6 bits/s** at an assumed 90 bpm ("crude"; comparable to French phoneme rate).
- **Scale size: P(𝒜 > 8) < about 1%**, so scales of 7 or fewer notes are predicted.
- Dutch range: vocal 12.5 vs instrumental 15.6 semitones.
- Interval shares and mean |interval|: **not given numerically**. The text says only that small intervals dominate "in every society" (Fig. 5B, SI Fig. 18). There is no exponent or decay rate for interval size.

## 5. Falsification, limitations, misfits
- **Their stated prediction:** songs with higher bits per note have lower note density per unit time. A positive correlation would refute it.
- **Information bands:** Folk songs far outside 80–144 bits, or 1.7–2.8 bits/note, would undercut "information constraint".
- **Scale size:** frequent scales with more than 8 degrees would refute the scale-size claim.
- **Limitations:**
  - Vocal and instrumental melodies are not separated.
  - Symbolic notation only.
  - Tuning affects intervals (Turkish makam).
  - The Folk/Art split is simplistic.
  - Europe is over-represented.
  - The memory explanation is a hypothesis that has not been tested.
- **Misfits:**
  - Art music exceeds the bands, and its complexity grows over time.
  - Densmore corpora drive much of the trade-off.
  - Within-corpus trade-offs are weak.
  - Korean ornaments cannot be compared cross-culturally.
  - Indian sargam vocables are a caveat.
  - Tonic estimation is weak: final note 62%, first note 30%.

## 6. Three tests on note lists (onset in beats, duration, MIDI pitch)
**T1: numeric law (information band).**
- Method: transpose each melody to its tonic (Hooktheory gives the key) and compute H(Chroma) over the whole melody.
- Prediction: ≥ 90% of hit melodies fall within **[1.7, 2.8] bits/note** (paper: 95%). Also, 𝒯 = H(Chroma, Duration) × ℒ_NR has its IQR overlapping **80–144 bits** by at least half, if pop behaves like oral/folk music.
- Kill: more than 15% outside the H band, or a 𝒯 IQR inside the Art band (≥ 245). Compute 𝒯 per section as well as per song, because pop songs are long.

**T2: operator family for the grammar.**
- Operators: `H(viewpoint)`, `Gini(viewpoint)`, `I*(a,b)`, `rep(viewpoint) = 1 − ℒ_NR/ℒ` and `T = H_joint·ℒ_NR`. Viewpoints: chroma, M-Int, duration, IOI-ratio. Add `rate = H_joint × notes/s` (needs BPM).
- Predicted invariants:
  - H(M-Int)/H(Chroma) = 1.1 ± 0.1.
  - rep(duration) − rep(chroma) ≈ +20 points (71 − 51; tolerance ±10).
  - I* within 0.05–0.15 bits.
  - Across songs, corr(bits/note, notes/s) < 0.
- Kill: rhythm less repetitive than pitch, or I* ≤ 0.

**T3: intrinsic objective for the peak test.**
- Objective: minimise 𝒯 = H(Chroma, Duration) × ℒ_NR subject to H(Chroma) ≥ 1.7. This rewards reuse, and the floor rules out monotony. The objective is my derivation from the paper's constraints and is not tested by the paper.
- Reasoning: pitch is about 51% repeated, so about half of all one-note pitch edits land inside repeated material and break a repeat (ℒ_NR rises), while the rest barely move H.
- Prediction: the real melody has lower 𝒯 than ≥ 50% of its in-key one-note pitch edits. A rough target is 50–75%.
- Kill: the real melody sits at or above the median 𝒯 of its edits, or engine melodies beat hits on this objective by the same margin, which would mean it measures blandness and not quality.

## 7. TheSession.org
**Yes, the paper uses TheSession material.**
- Ref. 154 is "J. Keith, TheSession-data".
- Methods compares the Arirang 10-note sequence against **37,833 Melodic-Interval sequences** from "thesession.org", to estimate the "200 million times above chance" figure.
- TheSession is not listed among the 113 analysed corpora (Tables 1 and 2). The Irish corpus there is "irel" from KernScores, with 62 songs.
- The Zenodo data may contain TheSession-derived sequences. Per the project rule, I did not open it.
