# I2. What the notes can rank: a bound from invariance (test songs, derivation 2)

**Mantra: engine checked** (TRIED.md §4: the arena's same-work test, 745 works and 1,713 hit recordings, intraclass correlation of love −0.090, −0.101 with the performer held; §4's written-tune families, all failed; §4's passes, all features of the recording's sound; Window 213 on I1); **goal** (what the better of two sound songs has more of, and before that, which "better" the notes can see at all); **mathematics first** (no song opened; one lemma and the project's own recorded number).

Research vectors' M2 has not been read.

## Written first, as the maintainer asked (18:35): what the better song has more of
Invariance taken through the tonal frame (I1) gives only a floor. **I say so, and I do not change ground yet.** Taken one step further, invariance gives something the project lacks: a bound on how well *any* measure read from the notes can rank, and against which yardstick. It does not name what the better song has more of. **It says which kind of "better" the notes can name at all.** The next derivation (I3) changes ground to name it.

## Axioms
1. **A song is the same song in every faithful performance:** under transposition, a change of tempo within the identification band, octave and timbre (I1's axioms 1 to 3: Dowling and Bartlett 1981; Andrews et al. 1998; Krumhansl and Kessler 1982).
2. **A measure "from the notes alone" of a song reads its invariant content:** the melody in scale steps and relative durations, its words, and its harmony by function. By axiom 1 these are the same in every faithful performance of the work. *(This is a definition: it is what "the song" means apart from a record.)*
3. **The project's own measurement:** across hit recordings of the same work, love (the arena's measure of lasting love, as TRIED §4 reports it; its exact definition is not in TRIED) has an intraclass correlation of −0.090, and −0.101 with the performer held (745 works, 1,713 recordings; TRIED §4). The point estimate is at or below zero. The arena's data is gone, so its confidence interval is not in the record.

## Steps
1. **A notes-alone measure is a function of the work.** By axioms 1 and 2, a measure V that reads only the invariant content takes one value on every faithful recording of a work w: V(r) = g(w(r)).
2. **The lemma.** Let Y be any outcome of a recording, and decompose its variance: Var Y = Var(E[Y | w]) + E[Var(Y | w)].
   - For any g, Cov(g(w), Y) = Cov(g(w), E[Y | w]) (by the tower rule).
   - By Cauchy–Schwarz, that is at most sd(g) · sd(E[Y | w]).
   - So **corr²(V, Y) ≤ Var(E[Y | w]) / Var Y = ρ_w(Y)**, the share of Y's variance that lies between works: the population intraclass correlation.
   - Equality holds only when g is a linear function of E[Y | w].
3. **The bound applied.** By axiom 3, the estimated ρ_w for recording love is at or below zero. **So no notes-alone measure can be expected to correlate with recording love beyond chance**, however it is built. The estimate is a point, and its interval is lost. If the true ρ_w were, say, 0.05, the ceiling on |r| would be 0.22, and on the arena's split such a measure would still need ρ_w well above zero to be seen.
4. **What it explains in the record.** The arena's written-tune families failed on that yardstick (TRIED §4), as the bound requires. Its passes were all features of the recording's sound (concentrated spectrum, sound unlike its years, sparse onsets): features of r, not of w, which the bound does not limit. T1(a) found the page carries onset density but not the spectral concentration that passed.
5. **What a notes-alone ranking can aim at.** Only outcomes with ρ_w well above zero: properties of the work shared by its performances. Three are held or named in the project:
   - the work's re-performance by others (covers within era, SecondHandSongs; the arena used it in G beside popularity, and the two were not separated in TRIED's rows);
   - a folk tune's spread (MTC family size; T2c read it);
   - the writer's own judgement of the written song (P1, choices between notes, not records).
   - For each, ρ_w is 1 by construction, so the bound is no obstacle. Whether any notes-alone measure predicts them is open.

## The law (a bound)
**For any measure read from the notes alone and any outcome Y of a recording, corr²(measure, Y) ≤ ρ_w(Y), Y's between-work share.** On recording love, as the arena measured it, ρ_w is estimated at zero. So the notes can rank works only against outcomes the works carry, never against the love a record earns.

**Why this law and no other.** It is the only constraint that follows from invariance alone, with no model of the listener: the notes fix the work and nothing more. It is a theorem given axioms 1 and 2. Its numerical force rests on axiom 3's single estimate.

## What it implies for the framework (not a measure, a rule for choosing yardsticks)
- A ranking derivation must name a work-level outcome. Of the yardsticks held, recording popularity is ruled out for notes-alone measures. The writer's choices (P1), covers by other performers, and a tune's spread in oral tradition are not.
- The arena's G mixed popularity and covers. A notes-alone measure judged by G was judged in part against an outcome the notes cannot reach. That is a reason the written-tune failures do not, by themselves, show that the notes carry nothing.

## What would show it false
1. **The lemma** is elementary. A step that does not hold would be in step 1: a notes-alone measure that differs between faithful recordings of one work. That would be a measure reading the arrangement or the performance, not the song, and it falls outside axiom 2.
2. **Axiom 3:** if a re-estimate of the same-work ICC of recording love, on any matched set, has an interval well above zero, step 3's force weakens to that interval's ceiling.
3. **An empirical breach:** a notes-alone measure (melody, words, chord functions only) that correlates with within-era recording popularity across works at r² clearly above the ICC estimated on the same data. That would show recordings of one work are not faithful in the sense of axiom 2.
4. **P1** is not the test of a bound on yardsticks. Nothing here is read on P1.

It ranks nothing. It is a bound on what ranking from the notes can reach, and it is a reason to put P1 and work-level outcomes first.
