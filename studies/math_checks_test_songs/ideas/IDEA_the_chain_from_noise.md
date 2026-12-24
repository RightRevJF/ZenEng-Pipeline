# IDEA: the chain from noise (test songs, 24 Dec; third field: passing on through finite learners)

## Source, and how much was read
- Griffiths and Kalish, "Language evolution by iterated learning with Bayesian agents" (Cognitive Science 31, 2007): the abstract and the published summaries.
- Ravignani, Delgado and Kirby, "Musical evolution in the lab exhibits rhythmic universals" (Nature Human Behaviour 1, 2016): about half the open copy, through the fetch tool (the design, the six universals and the results).
- Delgado and others' 2018 conference summary of four such experiments.

## The idea in three plain sentences
When each learner learns from the one before, the chain settles where the learners' own minds put it. For Bayesian learners who sample, it settles exactly on their prior, and how fast it gets there depends on how much each learner hears. Non-musicians who copied random drumming, each from the last, turned noise within eight generations into rhythm with a few duration categories, repeated motifs and a regular pulse, and each chain ended with a culture of its own. So the listener's own prior over songs can be made without a single existing song: run the listener-learner as a chain from noise, and see where its chains come to rest.

## The mathematical object
Let T be one generation: the learner hears a song, learns it with finite memory and sings back what it holds. The **prior made from the learner alone** is the stationary distribution π of the chain s → T(s) → T(T(s)) → …, started from noise.

A song s is read by two numbers:
- **Fidelity** F(s) = 1 − d(s, T(s)) / N: the share of its N events that survive one passing on.
- **Weight** π(s): how often chains from noise come to rest at or near s.

## A made-up example, by hand
Toy T: the learner keeps the four most frequent events it heard, and sings any other event as the most frequent one.

Generation 0 is near-noise: abca dbea fbga hbia (16 events).
- The counts are a 5, b 4, and c, d, e, f, g, h, i 1 each.
- Kept: a, b, c, d (ties broken by order of first hearing). Each of e, f, g, h, i becomes a.

Generation 1: abca dbaa abaa abaa.
- Every event is now kept, so T changes nothing: a fixed point after one passing on.
- The line abaa now comes twice: a motif has appeared that nobody wrote.

Fidelity:
- Generation 0 has F = 11/16 ≈ 0.69 (5 of 16 events changed).
- Generation 1 has F = 1.
- A loop such as abab abab abab abab is also a fixed point (F = 1). How the two differ is the business of IDEA_lines_built_like_words.

## What it says that our present equations cannot
It gives a reference distribution over songs that comes from the listener alone, with no corpus and nothing fitted to songs that exist (rule 12). Where the learner's chains come to rest is what that learner finds natural. It also gives a number for how "worn" a song already is: how much of it would survive being learned and sung back.

## Why it must be so
Griffiths and Kalish show that, for learners who sample from what they believe, the chain's end depends only on the learners and not on where it started. Whatever a finite learner cannot hold, it changes, and what it changes things toward is what it can hold. So what survives passing on is fixed by the learner's limits. This holds for drummers, finches and listeners, and for music not yet written.

## The one cause (rule 11)
The same listener: a learner with finite memory whose knowledge only grows, passed along a chain of such learners. What one such learner pays and learns (JOB_B) is, summed over a chain, what the music becomes.
