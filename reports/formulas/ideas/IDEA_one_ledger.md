# IDEA_one_ledger: paid, learned, foretold, held — one account for a whole song

Formulas window, 24 Dec 2026, under coord/ORDER_the_reading.md and its rule 11. Field: things that cannot be undone. This page completes IDEA_nothing_in_vain. That page kept the listener's account of *memory*. This adds its account of *learning*, and shows they are one account. Written after I had posted six pages and then read the other windows' pages for the first time.

## 1. The source, and how much of it I read

- **Bialek, Nemenman and Tishby, "Predictability, complexity and learning", *Neural Computation* 13, 2409 (2001); arXiv:physics/0007070.** About the first third, through the fetch tool's account, in two sittings: the definitions, the three ways the quantity can grow, the link to a learning curve, and the first worked case (a stream governed by K unknown numbers, for which the total grows as half of K times the logarithm of the number of observations). Not the proof that the measure is the only consistent one, and not the later model classes.
- **Ellison, Mahoney and Crutchfield (2009)** and **Still, Sivak, Bell and Crooks (2012):** as on my earlier pages. Still and others I have now read to the end.

**What the science says.** Watch any stream of events and ask how much its past tells about its future. Bialek and his colleagues call that the predictive information. They show one thing I had not seen put so plainly. Take a learner that is getting better at guessing the stream. At each step it pays some surprise. Part of that is the stream's own unforeseeable news, which no learner could avoid. **The rest, the overpayment, is exactly the amount by which the learner's knowledge of the future has just grown.** Add up all the overpayments and you have, to the bit, everything the past tells about the future. Nothing is lost in between and nothing comes from elsewhere. They add that the total can do three things as the stream runs on: stop growing (a thing too regular, such as a cycle), grow slowly (a thing with a fixed number of facts to learn), or keep growing (a thing with always more to learn). And that most of what any observer collects is not of this kind at all.

## 2. The idea, in three plain sentences

At every note a listener pays some surprise, and that payment splits in two: news nobody could have foreseen, and learning, which is surprise that will pay itself back as foresight. Everything a song ever lets its listener foresee was bought this way, note by note, so a whole song is one account with four running totals: what has been paid, what has been learned, what is foretold, and what must be held to do the foretelling. A song is well made when the learning goes on to the end, when what is learned gets used, and when what is held never runs far ahead of what it foretells.

## 3. The mathematical object

At each note t, for one listener:

    paid       pₜ   the listener's surprise, in bits
    news       nₜ   what no listener could have foreseen
    learned    λₜ = pₜ − nₜ

Over the song, four running totals, and the three facts that tie them:

    Paid(t)  ≥  Learned(t)          the difference is the news so far
    Learned(t)  =  Foretold(t)      what the overpayments add up to is what the past now tells of the future (the first source)
    Held(t)  ≥  Foretold(t)         the difference is what is held in vain (the second source), and it is paid for in the plain physical sense (the third)

- **The three ties are laws, not hopes.** They hold for every listener and every stream, on the average over what the stream might have done.
- **What a writer controls is the shape of the four curves.** Three shapes are worth having:
  1. **Learned keeps rising to the end.** A song that has stopped teaching has stopped.
  2. **What is learned is used.** Count, for each bit learned, the bits of later surprise it spares. Call the ratio the song's *gearing*.
  3. **Held hugs Foretold.** Nothing carried that does not tell.
- **And one caution the ledger itself gives:** whatever is learned at the very end has no later in which to be used.

## 4. A made-up example, worked by hand

Songs of ten bars. A bar is a figure of four notes on two pitches, so a figure never heard before costs 4 bits. The listener remembers figures. A figure it knows, coming where it has learned to expect it, costs nothing. A known figure coming where it had no means of expecting it costs one bit for each doubling of the figures it knows.

**Song 1, the loop:** the same figure ten times.
**Song 2, the coin:** ten different figures, by chance.
**Song 3, the gathering song:** F1 | F1 F2 | F1 F2 F3 | F1 F2 F3 F4. Each round goes through what it has and adds one.

Song 3, bar by bar:

| Bar | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Figure | F1 | F1 | **F2** | F1 | F2 | **F3** | F1 | F2 | F3 | **F4** |
| Paid | 4 | 0 | 4 | 1 | 0 | 4 | 0 | 0 | 0 | 4 |
| Learned so far | 4 | 4 | 8 | 9 | 9 | 13 | 13 | 13 | 13 | 17 |

(The one bit at bar 4 is the rule of the rounds: after a new figure, begin again. Once paid, it is never paid again.)

**How each learned figure was used.** F1 was learned at bar 1 and spared the listener 4 bits at each of bars 2, 4 and 7: 12 bits. F2 spared 8. F3 spared 4. **F4, learned in the last bar, spared nothing.**

| | Paid | of which news | Learned | Spared later by what was learned | Held in vain at the end | Where the learning falls |
|---|---|---|---|---|---|---|
| The loop | 4 | 0 | 4 | 36 | 0 | all in bar 1 |
| The coin | 40 | 40 | 0 | 0 | everything kept, or nothing kept | nowhere |
| The gathering song | 17 | 0 | 17 | 24 | 4 (the last figure) | bars 1, 3, 4, 6 and 10 |

- **A listener with no memory pays 40 bits for any of the three.** The ledger is what memory does to that 40.
- **The loop has the best gearing and has finished its business in the first bar.**
- **The coin never begins.**
- **The gathering song is still teaching in its last bar, and that last lesson is the one thing in it that is wasted.** A song that wants both to teach to the end and to waste nothing must make its last lesson out of what is already held: an ending that shows the listener something *about* what it knows, and not something new.

## 5. Why it must be so

**Because the three lines are theorems about any learner and any stream.**

- That overpayment equals growth of foresight is bookkeeping: both are the same difference of entropies, counted two ways. No assumption about music enters, and none about the listener beyond its learning from what it hears.
- That what is held is at least what is foretold is true of any memory, since a memory cannot tell more than it contains.
- That holding more than foretells is paid for is the result of Still and others, proved for any system driven by any signal.
- So for music no one has written, heard by any listener at all, there are these four curves and these three ties between them. What is not forced is their shape. The shape is the song.

## 6. What it says that our present equations cannot say

- **Our present equations count where foresight is cashed and never where it is bought.** Q pays a homecoming by the store behind it, and more if its matter is known. That is the "spared later" column. It has no column for learning, none for news, and none for what is held. So nothing in it separates a song that is still teaching from one that only cashes.
- **They cannot say that a song has stopped.** Here it has stopped when Learned goes flat.
- **They take effort to be the price of a song.** Here the price is surprise, and effort on the path is one of the things a listener may or may not have had to pay surprise for.
- **It puts the other windows' pages and mine on one sheet.** I read theirs only after posting my own, and three of us, from three fields, had come to a finite listener who learns in one direction. On this ledger:
  - the maintainer's fixed budget, best spent evenly, is the total of Learned and the first of the three shapes;
  - test songs' learner who must still be improving at the last line, and whose cost depends on the order of the lines, is the slope of Learned and its dependence on order; their four slots are a ceiling on Held;
  - research vectors' listener who commits early and can revise only forward is how Held is kept down to Foretold: settle what can be settled, and leave open only what later notes can still repair;
  - the maintainer's second hearing and my IDEA_depth are the same ledger with part of the learning done before the song begins;
  - my records, turning and forgetting are a large entry in Learned, the passing of foresight between voices, and a fall in Held.
- **It names a tension the pages do not yet resolve:** teach to the end, and hold nothing in vain. The example shows them pulling against each other in the last bar.
