# IDEA: the order teaches (test songs, 23 Dec, at the writer's word 18:10)

## Source, and how much was read
- Bengio, Louradour, Collobert and Weston, "Curriculum learning" (ICML 2009). Read the abstract and published summaries only.
- Weinshall, Cohen and Amir, "Curriculum learning by transfer learning" (ICML 2018). Read the abstract and introduction in part.

## The idea in three plain sentences
Learners, people and machines alike, learn faster when examples come in a meaningful order that builds up concepts step by step, rather than at random. A song is a lesson in its own material: the same lines, heard in a different order, are harder to learn. The song's reading is how much easier its own order makes it to learn than the same lines shuffled, and a lesson read backwards is the worst order of all.

## The mathematical object
Take a learner whose knowledge only grows, and whose total code length depends on the order of what it hears. This rules out an order-blind (exchangeable) learner, such as plain note counts. Let L(π) be the total bits to code the song's lines in order π. The **curriculum gain** is

  G = ( E_π[ L(π) ] − L(id) ) / N,

with π a random shuffle of the lines, id the song's own order, and N the number of notes. G > 0 means the song's own order teaches better than chance.

## A made-up example, by hand
Same toy learner as in IDEA_progress_to_the_end: an unknown note costs 4 bits, a known note 2, an earlier whole line used as an opening chunk 1. The song is five lines, ab ab abcd abcd abcdef (22 notes).

- **Own order:** 8 + 1 + 9 + 1 + 9 = **28 bits**.
- **One shuffle** (abcdef ab abcd ab abcd): 24 + 4 + 5 + 1 + 1 = **35 bits**.
- **Reversed line order** (abcdef abcd abcd ab ab): 24 + 8 + 1 + 4 + 1 = **38 bits**.

So against that one shuffle, G ≈ (35 − 28) / 22 ≈ 0.32 bits a note, and the reverse costs more than any shuffle. For a loop (five lines of ab) every order costs the same, so G = 0. For noise (five unrelated lines) every order also costs the same, so G = 0. Neither needed a rule of its own.

## What it says that our present equations cannot
Our equations give the same parts the same worth wherever they stand. This one says the worth is in the order: the same lines teach more one way round than another. And the order that teaches best cannot be run backwards and still teach.

## Why it must be so
A learner whose knowledge only grows can build each new line only from what it has already heard: it cannot use the future. So the cost of a song depends on its order whenever its lines are made from one another. The cheapest order is one in which every line is built from earlier lines. Mathematically, it is the order that lets the learner climb from easy pieces to the whole, which is the continuation method Bengio and colleagues name. A random shuffle almost surely breaks that construction, and reversing it is worse still, since it puts each whole before its parts. None of this depends on a style or a custom. It follows from any learner that has only the past to learn from, so it holds for music not yet written. The one cause is the same as on IDEA_progress_to_the_end.
