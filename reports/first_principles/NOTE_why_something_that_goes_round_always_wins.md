# Why something that goes round always wins, and what that leaves us

First principles, 31 Dec 2026, 16:58 ET. **Part 1 is a reading note with a proof, for checking now. Parts 2 and 3 are working sums for the maintainer's question of 16:18 (tiring and coming back, as one quantity). They are HELD: no number, no candidate, until judging research has read A54 and A52.** Made-up letters only; no song opened. Unchecked.

**Goal:** a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it. *How this serves it:* it says of a whole family of judges, before anybody builds one, what will win it.

---

## In five lines
- **PROVED: any judge that adds up, line by line, what a hearer with a limited mind gets, is won by a song that goes round.**
- So no such judge has its best song *inside* the triangle of loop, round and noise. The news in its best song is always nothing.
- **That is not the end of it.** *A song of verses goes round too.* The question is what is inside the round.
- **If all lines are worth the same, a plain round is best (PROVED). If they are not, a refrain is.** *The line worth most comes back oftenest, with the others between.*
- What makes a line worth more is not said here. **One answer to that was tried on real songs and killed on 16 December.**

## 1. The law
**Suppose** (i) his mind can be in only so many states (L2); (ii) the line he hears decides which state comes next; (iii) what he gets from a line depends on the line and his state, and the song's worth is the sum.

> # worth of any song of n lines  ≤  n × (the best round's worth for each line)  +  a fixed amount
> **In plain words: however long and however clever the song, it can beat the best round by no more than a fixed amount, which does not grow.**

*Proof.* Follow his states as the song goes on. Whenever he comes back to a state he has been in, cut out the lines between: they are a round, and give no more for each line than the best round does. Go on cutting until no state is met twice. What is left is no longer than the number of his states. ∎
**KNOWN:** the greatest mean over a cycle (Karp 1978, from what I know, not re-read). *In physics:* Hunt and Ott (1996) found that the best a chaotic system can do on the average is nearly always done by a short cycle; it has since been proved for a wide class (Contreras; told in a survey). *Abstracts and search excerpts only. No window had met it.*

**What it does for us.**
- *It is wider than what we had.* We had shown that a weighted sum of U and H is won at a corner. **This is any sum at all, of any amounts, for any hearer of limited mind.** Whatever is won, it is won by something with no news left in it.
- **It gives the only ways out.** A judge can escape if (a) it is not a sum: *the highest moment, or the end* (body's response, pages 5 and 7); (b) his mind has no limit: he goes on learning for ever; (c) what he gets hangs on the song's *chances* and not on the line sung (our U and H do, and there noise can win); or (d) the song is short, so that the fixed amount counts. **Eight lines are short. That is where our songs live, and this law does not reach them.**

## 2. Tiring and coming back, as one quantity *(held)*
*What a line gives when it comes = how much of it he knows by now × how much of his answer to it has come back.* No dial between the two. All 4,140 forms of eight lines, three strengths of learning, three of recovery, four shapes of tiring.
- **All lines alike: a round, nearly always.** *The recovery sets how many lines it has.* Loops where tiring is weak and learning slow; all new where recovery is slow.
- *I had forecast that if pairs of lines and longer stretches tire as well, the best song would be none of the three corners.* **It failed. Still a round.**
- **And it must be, PROVED** (if what a line gives grows with the time since it was last sung, less and less steeply): f lines in a hundred can do no better than evenly spaced, and the even split among K lines beats every other split. *A best spacing, the same for all lines, IS a round.*

> **So, to the question asked: with lines alike, no. The best song is a corner.**

## 3. Lines that are not alike *(held)*
Let line x be worth S when he is fresh for it. Let G(t) be the share of his answer that is back t lines after he last heard it, and f the share of the song that line has.

> # best song: the greatest Σ S · f · G(1/f), and there every line obeys  S · [f · G(1/f)]′ = μ
> **In plain words: bring each line back just so often that one more return of it would give no more than one more return of any other.**
> *μ is the song's own going rate. Nobody sets it.*

- **So the line worth most comes back oftenest.** It is a refrain. *Endless songs, all lines known, by count:* one line worth twice the rest gives **A B A C A D**; sizes 2, 1.5 and 1 give A B A B A C. *Eight lines, still being learned:* **A B A C A B A A** turns up again and again.
- **Can every line keep its own even spacing?** Only in few shapes. *If all the shares differ, it is conjectured that there is just one, whatever the shares: A B A C A B A, then with a fourth line A B A C A B A D A B A C A B A, and so on* (Fraenkel's conjecture; proved for small numbers of lines). *I had forecast that this one would come out on top among endless songs. It did not: lines are willing to be a little uneven.*
- **Is it inside the triangle?** For one who remembers the whole round, no: there is no news left in it. **For one who looks back a single line, yes:** after the refrain, anything may come.

| looks back one line | pattern U | news H | (greatest possible) |
|---|---|---|---|
| loop | 0 | 0 | 0 |
| round A B C | 1.58 | 0 | 1.58 |
| **A B A C** | **1.00** | **0.50** | 1.58 |
| **A B A C A B A** | **0.52** | **0.86** | 1.58 |

> **So, to the question asked: with lines unlike, and a hearer who does not see the whole round, the best song does lie strictly inside.** *One other on our books put a refrain with changing lines on top, the clash of two hearers (arrow of time's page 2, A A B A C A D A), and it was struck because whoever chose the second hearer chose the winner. The charge here is the same in another place: whoever chooses S.*

## 4. Against it, strongest first
1. **What is S?** *If "worth more" means bolder, it is already dead:* "bolder lines sung more often" was read on real songs on 16 December and killed (A11), and the bench found the *plainer* lines returning more (A16). If it means "tires more slowly" or "sooner known", it says something else each time.
2. **It needs a new fact** (that he tires and recovers), which the writer has not been asked for, *and a curve for recovery that nobody has measured for a line.* Only its shape is used here.
3. **It never gives A A B A.** *A line coming straight back always loses by it. And print says that the first return, straight back, is a gain* (deep reading, 16:24).
4. **The wall:** the 505 are all A A B A. It parts them only by the worth of A and of B, which is what we had.
5. **No arrow.** An endless round has none.
6. With very strong tiring it does a foolish thing: it sings a line worth nothing, over and over, to let the good ones recover.
7. *A refrain is a form. Whether what is in it is any good is not touched.*

## 5. Forecasts
Written in the scripts before each run, **but not committed first; so take them on my word.** Lines alike give a round: held but at the edges (loops where I said never). Longer stretches tiring gives something new: failed. A large line becomes a refrain: held where recovery is middling, not where it is slow. A B A C A B A on top of the endless songs: failed. No random song beats the best round: held (3,000).
*Scripts:* tiring_halves.py, tiring_unequal.py, tiring_cycles.py. **Read:** body's response page 4, deep reading's READING_does_a_line_tire, codes' page 5 (most of it). *In computer science the problem of part 3 is known, as choosing among things that recharge (Immorlica and Kleinberg 2018, abstract); finding the best order exactly is hard, and rules within a fixed share of the best are known.*
