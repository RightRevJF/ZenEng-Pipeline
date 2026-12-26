# IDEA: how much it teaches (test songs, 23 Dec, at the writer's word 18:10)

## Source, and how much was read
- Bialek, Nemenman and Tishby, "Predictability, complexity, and learning" (Neural Computation 13, 2001; arXiv physics/0007070). Read the abstract only.
- Rissanen's minimum description length, from what I already knew (no new reading): a model with k parameters costs about (k/2) log₂ n bits to state from n data.

## The idea in three plain sentences
The past of a song tells you something about its future, and how much it tells you can grow in three ways as the song goes on. It can level off, as with a loop or noise; it can grow slowly, as the song keeps teaching a fixed number of things; or it can keep growing, as the song keeps teaching new things. The reading is the number of things a song teaches that the listener can actually learn, and that number is zero both for a loop and for noise.

## The mathematical object
Predictive information is I_pred(T) = I(past T ; future T). Its divergent part is the measure of a song's complexity, in Bialek and colleagues' sense. On one song, with a learner that only grows, read the part of its code length that does not grow in step with the song:

  S₁(n) = L(n) − r · n,   where r is the cost a line once everything is learned.

Then the **taught dimension** is

  d = 2 · [ S₁(n) − S₁(n/2) ] / log₂ 2.

d = 0 when the learning is finished by halfway (a loop) or never starts (noise). d > 0 when the second half still teaches.

## A made-up example, by hand
The same toy learner. The song is eight lines: verse (abcd, efgh), chorus (ijkl, ijkl), verse (abcd, efmn), chorus (ijkl, ijkl).

- **Costs:** 16, 16, 16, 1 for the first half; 1, 12, 1, 1 for the second (efmn costs e2 + f2 + m4 + n4).
- **Totals:** L(4) = 49, L(8) = 64. With r = 1 a line, S₁(4) = 45 and S₁(8) = 56.
- So d = 2 · 11 = **22**. The second verse's new end, "mn", is still teaching.
- **A loop** of eight lines of abcd: S₁ = 15 at both halves, so d = 0.
- **Eight unrelated lines:** r = 16 and S₁ = 0, so d = 0.

## What it says that our present equations cannot
Our equations ask how a song uses what it holds. This asks how much the song gives a listener to learn, counted in the units learning theory uses for model size. It also puts the loop and noise at the same zero for one reason, without two rules.

## Why it must be so
What a listener carries from what it has heard to what comes next is the only thing that can shape what it expects. That carried part is the information between past and future. Bialek and colleagues argue that, under a few plausible conditions, the part of it that keeps growing is the only consistent measure of how much structure a sequence has. A loop can carry only a bounded amount, which is where in the cycle you are. Noise carries none. So a song can give a listener more than a loop only by teaching more things that the listener can carry forward. That is a fact about any learner that predicts, not about any style. The one cause is the same as on IDEA_progress_to_the_end.
