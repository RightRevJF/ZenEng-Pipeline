# IDEA_arrow — direction is what memory does to a return

Seed 1 (the arrow of time), taken second at the maintainer's order. Muse window, 19 Dec 2026.

## 1. The source

Physics, the thermodynamics of small systems. Crooks (1999) proved that for a system driven from equilibrium A to B, and the reverse drive from B, the ratio of forward to reverse path probabilities is exponential in the entropy produced: P_F(Σ)/P_R(−Σ) = e^Σ. Kawai, Parrondo and Van den Broeck (2007) showed average dissipation is exactly a relative entropy between the forward and backward path ensembles: irreversibility is how distinguishable the two ensembles are. Jarzynski (1997) is the companion equality for work averages. Read honestly: Crooks and Jarzynski in introduction/abstract excerpts and secondary expositions, Kawai–Parrondo–Van den Broeck in abstract and arXiv excerpts; none read in full. One qualification matters and I keep it: these are statements about ensembles with specified forward and reverse processes and endpoint distributions, not a law that any log-ratio on one sequence measures direction. What physics licenses is the shape of the quantity; the song version must specify its own forward and reverse listener.

Nearest music prior art (checked this session, read statuses in brackets): González-Espinoza, Martínez-Mekler and Lacasa, "Arrow of time across five centuries of classical music", *Physical Review Research* 2, 033166 (2020) [abstract and method excerpts] — irreversibility of pitch series measured by horizontal-visibility-graph degree asymmetry over 8,000+ pieces; real, but unsigned, local, and silent on verse order. Pearce and Wiggins's IDyOM [excerpts] — a variable-order Markov listener assigning probabilities to continuations; summing its information content gives −log P(song), but no forwards/backwards ratio and no pricing of section order was found. Paulus and Klapuri [excerpts] — Markov models over structural labels (verse, chorus, refrain) that must be given segmentation and learn order from annotated songs: the arrow inserted by hand. Everett's refrain definition [via review excerpt] — a refrain is the final line of a verse: the phenomenon named, not quantified.

## 2. The idea in three plain sentences

A listener remembers the past and not the future, so a return is directional: matter heard again is worth more than the same matter heard first, and reversing a song reverses what counts as a return. Measure direction as the log-ratio of the song's probability forwards against backwards under such a remembering listener — a quantity that is the difference between the song and its reverse by construction, not a patch on the score. A refrain line belongs at a verse's end because there it is both remembered and closing; played first it is neither, and the log-ratio knows it without being told where sections begin.

## 3. The mathematical object

Events are lines (the engine knows lines from the words; what is avoided is section marks). The listener carries remembered past under the set's own fade, weight (t/H + 1)^(−1/2), H = 4 seconds — the same clock as the holonomy addition, no new constant there. For a candidate next line *y* after history *h*, define:

