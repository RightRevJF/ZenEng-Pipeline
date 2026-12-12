**Mantra: engine checked (TRIED.md §10: the brainstorm's conserved core, physicist's stiff and sloppy directions, evolutionist's idea 3 with its predictive step, never run; the mathematician's cautions: per-song spectra track the number of versions, and "fix little" is maximised by a one-note song unless distinctness is held; the songwriter's prior on what covers keep and his warning that clock-time alignment mistakes phrasing for change; the producer's promoted part; Janssen, Burgoyne and Honing 2017 on folk phrase survival, in the paper); goal (make exact the room's sentence, "a great song fixes a small, unmistakable core and leaves the rest open", so a single song's core can be read from its notes and written); mathematics first (this page: definitions, data named, predictions and kill rules, before any version is read).**

# T2. The small fixed core: conservation across versions, and what it forbids

## Definitions
**A family** is a set of versions of one tune: variants of a folk tune assigned to one tune family by experts, or the kept and set-aside sides of one of our songs.

**Alignment, by phrase, not by clock** (the songwriter's warning). Versions are cut at phrase ends; phrase k of each version is aligned to phrase k of the family's medoid (the version with the least summed distance to the others) by a global alignment over notes, cost = |scale-degree difference| (pitch class against the tonic, in semitones, folded to ±6) + 2 × |difference in metric weight class| (downbeat, other beat, off-beat), gap cost 3. Constants fixed now, not tuned.

**A site** is a note of the medoid. For each other version v, **c(i, v) = 1** if the note aligned to site i has the same scale degree and the same metric weight class, else 0 (a gap counts 0). **Conservation C(i)** = the mean of c(i, v) over the family's other versions.

**Core share κ** = the share of sites with C ≥ 0.8; **loose share λ** = the share with C ≤ 0.4; **middle share μ** = 1 − κ − λ. **Sharpness S = 1 − μ** (a core sharply bounded from a loose remainder has few sites in between).

**The n problem** (the mathematician's): C's spread depends on how many versions a family has. Every family is read at **K = 8 versions, drawn 20 times at random**, and the readings averaged; families with fewer than 8 are not read.

## The conjecture, as mathematics
A great song's sites fall into two kinds: a **small** core (κ small) that every version keeps, and a **large** loose remainder that versions change freely, with **few sites in between** (S high). Conservation is bimodal, not graded.

**What it forbids:**
1. A family whose sites are all equally fixed (C high and unimodal: no room left for the singer).
2. A family with no fixed sites (C low and unimodal: no song to recognise).
3. A graded middle (μ large): a tune whose notes matter by degrees, none decisively.
The one-note song (the mathematician's trap) is excluded by requiring the core to be **distinct**: the core's notes, taken alone, must identify the family against the other families (see T2d).

## Data, named before any reading
- **Primary: Meertens Tune Collections, MTC-FS-INST 2.0** (18,618 pieces, tune families assigned by experts on melodic similarity, kern, CC BY-NC-SA 3.0, 61 MB, held outside the repository). Families with 8 or more versions.
- **Second, away from home:** none lawfully whole is yet in hand. Hymnal printings of one tune across books need a source other than Hymnary.org (barred); PDMX (public domain and CC0 only) may hold several arrangements of one public-domain hymn tune, to be checked by title before any reading. Essen's variant groups are mostly several tunes to one text and are **not** families.
- **Verification only, our songs:** the P1 pairs (kept and set-aside sides of one song).
- **Never:** TheSession.org.

## Predictions and kill rules (each written now)
**T2a, structure.** Against a null that keeps each version's number of changed sites but scatters them at random over the sites, real families have **higher S** (fewer middle sites).
- Predicted: S above the null's 95th percentile in **70% or more** of families.
- **Kill: in under 60%.** Then conservation is graded, not bimodal, and the sentence is wrong as mathematics.

**T2b, what the core holds** (the songwriter's prior, written now). Core sites over-represent phrase-final notes and downbeats, and the first note after the opening pickup.
- Predicted odds ratio **1.5 or more** for phrase-final sites and for downbeats, against the family's other sites.
- **Kill: under 1.2 for both.**

**T2c, the link to spread.** Families taken up more widely (more versions; family size is the outcome here and is never used in the measure, which reads K = 8 only) are **sharper**.
- Predicted: Spearman of S against log family size, holding tune length, **+0.15 or more**.
- **Kill: under +0.10 or p ≥ .01.**

**T2d, from the page, the non-circular step.** On half the families (by family, at random), fit a plain logistic model predicting a site's conservation from that site's features **in one version** (metric weight, phrase position, scale degree's stability, duration relative to the phrase, interval in and out). On the other half, score each family's medoid alone: **DEFINITION = the mean predicted conservation of its predicted-core sites minus that of the rest**, i.e. how unmistakably one version marks its core.
- Predicted: DEFINITION relates to log family size, holding length, at **+0.10 or more** on the held-out half.
- **Distinctness check (the one-note trap):** the predicted core's notes alone retrieve the right family among all held-out families in the top 10 **more often than its same-size random subsets do**.
- **Kill: DEFINITION's relation at or under zero, or the distinctness check failing.**

If T2d holds, it is a reading of one song's notes that the engine can compute on every build: **how sharply the song marks the notes that make it itself.**

## What it is not
It is not the same-song love test (the arena's −0.09): that asked whether two hit recordings share their later love; this asks which notes travel when a tune travels. It is not Janssen 2017, which modelled whole phrases' survival (5% explained), not the bimodality of sites.

## For test songs and judging research
The alignment and conservation code is to be built once by test songs (a short script on kern files with music21); judging research runs T2a to T2d once, in that order, stopping at the first kill.
