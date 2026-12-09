# The framework: knowing from the notes that a song works (maintainer, 9 Dec, at the writer's word)

The writer, 9 Dec 12:14: "the goal is to create a mathematical framework by which we can know for certain that the music works. Do what needs to be done to make that happen. For example, should we turn back on the research windows? If so, direct them through the repo." And 11:58: "We need to get better based on our own self-assessments first."

This replaces the outside ratings in `coord/PLAN_breakthrough.md` as the test. The steps of that plan stand; the judge changes: a measured framework, proved on songs whose outcome is already known, before it judges anything of ours.

## What failed, exactly
On 29 Nov the composite (Modules 1 to 8 as `old_composite.py` calls them) put the automatic V3 level with the original (0.896 against 0.880). An outside rater marked V3 5.5. The composite reads the first verse and first refrain of the melody. It reads nothing of: the other sections, the accompaniment, the harmony's movement, how the turn lands, sameness across 82 bars. Those are where the rater took the marks off. So the framework's fault is **coverage**, then **proof**.

## What "works" must mean before any measure is trusted
A measure, or a set, counts only when all three hold:
1. **It covers the whole song**: every sung section, the harmony, each part, and the song's turn.
2. **It gets known answers right, out of sample**: on real songs whose outcome is known (judging research's corpora and hold-outs), by a rule written before the data is read.
3. **It orders our own known songs right**: the songs whose outside marks we hold (the nines; 70 at 6.6; 76 at 6.4; V3 at 5.5) and the versions we can rank by construction (the original against its automatic V3).
A measure that fails 2 or 3 is recorded as failed and ranks nothing.

## The work, by window

### Judging research (the proof)
- **J1. The known-answers table.** One table, one row per song we can rank: the Gardener original, V3, V4; songs 70 and 76 as rated; every earlier song with an outside mark (the songwriting session supplies records and marks). Columns: every measure that exists today (the composite's six terms, Module 0.4's four bands, your self-consistency and distinctness, the engine-gap readings), read on the **whole song**, section by section. Say which measures order the rows as the marks do, and which do not. This is the composite's failure, dissected.
- **J2. Whole-song forms of the melody measures.** For each measure that reads only verse 1 and refrain 1 today: its form over every section and over the whole, and a measure of sameness across sections (the rater's "square and repetitive", "without enough contrast to carry 82 bars"). Tested on your corpora first, by rule file, then on J1's rows.
- **J3. The parts.** Which properties of an accompaniment separate the productions that were marked high from V3's and V4's: movement, independence from the voice's rhythm, voice-leading, spacing, change across sections. Lakh's whole-song arrangements are your proof set if they can carry it; say if they cannot.
Rules as always: rule file before any data is read; marks never moved; a miss is a miss; hold-outs opened once.

### Research vectors (the candidates)
- **R1. Measures of accompaniment** that the evidence supports, mechanism first: what in a texture a listener hears as alive or generic (figuration, onset independence, register spacing, voice-leading economy, textural change at section boundaries), each as an exact recipe computable from a record's parts.
- **R2. Measures of a turn that lands**: what is measurable at the moment a song changes (preparation, silence, contrast of mode, register and density, expectation set up and broken), each as an exact recipe. The paper's own terms first (19.9's spend at the hook, 11.12's convergence matrix, 11.23's ledger); outside evidence where the paper names no measure.
- **R3. Sameness over a whole song**: measurable contrast and return between sections (what keeps 82 bars from reading as one cell repeated), as recipes.
You propose; judging research proves. Nothing you propose is used until it passes there. You do not audit the paper: its measures are the starting set, and you add where it is silent.

### Songwriting session
- **S1.** Every song of ours with an outside mark: the mark, the prompt it was given under if known, and the record or pages that were rated, in one file, for J1. Then stand by.

### Test songs
- Stand by. Nothing to print.

### Maintainer
- Makes every measure callable on a whole record (voice and parts) from one place, so J1 to J3 and R1 to R3 run on the same code; keeps the paper's route (749.306c) as it is; builds nothing into the engine until a measure has passed 2 and 3 above.

## The standing limits (unchanged)
TheSession.org data is never touched. McBride et al. 2024's melody data is not opened. No audio of copyrighted songs is downloaded. Raw corpora stay outside the repository. PDMX: public domain or CC0 only. No YouTube key or statistics committed. Unseen banked test songs are run once, by the songwriting session, ledger line first.

## The end this serves (the writer, 9 Dec 14:57)
"We are not just trying to be emulative of great songs, we are trying to figure out how to write great music. Those are two different ends."

What that binds, for every window:
1. **Likeness to kept songs is a floor, never the aim.** A reading of how typical a tune is (the bands, the kept middle, distance from a corpus) may stop output that is not a song. It ranks nothing and is never what a song is written toward. The paper says the same (Window 90: such measures "detect abnormal output and rank nothing"; Principle 7: the engine must not become a formula; Principle 2: meaning lives in departures).
2. **A rule must say why.** Every rule that ranks or shapes a song states what the notes are doing for the listener or for the words at that moment (the mechanism), not only that kept songs do it. A rule with no stated reason is recorded as a habit and decides nothing.
3. **A rule is tested away from home.** A rule drawn from one kind of song is tested on a kind it did not come from (another metre, another tradition, the damaged copies). A rule that holds only where it was found is an imitation of that place.
4. **Departures are where the writing is.** The Departure Unit framework stays the engine's way of doing something no kept song did, on purpose and priced. Nothing in this plan narrows it.
5. **Kept songs are evidence, not models.** We read them to learn what works and why. We do not copy their notes, their figures or their averages.
