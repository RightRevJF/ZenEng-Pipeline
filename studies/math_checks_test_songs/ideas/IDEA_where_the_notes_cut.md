# IDEA: where the notes cut (test songs, 24 Dec; second field: learning a pattern with no teacher)

## Source, and how much was read
- Saffran, Aslin and Newport, "Statistical learning by 8-month-old infants" (Science 274, 1996): the abstract.
- Aslin, Saffran and Newport 1998 (Psychological Science): the abstract.
- Saffran, Johnson, Aslin and Newport 1999, "Statistical learning of tone sequences" (Cognition 70): the summary. Its later replication note, with only its first experiment holding up, also in summary.
- Creel, Newport and Aslin 2004, "Distant melodies" (JEP:LMC 30): the abstract.

## The idea in three plain sentences
With no teacher, eight-month-olds find the words in a stream of syllables after two minutes. They use nothing but how predictable each next sound is: the parts that hang together have high transition probability, and the joins have low. Tones work the same way, and tones far apart are learned only when they stand out together by pitch range or timbre. So a song teaches its own grouping, or fails to. The reading is how well the places where the notes' own predictability dips line up with the song's lines and figures.

## The mathematical object
For a learner that has heard the song so far, let TP(e_i → e_{i+1}) be the probability that event e_{i+1} follows e_i, counted from what it has heard. Its **cuts** are the local minima of TP. With B the set of true line ends, the reading is the **cut agreement**

  A = |cuts ∩ B| / |cuts ∪ B|,

and the **margin** is

  M = mean surprisal at the cuts − mean surprisal inside the units, in bits.

A > 0.5 means the notes alone say where the lines are, with no words and no rests needed.

## A made-up example, by hand
The eight-line song of JOB_B_the_learners_curve, run together with no breaks:

  abcd abce fgfg fgfh abcd abci fgfg fgfd

Transition probabilities over the whole song:
- a→b is 1 and b→c is 1.
- c→d is 0.5, and c→e and c→i are 0.25 each.
- f→g is 0.75, while f→h and f→d are 0.12 each.
- d→a, e→f, h→a and i→f, which are the real joins, are all **1.0**.

So the dips fall **one note before** each line end (c→e, f→h, c→i, f→d), never at the joins. This listener hears abc | ef… and fgf | ha…. Each line's last note, the one that carries the news, groups forward with the next line, and A is about 0.

Now take two whole lines, X = abcd and Y = efgh, each wholly foreseeable inside, and put them in an order that does not settle what comes next: X Y X X Y Y X Y.

- Every transition inside a line is 1.0.
- The joins are d→e 0.75, h→a 0.67, d→a 0.25 and h→e 0.33.
- Every dip falls at a join and every join is a dip, so A = 1.0. The notes have taught the lines.

Both of these counts were checked by a short script, as well as by hand.

## What it says that our present equations cannot
Our equations, my learner's curve included, are told where the lines are. This page says the song must tell them, and that whether it does is a fact about the notes that can be counted. It also gives a reason for line endings that has nothing to do with words: an ending note that is too foreseeable, or a next opening that follows it too surely, glues two lines into one in the listener's ear.

## Why it must be so
A learner with no teacher has nothing to cut a stream with except the stream itself. Where the next event is most uncertain is the only place it can draw a boundary. Every unit it cannot find, it cannot chunk, and every unit it cannot chunk takes up a slot (IDEA_four_slots). This holds for an infant, an adult or a tamarin, and for music not yet written.

## The one cause (rule 11)
The same as on my other pages: a listener with finite memory whose knowledge only grows. This page lets that learner find for itself the one thing JOB_B had to tell it, namely where the lines are.
