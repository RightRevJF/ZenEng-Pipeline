**MEL**

**THREE READING-DAY IDEAS**

Living things that sing and move
24–26 December 2026

*Three proposals drawn from research on birdsong, whale song, courtship display, dance, and bodily movement. Each follows the requested five-part structure: sources and reading status; idea in plain language; mathematical object; worked synthetic example; and the kind of musical information it may describe beyond note-to-note models.*

# IDEA\_CYCLE — The song as a system for distributing its own returns

## 1. Sources and reading status

Searcy, William A., Jill Soha, Susan Peters, and Stephen Nowicki (2022). “Long-distance dependencies in birdsong syntax.” Proceedings of the Royal Society B 289:20212473. DOI: 10.1098/rspb.2021.2473. Full paper accessible; abstract, introduction, methods, and results read. Supplementary material not read.

Roach, Sean P., Luke C. McLean, Jeff W. MacLeod, and Leslie S. Phillmore (2024). “Seasonal changes in Hermit Thrush (Catharus guttatus) song syntax.” Avian Research 15(2):100171. DOI: 10.1016/j.avrs.2024.100171. Abstract and selected HTML sections read; full PDF not read. The study reports song-type ordering is more rigid early in the breeding season and less rigid later.

## 2. The idea in three plain sentences

A song can organize its material over long stretches, not merely from one note to the next. In song sparrows, the number of times a song type is repeated in a bout is associated with how long the bird waits before singing that type again. This suggests that a musical passage can be understood partly by how it distributes, withholds, and schedules the return of its own material.

## 3. One mathematical object

For each motif bout j, let rⱼ be the number of repetitions in that bout, and let τⱼ be the number of intervening bouts before that motif appears again. A simple summary is the correlation between repetition count and waiting time:

Rₛ = corr(rⱼ, τⱼ)

This descriptive statistic asks whether longer bouts tend to be followed by longer absences.

## 4. Made-up example, worked by hand

Consider this invented sequence of motif bouts (superscripts indicate repetitions):

A¹ B¹ A¹ C¹ D¹ E¹ A² B¹ C¹ D¹ A³ B¹ C¹ D¹ E¹ F¹ A¹

For the first four appearances of A, the repetition counts are r = (1, 1, 2, 3). The corresponding waits until the next A are τ = (1, 3, 3, 5) intervening bouts. Their means are r̄ = 1.75 and τ̄ = 3.00. The centered cross-product sum is 4; the centered sums of squares are 2.75 for r and 8 for τ. Therefore:

Rₛ = 4 / √(2.75 × 8) ≈ 0.853

In this invented example, longer A bouts tend to be followed by longer waits before A returns.

## 5. What this can say beyond note-to-note models

It describes the distribution of a song’s own material across longer spans: how long a motif occupies attention, how long it is withheld, and when it becomes available again. A model that evaluates only adjacent notes cannot, by itself, describe this scheduling of motifs over many intervening events.

# IDEA\_LINEAGE — The song as a history of transformations

## 1. Sources and reading status

Garland, Ellen C., and Peter K. McGregor (2020). “Cultural Transmission, Evolution, and Revolution in Vocal Displays: Insights From Bird and Whale Song.” Frontiers in Psychology 11:544929. DOI: 10.3389/fpsyg.2020.544929. Full text accessible; abstract, introduction, and relevant sections read.

Garland, Ellen C., Claire Garrigue, and Michael J. Noad (2022). “When does cultural evolution become cumulative culture? A case study of humpback whale song.” Philosophical Transactions of the Royal Society B 377:20200313. DOI: 10.1098/rstb.2020.0313. Full paper accessible and read in substantial detail, including methods, results, and discussion. The study analyzes nine years of New Caledonia whale-song recordings, including 214 songs from 46 singers.

Mercado, Eduardo III (2020). “Song Morphing by Humpback Whales: Cultural or Epiphenomenal?” Frontiers in Psychology 11:574403. DOI: 10.3389/fpsyg.2020.574403. Full text accessible; abstract, introduction, and phrase-morphing section read.

## 2. The idea in three plain sentences

Whale song is organized in nested levels: sound units form phrases, phrases form themes, and themes occur in ordered songs. Across time, song traditions can acquire, split, alter, and discard material, and sometimes one population-wide arrangement replaces another. A song can therefore be represented not only as a sequence of notes but also as a lineage of ordered transformations.

## 3. One mathematical object

Represent a phrase as a sequence of pitch intervals pₜ = (d₁, …, dₙ). Let the transformation from one phrase version to the next be an ordered sequence of edit operations: insertion (I), deletion (D), or substitution (S). Preserve the order of the operations:

𝓛 = (E₁, E₂, …, Eₜ₋₁)

Here Eₜ is the ordered edit sequence that transforms pₜ into pₜ₊₁. The object is a history, not merely a count of how many edits occurred.