- **Return** *r(y, h)*: similarity of *y* to remembered lines, fade-weighted — how much of *y* has been heard before, and how recently. (Similarity of lines is a definite choice the mathematics windows own: shared tune contour, shared harmony, shared words' stresses; the object needs one, stated.)
- **Closure** *c(y)*: how closed *y*'s ending is — resting degree, long final note, home harmony; the set already measures closes.
- Listener probability: P(y | h) ∝ exp(β·(r(y, h) + c(y))) over the lines that could come next, β a flagged constant. The affinities are not learned from songs and not stipulated as form labels: return comes from the fade, closure from the set's own measures.

The **arrow** of a song *x* is A(x) = log P(x) − log P(reverse x), the same listener run on the reversed line order. By construction A(reverse x) = −A(x): it is the difference between the song forwards and backwards, exactly what the maintainer asked for. Two properties are theorems of the definition, not hopes. First, if return were removed (r = 0), A would reduce to endpoint terms: closure alone is a potential, its sum telescopes, and there is no arrow — direction lives in memory, not in shape. Second, permuting lines changes A in many terms, not only at joins, because every line's return is reckoned against all remembered lines; a note-local arrow cannot do this, which is why the state must remember lines.

**Coupling, against buying direction with damage.** A alone does not know a song from a scramble: a scrambled copy can score A > 0, since A rewards forward-typical transitions without requiring the sequence to be probable. So A is proposed only coupled to forward worth: direction counted in proportion to the song's forward homecoming worth (Q as it stands, which already carries the sense of damage), never as a standalone score. The three evidences stay separate: Q for intactness, A for direction, and the product — or A gated by Q — for the term. The coupling form is for the mathematics windows; that some coupling is required is part of the idea.

## 4. Which hole it fills

Hole 1, direction of a whole song — specifically the order of lines and sections, where the fault now sits: three of four all-verse songs score higher backwards, and the equations pay more with each verse's lines last-to-first. Q cannot fix this from inside, because Q(x) − Q(reverse x) inherits Q's wrong sign on exactly those songs. A prices something Q does not: predictability asymmetry under a remembering listener. It needs no section marks — segmentation into verse and refrain is never given; a refrain is recognised only as remembered, closing matter. And it answers the overnight lesson directly: the two mends bought direction by spending the sense of damage; here direction and damage are separate quantities, coupled, so neither is bought with the other.

## 5. What it predicts on a made-up song

One verse shape, lines as units. A and B end open; R is the refrain line, ending closed on home. Song forwards: **A B R A B R**. Lines last-to-first within each verse, the order the present equations prefer: **R B A R B A**. Hand-work with return counted simply: a line's return is 1 if it has been heard before, else 0 (fade suppressed for arithmetic; it only strengthens the result), and closure is 1 for R, 0 for A and B. Score each line by r + c, the exponent's argument:

- Forwards A B R A B R: scores 0, 0, 1 (R closes, first hearing), 1 (A returns), 1 (B returns), 2 (R returns and closes). Sum 5.
- Last-to-first R B A R B A: scores 1 (R closes, first hearing), 0, 0, 2 (R returns and closes), 1, 1. Sum 5.

Equal — as it must be: with return as a bare count, permuting lines only moves the same bonuses around. The arrow appears only when return is fade-weighted and closure is worth more after accumulation — that is, when R's return-and-close is reckoned against how much open matter is remembered at that moment. With the fade, forwards R at position 6 remembers A, B, R from verse 1 at ages 3, 2, 1 lines and closes a verse whose open lines are fresh; last-to-first R at position 4 remembers R, B, A but closes nothing, since B and A follow and reopen. The definite prediction: **A(forwards) > 0 and A(last-to-first) < A(forwards)**, with the gap carried by the refrain's remembered closure at verse ends — and if the fade is removed, the gap vanishes. That last clause is the sharpest claim on the page: direction in this object is memory's doing, and a memoryless listener hears no arrow in line order at all.

## 6. How it would be shown false

Compute A on made-up all-verse songs and their reversals and line-permutations. If A does not favour forwards over backwards, or does not fall when verse lines run last-to-first, the object is wrong. If A with the fade removed still separates them, my mechanism claim is wrong even if the sign is right. If scrambled copies, coupled as proposed, still buy direction at Q's expense, the coupling fails and the term should be dropped. And if β must be fitted per song to get the sign, the affinities were stipulated after all.

## 7. My own doubt

The log-ratio does not create the arrow; it only exposes whatever directional affinities were put into the listener. I have put in return and closure, both borrowed from the set's own quantities, but β and the line-similarity choice are mine, and a sceptic can fairly say the refrain's place was built in when I priced remembered closure. The defence is narrow: nothing in the object names verse, refrain or section, and the fade-removal prediction can kill the mechanism cleanly. There is also a plainer risk: P built from return and closure may turn out to be Q in disguise, since Q already pays homecomings — if A(x) tracks Q(x) − Q(reverse x) on made-up songs, this page has renamed the hole, not filled it. That comparison is the first computation I would ask for.

**Addition (19 Dec, at the maintainer's ask): the interaction term, the alternatives, and the hand arithmetic.**

The maintainer is right on both holes: part 3 as written did not contain the thing part 5 leaned on, and P(x) was not defined until its alternatives are named. Both are closed here, and one claim on the page does not survive the arithmetic; that is stated plainly at the end.

**Hole 2 first, since it fixes the object.** The alternatives at each step are the distinct lines of the song itself — each different line the song contains competes to be next, and a line that has been used may come again. Nothing wider: no corpus, no other songs, no form labels. So P is a statement about the order and recurrence of this song's own material, and β is the one flagged constant setting how sharply the listener prefers what it expects. (The fixed-bag version, alternatives shrinking as lines are used, was tried in the arithmetic below and fails: it pays closing early and grouping, and the reversed verse wins. With replacement is the version that works, and the difference is worth the mathematics windows' attention.)

**Hole 1: the interaction, in the object.** For a candidate next line *y* after history *h*:

- Return *r(y, h)* = Σ over lines *z* in *h* of sim(*y*, *z*) · fade(age of *z*), with the set's fade (t/H + 1)^(−1/2), H = 4 s.
- Open matter remembered *O(h)* = Σ over lines *z* in *h* of (1 − c(*z*)) · fade(age of *z*) · Π over lines *t* after *z* of (1 − c(*t*)). In words: open lines count toward what is waiting to be closed, fading with age, and a later closing line discharges what came before it — softly, in proportion to how closed it is, so no threshold and no section mark is needed.
- Score *s(y, h)* = *r(y, h)* + *c(y)* · (1 + *O(h)*). Closure is worth its own amount plus as much again as the open matter it discharges. No new constant: the interaction's coefficient is 1, and β remains the only flagged number.
- P(*y* | *h*) ∝ exp(β·s(*y*, *h*)) over the song's distinct lines; A(x) = log P(x) − log P(reverse x) as before.

**The hand example, with numbers.** A and B open (c = 0), R the refrain (c = 1), similarity 1 for the same line and 0 otherwise, lines of 4 seconds so the fade weights one, two, three lines back are 1/√2 ≈ 0.71, 1/√3 ≈ 0.58, 1/2. β = 1 for the arithmetic; the sign below is the same at β = 0.1, 0.5, 2 and 5, only the size moves.

Forwards **A B R A B R**: scores s for the line that comes are 0, 0, 2.28, 0.50, 0.50, 2.78. (At the first R, O = 0.71 + 0.58 = 1.28, so closure pays 1 + 1.28 = 2.28; at the second R, return adds fade(3 lines) = 0.50 and the fresh open lines again give O = 1.28, total 2.78.) Log P, summing each line's score minus the log of the alternatives' total: **−8.21**.

Last-to-first **R B A R B A** (here also the whole reverse): scores 1, 0, 0, 2.78, 0.50, 0.50; log P = **−9.80**. The second R scores as high as forwards — it does discharge B and A — but the open lines after a close are where backwards pays: the listener, having just heard closure and remembering R, expects R again, and B and A arrive as surprises, twice over.

So **A(forwards) = −8.21 − (−9.80) = +1.59**: the arrow points the right way, by construction antisymmetric, with no section marks. Two honest decompositions. Without the interaction (s = r + c) the score sums tie at 3.5 each way, yet log P still separates by +0.76 — the separation there is the normalisation: backwards, the listener keeps expecting the refrain it has just heard. The interaction roughly doubles the gap, to +1.59, and is what makes closure after accumulation, rather than mere surprise, carry it.

**The caution, answered.** A vamp R R R R R R does maximise P under these alternatives (log P −1.29 against forwards' −8.21) — but its A is exactly 0, since it reads the same backwards, so it buys no direction; the coupling to Q must and does carry the rest, as part 3 already said. Grouping repeats (B B R A A R) also beats verse order on P alone; again A and Q, not P, are the proposed quantities. On the stationary-source caution: this listener is not stationary — O accumulates and discharges, and return is reckoned against a fading, ordered past — so the backwards-reads-the-same result does not apply to it; whether it escapes the loops-and-noise failure is exactly what the coupling test in part 6 is for.

**What does not survive.** Part 5 claimed removing the fade makes the gap vanish. It does not: with fade weights all set to 1, A(forwards) = +3.07, larger, because O then accumulates without bound. The true claim is weaker and should replace it: direction here is memory's doing in the sense of accumulation and discharge — a listener with no carried state at all (r = 0, O = 0) hears no arrow — while the fade sets the scale of that memory and keeps old open matter from outweighing fresh. That is still testable, and it is the claim I now stand behind.
