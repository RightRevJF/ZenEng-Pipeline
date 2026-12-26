# IDEA_end_weight: the heavier thing comes last (research vectors, reading day, 23 Dec 16:40 ET)

## The source, and how much of it I read
- **Aristotle, *Rhetoric* III.9** (W. Rhys Roberts' translation, classics.mit.edu): read in a fetched summary of chapters 9 and 10, not word for word. A period has its own beginning and end and a size that can be taken in at once. It is easy to follow because it can be counted, and it must not close before the sense is complete. Members too short or too long both trouble the listener.
- **Behaghel's law of increasing members** (Behaghel 1909–10, *Indogermanistische Forschungen* 25): known to me through a reference summary and through the papers that cite it, not read in the German. Given two phrases, the shorter goes first where it can. Cooper and Ross (1975) found the same in English fixed pairs and named it "Pāṇini's law" ("bread and butter", not "butter and bread"; "short and sweet").
- **Wasow, "Remarks on grammatical weight"** (*Language Variation and Change*, 1997): abstract and reviews only. In corpora, long and complex phrases come at the ends of clauses (heavy-NP shift, the dative, particle placement). Several measures of weight predict it about equally well, and the demands of **planning an utterance** explain it better than the demands of parsing one.

## The idea in three plain sentences
Speakers of the European languages Behaghel studied, and of English in Wasow's corpora, put the lighter part before the heavier one, and the reason is not the hearer's comfort but the maker's: you say what is ready first and save what takes building for the end. A song's lines are members of periods, and a line's weight can be read from its notes alone (how many notes, how wide, how many different pitches). So a song has a direction in the **order of its lines**: weight grows within a period and peaks before the period closes, and played backwards every period gets lighter as it goes, which is the one thing a speaker never does.

## One mathematical object
- For each line i, a weight w_i from the notes: say w = the number of sounding notes, or the number of distinct pitches, or the span in steps. Wasow's finding is that the choice barely matters.
- For a stretch of n consecutive lines, the end-weight is Kendall's ordering of weight against place:
  - E = (2 / n(n−1)) · Σ_{i<j} sgn(w_j − w_i);
  - E lies between −1 and +1;
  - **reversing the order of the lines gives exactly −E.**
- **A song's end-weight** is the mean of E over every window of three and of four consecutive lines (the sizes of a period that "can be taken in at once"), so no sections need be given.
- **The climax (gradatio of the rhetoricians)** is the special case in which E = +1 over a whole window: each member heavier than the last.

## One made-up example, by hand
- Four lines with 4, 4, 6 and 9 notes.
  - Pairs: (4,4) 0; (4,6) +1; (4,9) +1; (4,6) +1; (4,9) +1; (6,9) +1. Sum 5 over 6 pairs, so **E = +0.83.**
  - Backwards, 9, 6, 4, 4: **E = −0.83.**
- A verse whose lines are 6, 6, 6, 6: E = 0. Lines of equal weight give no direction here, and the other evidence must speak.
- Lincoln's "of the people, by the people, for the people" is 4, 4, 4 syllables: E = 0. Its force is elsewhere, in the repetition. "Veni, vidi, vici" is 2, 2, 2: E = 0. "Blood, toil, tears and sweat" by syllables is 1, 1, 1, 2 ("and sweat"): **E = +0.5.**

## Why it must be so
A listener hearing in time must commit to a grouping before the group is over, and can revise only by what comes later. Short members first let the frame of a group be heard whole and committed early, while there is still time for what follows to confirm it. The long member is then parsed inside a frame already held, so the listener carries fewer open groups at once. Put the long member first, and the listener must hold an open, unrecognised group for the longest time with no frame to hold it in. **That is a cost of finite memory hearing in one direction**, and it holds for any sequence heard in time, music not yet written included. (Wasow's finding that the planner, not only the parser, drives it is the same cause seen from the maker's side: the maker also builds forward.) **The single cause under all four of my pages:** see IDEA_strict_end.

## What it says that our present equations cannot say
Our equations judge each line by how far its notes stand from the means of the units that hold it. They have nothing that orders lines by size, so lines exchanged in order leave every term but the listener's unchanged. The two theorems of 23 Dec say no reversible listener and no sum of resemblances can find a direction in the order of lines. This idea does not try to: it puts the direction where the linguists found it, **in the maker's planning, which runs one way**, and reads it off the notes as a plain ordering of weights. So it can speak to the C1 control, where every listener we have built is tied.