## 4. Made-up example, worked by hand

Start with the invented interval phrase:

A = [2, 2, −1, −3]

Apply three operations in order:

1. Insert +2 at the end: [2, 2, −1, −3, 2].

2. Substitute the third interval, −1 → −2: [2, 2, −2, −3, 2].

3. Delete the final +2: [2, 2, −2, −3].

The recorded lineage is:

𝓛 = (I\_end(+2), S₃(−1→−2), D\_end(+2))

The order matters. Applying the same three operations in reverse order to the original phrase does not produce the same result; it produces [2, 2, −2, 2].

## 5. What this can say beyond note-to-note models

A lineage representation distinguishes passages that may sound identical in their present form but arrived there through different sequences of changes. It preserves ordered ancestry: what was added, altered, or removed, and in what order. A model that scores only the current notes has no direct representation of that history.

# IDEA\_MOTOR\_CYCLE — The phrase as a completed bodily action

## 1. Sources and reading status

MacGillavry, Thomas, Yannick Jadoul, and Leonida Fusani (2025). “Dancing male riflebirds create a dynamic sensory trajectory that guides female choice.” Current Biology 35(21):5344–5352.e6. DOI: 10.1016/j.cub.2025.09.009. PubMed abstract and bibliographic record read; full paper not read. The abstract reports that male Victoria’s riflebird displays begin slowly, accelerate, and reach a fast-tempo plateau; all mating displays reached that plateau.

Barske, Julia, Barney A. Schlinger, Martin Wikelski, and Leonida Fusani (2011). “Female choice for male motor skills.” Proceedings of the Royal Society B 278(1724):3523–3528. DOI: 10.1098/rspb.2011.0382. Full text accessible and read. The study reports female golden-collared manakins preferred males performing particular dance movements faster.

Charnavel, Isabelle (2019). “Steps Toward a Universal Grammar of Dance: Local Grouping Structure in Basic Human Movement Perception.” Frontiers in Psychology 10:1364. DOI: 10.3389/fpsyg.2019.01364. Full article accessible; abstract, framework, experiment, and conclusion read. Changes in body part, orientation, level, direction, speed, and movement quality are discussed as cues to grouping.

Repp, Bruno H., and Yi-Huang Su (2013). “Sensorimotor synchronization: A review of recent research (2006–2012).” Psychonomic Bulletin & Review 20(3):403–452. DOI: 10.3758/s13423-012-0371-2. Abstract and bibliography read; full paper not read.

## 2. The idea in three plain sentences

A phrase can be treated as a bodily action that must reach a state from which the body can begin again. Rhythmic movement is organized around cycles, while dance perception can group movement through changes in speed, direction, orientation, and bodily configuration. On this view, a phrase may feel complete when its timing returns the body to a usable starting phase, rather than merely because its final note has a particular relation to its first note.

## 3. One mathematical object

Let tᵢ be note-onset times, Δᵢ = tᵢ₊₁ − tᵢ the inter-onset intervals, and T an inferred basic movement period. Define the phase accumulated by the phrase and its distance from the starting phase:

Φ = 2π ((Σᵢ Δᵢ / T) mod 1)

Cₘ = |1 − e^(iΦ)|

Cₘ is zero when the phrase ends at the same phase at which it began; it reaches 2 when the phrase ends halfway around the cycle.

## 4. Made-up example, worked by hand

Suppose the basic movement period is T = 0.5 seconds and the invented inter-onset intervals are:

Δ = (1.0, 0.8, 0.7, 0.5, 0.5, 0.5) seconds

The total duration is 4.0 seconds. Dividing by the cycle period gives 4.0 / 0.5 = 8 cycles. The fractional part is zero, so:

Φ = 2π(8 mod 1) = 0

Cₘ = |1 − e^(i0)| = |1 − 1| = 0

The onset rate accelerates across the sequence (1, 1.25, about 1.43, 2, 2, 2 onsets per second, using the reciprocal of each interval), then holds the faster rate across the final three intervals. Despite that acceleration, the phrase ends at the initial cycle phase.

## 5. What this can say beyond note-to-note models

It describes a phrase as a completed bodily action, including whether the timing leaves a performer or listener at a phase from which another action can begin. A note-sequence model can describe pitch and interval relationships, but this object adds a proposed relationship between phrase timing and a recurring movement cycle.

# Consolidated note

These three ideas operate at different scales. CYCLE concerns the scheduling of recurring material across many bouts or sections. LINEAGE concerns the ordered history by which musical material changes. MOTOR\_CYCLE concerns the timing of a phrase as a bodily action that returns to a reusable phase.

The examples are invented mathematical illustrations, not observations from human or animal participants. The formulas are candidate representations of the ideas, not validated measures of musical quality.

References and reading-status statements are included so a subsequent researcher can locate the sources and distinguish full-text reading from abstract- or section-level access.
