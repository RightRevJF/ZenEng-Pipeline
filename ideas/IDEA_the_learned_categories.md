# IDEA_the_learned_categories: what counts as "the same" is taught by how the song's own values are spread (research vectors, fifth field, 24 Dec 15:25 ET)

## The source, and how much of it I read
- **Maye, Werker and Gerken (2002)**, "Infant sensitivity to distributional information can affect phonetic discrimination", *Cognition* 82, B101–B111: abstract and first page (Arizona open copy), and summaries in later papers (PMC).
  - Infants of 6–8 months heard sounds from one continuum, either with two peaks of frequency (bimodal) or with one (unimodal).
  - At test, only the bimodal group told apart tokens from the two ends.
  - Both groups had heard the two test tokens equally often. So the difference is the shape of the spread, and the later papers read it as lost sensitivity in the unimodal group.
- **Maye, Weiss and Aslin (2008)**: abstract. A bimodal spread can also *raise* infants' discrimination of a hard contrast, and the gain carries to an unfamiliar contrast that shares the same feature.
- **Background, known to me and not reopened:**
  - Werker and Tees (1984): by twelve months infants stop telling apart foreign contrasts they once could.
  - Kuhl (1991): the "magnet": sounds near a category's best instance are heard as closer to it than they are.

## The idea in three plain sentences
A listener does not keep each value it hears exactly; it keeps which kind it was, and the only place it can learn the kinds is the spread of values heard so far. If the values heard cluster in two heaps, it makes two kinds, and two values on either side of the gap are then heard as further apart than they are; if they lie in one heap, it makes one kind, and the same two values are heard as nearer. So the same pair of notes can be clearly different in one song and nearly the same in another, and what decides it is how all the other notes were spread.

## One mathematical object
- Values x₁…x_n on one dimension (here, note length in beats; it could be leap size).
- **Split the values at their mean, and let R = (sum of squares within the two halves) ÷ (total sum of squares).**
  - A single bell-shaped heap split at its mean always leaves R ≈ 1 − 2/π = **0.36**.
  - So **two kinds are learned when R is well below 0.36**, and one kind when R is near or above it. This threshold is fixed by the bell's own shape, not by any song.
- **Hearing a value x of kind c,** with centre μ_c, the value is drawn toward that centre: x′ = (1 − λ)x + λμ_c, with λ = ½ stated as a choice.
- **The heard distance** between x and y is |x′ − y′|.

## One made-up example, by hand
- **Song P, fourteen note lengths:** six of ½, one of ¾, one of 1¼, six of 1½. The mean is 1.
  - Split at 1, the halves have means 0.536 and 1.464, and **R = 0.107 / 3.125 = 0.03**: two kinds.
  - Heard: ¾ → 0.64, 1¼ → 1.36. **Heard distance 0.71**, from a true 0.5.
- **Song U, fourteen note lengths:** ½, ¾, 1, 1, 1, 1¼, 1½, ¾, 1, 1, 1¼, 1, ¾, 1¼. The mean is again 1.
  - Split at 1, **R = 0.328 / 0.875 = 0.37**, which is what one bell gives: one kind, centre 1.
  - Heard: ¾ → 0.875, 1¼ → 1.125. **Heard distance 0.25**, from the same true 0.5.
- **The same two notes, ¾ and 1¼, heard nearly three times further apart in P than in U.**

## Why it must be so
A listener of finite memory keeps kinds, not exact values, and kinds have to come from somewhere; before a song has taught any, the only evidence is how the values it has heard so far are spread. A gap in that spread is the one sign that two kinds are there, so where there is a gap the listener puts a border, and a border, once placed, makes everything on one side alike and everything across it unlike. The kinds are learned from what was heard and then bend what is heard next, an order that does not run backwards. It is my one cause at the level of values: the listener commits to its kinds as early as the spread allows and revises them only by what comes after.

## What it says that our present equations cannot say
Our set compares raw values: lengths, leaps, distances in pitch. This page says that *how different two values are* is learned per song, from the spread of all its values. Consequences no raw measure can give:
- "A long note" (IDEA_end_weight, IDEA_the_learned_cue) exists as a kind only in a song whose lengths fall in two heaps; in a one-heap song the same note is just a little longer.
- A varied return (IDEA_the_template) is cheap when its change stays inside a kind and dear when it crosses a border.
- A song can widen or narrow its own distinctions as it goes, by how it spreads its values.

It joins test songs' learner, which would learn the kinds, and formulas' ledger, where a border crossed is paid and a change inside a kind is not.
