# universals17: the Listener's numeric laws on hit melodies (notes only, no outcome)

Written before any law value is computed on a hit or Lakh melody (the Listener computed engine values on builds 0-149 only; this test reads builds 150-299). Round 2 forms.

**Law 3, information rate is conserved (the lead law).** Songs (Hooktheory within-artist songs, notes17.json: clips in order), first 60 notes, beat_sec 0.4 to 0.9 s. rate = 59 / (seconds from note 1 to note 60); bits = plug-in entropy of (pitch class, duration in twelfths of a beat) over the 60 notes. Slope b = OLS of ln(rate) on ln(bits) across songs, corrected for the unreliability of ln(bits) (Spearman-Brown on the entropy of notes 1-30 against 31-60: b / (2r/(1+r))).
- **Prediction: corrected slope −1 ± 0.3.** Killed above −0.7 (rate not conserved) or below −1.3.
- Engine (builds 150-299, its tempo): predicted to miss (outside the range; the Listener's reading on other builds was −0.16). Lakh skylines: replication, no vote.

**Law 1, pitch moves as a one-step pull to the mean (Markov).** First 60 notes, 30 or more and not flat; x = pitch − mean; ρk = Σ x[t]x[t−k] / n / mean(x²). **Prediction: the median of ρ2 − ρ1² is 0 ± 0.05.** Killed outside. Engine and Lakh readings.

**Law 2 (reading, no vote).** Phrases cut at silences of half a beat or more (and at clip joins); phrases of 4+ notes; songs with 3+ phrases; closing ratio = the last note's length over the median of the others. Read: the median song ratio, the share of phrases in the 2:1 category [1.41, 2.45], and the tempo slope.
