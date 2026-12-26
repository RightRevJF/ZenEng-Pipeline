# IDEA: lines built like words (test songs, 24 Dec; third field)

## Source, and how much was read
- Kirby, Cornish and Smith, "Cumulative cultural evolution in the laboratory" (PNAS 105, 2008). Read the two experiments, their measures and the conclusion in summary, through the fetch tool.

## The idea in three plain sentences
When made-up languages were passed from learner to learner with nothing to stop them, they became easy to learn by collapsing: 27 words fell to between 2 and 5, one word for many things. When any word meaning two things was removed before each learner heard it, the languages still became easier to learn, but by becoming compositional: words split into parts for colour, shape and motion. A song pulled only toward easy learning collapses into a loop. A song that also has to keep its lines apart becomes compositional: lines that share a stem and differ in a part, the way words do.

## The mathematical object
Over the n lines of a song:
- **Distinctness:** D = (number of different lines) / n.
- **Compositional share:** C = (pairs of lines that share a chunk of at least two events and differ in at least one event) / (all pairs of lines).
- **Reading:** K = C · D. It is 0 for a loop (D small, C = 0) and 0 for noise (C = 0), and it is high only when lines are both kept apart and made of shared parts.

## A made-up example, by hand
The song of JOB_B: abcd abce fgfg fgfh abcd abci fgfg fgfd.
- **Distinct lines:** abcd, abce, fgfg, fgfh, abci and fgfd, so D = 6/8 = 0.75.
- **Of the 28 pairs:**
  - The abc family (abcd twice, abce, abci) gives 5 pairs that share abc and differ.
  - The fgf family (fgfg twice, fgfh, fgfd) gives 5 such pairs.
  - No pair across the two families shares a chunk.
  - So C = 10/28 ≈ 0.36.
- **K ≈ 0.27.**
- **The loop** (abcd eight times): D = 1/8 and C = 0, so K = 0.
- **Noise** (eight unrelated lines): D = 1 and C = 0, so K = 0.

## What it says that our present equations cannot
It says what a line should be made of, not just how often it should come back. It is made of a stem the listener already holds and a part that tells this line from its neighbours. It also names the two pressures that make that shape: learnability, which alone ends in a loop, and the need to keep things apart, which alone ends in noise. Only together do they give the shape that is learnable and still says something.

## Why it must be so
In a chain of learners, anything hard to learn is changed, and the easiest change is to merge things that are alike. So learnability alone erases differences. When differences must be kept, the cheapest way to keep many of them is to build them from reusable parts, because a small memory can hold parts more easily than wholes. That is a fact about finite learners that must tell things apart, shown with words and pictures, and it holds for lines of music not yet written.

## The one cause (rule 11)
The same listener: a learner with finite memory whose knowledge only grows. This page adds the second demand on such a learner, that it keep the song's lines apart, and finds that compositional lines are the shape that meets both demands.
