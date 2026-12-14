**Mantra: engine checked (TRIED.md: the arena's "repetition and return" amounts failed as rankers; R3's RETURN_SPACING, Huron's shortening gaps, proposed as THEORY and never run; PR05, PR05b and way 4, killed, are about surprise and are not used here; PR09's heard present, killed, is not used); goal (the open question no measure of ours touches: of two sound songs, what the better one has more of, or in better balance); mathematics first (`coord/ORDER_mathematics_window.md`: axioms, steps, quantity, law, falsification; no song opened at any step; the numbers below are the model's, computed on no song: `code/m1_spacing_optimum.py`).**

# M1. The returns a memory keeps: the schedule of a song's recurring unit that a listener retains best

## The question, narrowed
A song that lasts is one the listener still holds when they meet it again. What a listener holds of a song first is its recurring unit: the line or figure that comes back. Given the listener's memory, **how should that unit's returns be placed in a song of fixed length** so that it is still held days later? The answer is a law with an optimum, derived below from memory alone.

## Axioms (each one sentence, with its source and constant)
- **A1.** A song's recurring unit is learned like any item in declarative memory: each hearing is a presentation, whatever key or tempo it returns in. Sources: melodies are recognised under transposition and tempo change (Dowling 1978; Attneave and Olson 1971); the spacing effect holds across materials in hundreds of experiments (Cepeda et al. 2006). **This is the derivation's one bridge from verbal to melodic memory, and it is stated as an axiom, not shown.**
- **A2.** Each presentation leaves a trace whose strength falls as a power of its age, and the traces sum: activation m(T) = ln Σᵢ (T − tᵢ)^(−dᵢ) (Anderson and Schooler 1991; ACT-R's base-level learning).
- **A3.** A presentation's decay rate depends on how active the item already is when it is presented: dᵢ = c·e^(m(tᵢ)) + a, with d₁ = a (Pavlik and Anderson 2005). Fitted constants: **a 0.167, c 0.232** (their experiment, 40 learners); **a 0.104, c 0.374** (their refit of Glenberg 1976). Both sets are carried through, and every claim must hold at both.
- **A4.** Time between sessions counts less than time within one: it is multiplied by **h = 0.031** (Pavlik and Anderson 2005).
- **A5.** The chance the item is held at a later meeting is p = 1 / (1 + e^((τ − m)/s)), **τ −0.669; s 0.252** (first set), **0.4** (second) (Pavlik and Anderson 2005).
- **A6.** The song is fixed in length D, and the unit has length L. Its n presentations start at t₁ < … < tₙ, each at least L after the last, and all inside the song.

## Steps
1. By A2 to A4, the unit's activation at the next meeting, R days after the song, is m(R) = ln Σᵢ (D − tᵢ + h·R·86 400)^(−dᵢ), with each dᵢ fixed by A3 from the presentations before it.
2. For R of days, every age is dominated by the same term h·R·86 400 (about 45 minutes at one day and 5 hours at seven), so m(R) ≈ ln Σᵢ (h·R·86 400)^(−dᵢ). **Long-term retention is then decided by the decay rates dᵢ, not by how recent the presentations were.**
3. By A3, dᵢ is larger the more active the unit is at presentation i. Activation at presentation i is high when the previous presentation was recent. So **a presentation given soon after another decays fast and adds little to what lasts.** This is the spacing effect, derived and not assumed.
4. With n fixed, retention is greatest when every presentation comes as late after its predecessor as the song allows: the returns must spread over the whole song (steps 2 and 3).
5. They should not spread evenly, though. A power-law trace falls fastest just after a presentation and slowly later. So an early gap buys a larger fall in activation, and a lower decay rate, per second than a late gap does. The optimum spends long gaps early and shorter ones late: **the gaps contract.** (Shown numerically below, at both fitted sets and across a sweep of the constants; not proved in closed form.)
6. With D fixed, adding a presentation adds a term but shortens the gaps, which raises every later dᵢ (step 3). So retention against n rises, flattens and, at long R, falls. **There is an optimum count n\***, and it is a balance between number and spacing.

## The model's numbers (no song; D and L chosen as round values)
Corrected 13 Dec 16:58 (see "Correction" at the foot): the first optimiser could stall, and the table it made is replaced.

Seven days after a 180 s song with an 8 s unit:

| Parameter set | n = 4, spread at the optimum | n = 4, evenly spread | n = 4, massed back to back | optimum count n* | gaps at n* (s) |
|---|---|---|---|---|---|
| Pavlik and Anderson | p 0.121 | 0.120 | 0.058 | 8 (even spacing: 7) | 42, 40, 31, 23, 17, 11, 8 |
| Glenberg refit | p 0.376 | 0.375 | 0.328 | 6 (even spacing: 5) | 56, 51, 34, 21, 10 |

Across 108 settings of the constants (a 0.10 to 0.25; c 0.1 to 0.5; h 0.01 to 0.1; n 4, 6, 8; same song and unit):
- **The optimum's gaps contract at every one of the 108** (first gap 1.2 to 10.7 times the last; none expands).
- **Massing costs 3 to 25% of the unit's strength** (median 15%).
- **The best spread beats even spreading by only 0.1 to 3.8%** (median under 1%).
- **n\* depends on the constants** (6 or 8 above) and is not claimed.

## The quantity, exactly enough to code
For a song: the unit U is the 2-bar stretch of the voice (intervals and durations, so transposed and re-tempoed returns count, by A1) with the most occurrences; ties go to the earliest. tᵢ are its onsets in seconds; D is the song's length; L is U's duration.
- **RETAIN7** = p at R = 7 days (A2 to A5), at both parameter sets.
- **PLACEMENT** = RETAIN7(actual onsets) ÷ RETAIN7(the optimum onsets for the same n, D and L): how near the song's own schedule is to the best its count allows. It is 1 at the optimum.
- **CONTRACT** = log(first gap ÷ last gap).

## The law (a balance, not "higher is better")
For a fixed length and count, the listener's memory keeps most of a unit whose returns are **spread over the whole song, with gaps that contract**. The two parts differ greatly in size: spreading against massing is worth about a sixth of the unit's strength, while contracting against even spreading is worth about one part in a hundred. A return massed onto the one before it, such as a refrain sung twice running or a tag repeating the hook, adds little to what lasts. And past an optimum, more returns cost more in spacing than they add in number. Of two sound songs of like length, **the one whose recurring unit is placed nearer its optimum (higher PLACEMENT, and so higher RETAIN7 for its count) is the one better kept.**

## What would show it false
- **The steps:** A3's spacing mechanism does not hold for melodic units (a memory experiment could show it; none of ours can). Or step 5 reverses under another fitted parameter set, in which case CONTRACT is dropped and only spreading stands.
- **On what we hold, P1 first:** few of the writer's pairs differ in where a unit returns. Where they do, the kept side has the higher PLACEMENT. **Kill: wrong on most of the pairs that differ.** If none differ, P1 cannot read M1, and it is said so; that is not a pass.
- **B2:** move every return of U to back-to-back at the song's end (massed): RETAIN7 falls on every song it is run on, a check of the code. **Control:** transpose every return by a tone, by A1: unchanged.
- **The law, on data already held:** among sound songs within artist, PLACEMENT relates positively to uptake (covers), holding length and n. **Kill: at or below zero at either parameter set.**
- **The warning on the page:** the arena found that amounts of repetition do not rank. M1 claims something narrower: placement at a fixed count. If PLACEMENT barely varies among real songs (most already spread their refrains), the test will have no power, and that is to be reported before the run.

## Relation to what is held
Huron's "rondo" claim, that gaps between returns shorten through a piece (vector 68's RETURN_SPACING, THEORY, never run), is here a **consequence** of memory's dynamics, with its size given. The derivation uses no surprise, no heard present and no corpus.

## Correction, 13 Dec 16:58 ET (the steps unchanged; the numbers redone)
- **What was wrong.** The first optimiser fitted gaps and then rescaled them to fit the song, which could stall. At some counts it returned schedules worse than even spacing; the first table's ragged gaps were its work. It now shares the free time by a softmax, from nine starts, with the last return at the song's end. The code is corrected in place, and the numbers above are the new ones.
- **What it changes.** Step 5 now holds without exception across the sweep. But its size is small. **So the strong, testable part of M1 is "spread, not massed". PLACEMENT among songs that already spread their returns will barely vary.** A test on it is likely to have little power, and that is said before any run. The tests that keep their power are the massed-against-spread ones: a refrain or hook that comes back to back, against one that is spaced.
- **Sharpened falsifier.** Where P1's pairs differ in massing (back-to-back returns of the unit on one side, not the other), the kept side is the less massed. Kill: wrong on most such pairs. CONTRACT is a reading only, unless judging research finds real spread in PLACEMENT on held songs before the test.

## Repair, 14 Dec (judging research, 13 Dec 18:33: the optimum masses its own last return; say where massing costs)
Judging research is right. The optimum's last gaps sit at the floor L (the tables above end in 8 s gaps), so "massed costs" was too broad. It is redone by position (`code/m1_where_massing_costs.py`: each pair in turn is forced back to back and the rest re-optimised; 8 starts each):

| set, n | massing pair 1 (first two hearings) | middle pair | last pair |
|---|---|---|---|
| Pavlik and Anderson, 4 | −3.7% | −2.7% | −1.2% |
| Pavlik and Anderson, 8 | −2.0% | −0.4% | +0.0% |
| Glenberg refit, 4 | −1.5% | −1.1% | −0.4% |
| Glenberg refit, 8 | −1.0% | −0.1% | −0.0% |

**The massing clause, repaired** (wording mended 14 Dec after judging research's `M1_REPAIR_CHECK.md`, 10:24). The cost of a massed pair falls with its place in the song at both fitted sets: it is greatest at the unit's first two hearings and least at the last. **The last pair costs nothing only at n 6 or more**; at n 4 it still costs 1.2% (first set). The 15% median of the 16:58 sweep is for the whole set of returns massed at the song's start; it is restated as that, and it holds **except for the last return**. A single massed pair costs **at most 4% of strength (e^m)**. **In RETAIN7, the law's own quantity (recall a week later), the first pair costs up to 12.3%**; the percentages in the table are of strength and are smaller than the same change read in recall. **The order of cost by place is not universal:** at c 0.1, a spacing effect weaker than either fitted set, the second pair costs more than the first at 7 of 8 sweep corners.

**Law, repaired.** Early returns of the unit must be spread; late ones may be massed. At the fitted constants, a song that sets its first two hearings of the unit back to back pays most, and a tag repeating the hook at the end pays nothing once the unit has returned six times or more.

**Falsifier, repaired.** On P1, where the two sides differ in whether the unit's first two hearings are back to back, the kept side is the one that spreads them. Kill: wrong on most such pairs. Massing late in the song is not tested; M1 predicts no difference there.

**Standing.** As the maintainer says, M1 is a floor: it says what costs a listener's memory, at a few percent, and does not rank two sound songs that already spread their early returns.
