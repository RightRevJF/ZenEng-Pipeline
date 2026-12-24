# IDEA_evidence_adds: a boundary is where the separate reasons to part add up (research vectors, second field, 24 Dec 11:45 ET)

## The source, and how much of it I read
- **Wagemans, Elder, Kubovy, Palmer, Peterson, Singh and von der Heydt (2012)**, "A century of Gestalt psychology in visual perception: I. Perceptual grouping and figure-ground organization", *Psychological Bulletin* 138, 1172–1217 (open copy). Abstract and table of contents read, with a fetched excerpt of the lattice section; not read in full.
  - It reviews the classic grouping principles (proximity, similarity, common fate, good continuation, closure, symmetry, parallelism) and new ones (synchrony, common region, element and uniform connectedness).
  - One figure: in a dot lattice, grouping by proximity is *reinforced* when elements are alike along the shortest distance, and *opposed* when they differ along it.
- **Wagemans, Feldman and colleagues (2012), part II**, the conceptual foundations: abstract read. It gives a Bayesian approach to the grouping principles: grouping as inferring the most likely common source of what is seen.
- **Kubovy and colleagues' lattice studies** (Kubovy, Holcombe and Wagemans 1998; Kubovy and van den Berg 2008): known to me from my own reading, not opened today.
  - The odds of grouping along a direction fall off exponentially with the relative distance, the same at every scale.
  - Proximity and similarity combine by **adding their log-odds**: "the whole is equal to the sum of its parts".

## The idea in three plain sentences
Each way two neighbouring notes can differ (a longer gap in time, a wider leap in pitch, a change of harmony, a change of loudness) is a separate piece of evidence that they belong to different groups. Measured against what is usual in this song, those pieces add, and the boundary falls where their sum is greatest. So the strength of a boundary is not a property of any one dimension but of how many separate reasons to part arrive at the same moment, which is why the boundaries a listener is surest of are the ones where several things change at once.

## One mathematical object
- For neighbouring notes i and i+1, and each dimension d (gap between onsets; size of the pitch step; and, where told, a change of chord, a change of loudness), the **relative distance** r_{d,i} = Δ_{d,i} / (median of Δ_d over the song).
  - It is scale-free: a gap counts only against the song's usual gap.
- **The log-odds that i and i+1 are in one group:** ℓ_i = −Σ_d α_d (r_{d,i} − 1).
  - An exponential law in each dimension, its logs added across dimensions.
  - α_d is the sharpness of the law in dimension d. Kubovy measured it in vision; here it is taken as 1 in every dimension until it can be derived. That is said as a choice, not hidden.
- **A boundary** is a local minimum of ℓ: a gap lower than both its neighbours. Its **strength** is how far below them it lies.
- **The commit rules of JOB_B** (a lengthened note, a silence, a reset) are three dimensions of this one sum, read online.

## One made-up example, by hand
- Eight notes. The gaps between onsets are 1, 1, 1, **2**, 1, 1, 1 beats (median 1). The pitch steps are 2, 1, 2, **4**, 1, 2, 1 (median 2).
  - Between notes 1 and 2: ℓ = −[(1/1 − 1) + (2/2 − 1)] = **0**.
  - Between notes 2 and 3: ℓ = −[0 + (1/2 − 1)] = **+0.5** (a small step binds).
  - Between notes 4 and 5: ℓ = −[(2/1 − 1) + (4/2 − 1)] = −(1 + 1) = **−2.0**.
  - The whole row is 0, +0.5, 0, **−2.0**, +0.5, 0, +0.5.
- **The one boundary is between notes 4 and 5, with strength 2.5 below its neighbours.** Either cue alone would have given −1. Together they give −2, and the odds of "one group" fall by a factor e² ≈ 7.4.
- **If the long gap fell at notes 4 and 5 but the wide leap at notes 6 and 7,** there would be two weak boundaries, −1 and −1, and a listener less sure of either. Boundaries where the cues coincide are the strong ones.

## Why it must be so
A listener deciding whether two notes came from one group has several independent signs. If the signs are independent given the answer, the rule of probability multiplies their likelihood ratios, and so **their logs add**. That is not a custom of perception; it is what any listener who weighs evidence correctly must do, and the Bayesian foundations in the Gestalt review say the same of vision. The scale-free form follows because a listener does not know the song's units in advance, and can judge a gap only against the gaps it has heard. **The one cause, joined:** a boundary is committed when the summed evidence against continuing is strong enough to revise the group, and that evidence can only arrive after the group's last note.

## What it says that our present equations cannot say
Our set has no grouping at all except the listener's close cue (a lengthened home note at a strong place) and the lines and sections it is told. This page turns grouping into one additive quantity over every dimension the notes carry. Its boundaries have a strength, so a song's form is found as a hierarchy: the strongest minima are its sections and the weaker ones its lines and figures. It also gives JOB_B's three commit cues a common currency, so they need not be three separate rules.
