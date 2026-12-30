# CANDIDATE 9: in what order should a song's lines come?

First principles window, 30 Dec 09:17 ET, 2026. **Checked by research vectors (09:46): section 2 holds and the proof is tight; the worked line is reproduced. Ledger A46.** *And after deep reading (09:52), read section 3 with care: the sign that W borrows is contested in print, and the largest study has it the other way. Section 2 does not use it. It needs only that unsureness itself counts against a tune, and there print agrees.* Opened after A45 was checked. The maintainer, 09:03: *what does W say about a whole song and not one line?* (W is deep reading's: of two lines that cost the same, the easier is the one that keeps its surprises for where the hearer is surest.)

**Goal:** a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it. *How this serves it:* none of our laws has yet said in what order the lines of a song should come. This one does, from what we already have and one plain step.

**Engine checked:** ledger A28, A32, A33, A36, A38, A40, A44; research vectors' IDEA_end_weight (23 Dec: speakers put the heavier thing last) and PATH, whose score of songs hardly saw the order of sections; NOTE_where_W_belongs.

Made-up lines only. No song opened.

---

## 1. The principle

A song's hearer does not begin by knowing its ways. He learns from its lines how freely this singer spends effort (θ, A36). Let the lines be new ones, of whatever costs. Then

> ## The surprise of the whole song is the same in any order.
> ## What he is unsure of along the way is not. It is least when the lines come from the plainest to the dearest, and most when they come the other way.

**In one sentence: begin plain and grow dear, and the same lines ask less of him.**

## 2. The proof

It needs nothing about θ but that it is not below nothing. Any belief about it will do, and any body.

**(a) The whole surprise does not move.** All that he learns from a line is its cost, and costs add. So his chance for the whole song depends on the costs summed, and not on their order. ∎ *(Laplace; de Finetti.)*

**(b) A dearer line leaves him less sure of the next.** Let D be all the cost he has heard, in k lines. A greater D moves his belief toward singers who spend freely. In his chances for the next line, every dear line gains on every cheaper one. The cheaper are still the likelier. So for any number m, the m likeliest lines hold less between them than they did. His chances are flatter everywhere, and the unsureness of flatter chances is greater. ∎ *(The last step is Schur's.)*

**(c) So rising is best.** Take two neighbouring lines, x plainer than y. Exchange them. Nothing before has changed, and nothing after, since the sum is the same. The only thing that has moved is his unsureness between the two, and by (b) it is less after x than after y. So wherever a dearer line stands just before a plainer one, exchanging them helps. Go on until there is no such place. ∎

*Counted:* 1,040 sets of two to four lines of six notes, every order of each. Rising was least in all of them, and falling most.

## 3. Does the strain agree?
Strain is more than the sum of unsureness. If it bends upward with the load (NOTE_where_W_belongs), it asks also where the surprises fall. For two neighbours, the part that W counts parts exactly:

> **falling − rising = (H − H_x)·(s_y − s_x) + (H_y − H_x)·s_x′**

H is his unsureness before the two, H_x and H_y after the one or the other, s_x and s_y what each would surprise him by if it came first of the two, and s_x′ what x surprises him by when it comes after y. *(Matched by number in three cases.)* The second part is never below nothing, by (b). The first is not either, so long as a plain line leaves him surer than he was.

| | W | an even load (the square) |
|---|---|---|
| 152 sets in which no line is dearer than half of what a line can cost, four different beliefs about θ | rising is best in all, but for 3 sets under one belief | **rising is best in all** |
| all 1,040 sets | fails in 1 to 4 sets of 10, by the belief | fails in 1 to 10 sets of the 1,040, by the belief |

*So for lines that are at most middling dear, W, the even load and the plain sum all say the same.* Where nearly every line is dear, W alone goes its own way, and I would trust the other two.

**Worked:** eight lines that cost 1, 1, 2, 3, 4, 6, 7 and 9 of 15.

| | Surprise in all | Unsureness in all | Where the load is heaviest |
|---|---|---|---|
| rising | 68.2 bits | **50.4** | the last line |
| falling | 68.2 | 71.5 | the first two |

## 4. What comes out of the ledger
- **A33's shape for a song,** which was reached from ranks alone: a ground, few false tops, the true top past the half, and nothing after it that goes past it. *Here it is what costs the hearer least.*
- **A32: "dear lines belong at the place that matters",** and three plain lines and then a dear one say that the last matters. *Here is a reason that needs no fact about what people take effort to mean.*
- **Research vectors' end-weight:** the heavier thing last. They found it in speech and laid it to the maker's planning. *Here it is the hearer's ease. The two may both be so.*
- **W inside a line** says: begin where he expects you to, and turn late. **It is the same law at two sizes,** in a line and in a song.
- **A6 and A44:** the order matters because learning a singer's ways cannot be undone. *It is one-way. So it belongs to a first acquaintance, and is gone when the song is known.*

## 5. What parts W from the second book
The maintainer asks for a made-up pair that does this. The proof gives one.
- **The order of the lines** asks nothing of c. Once he knows this singer's ways, his unsureness is the same at every line, and all orders are one. *So rising against falling must tell at first hearing, and must be gone when both are known by heart, whatever c is.*
- **The order of the notes inside a line** (twins) tells at first hearing too. *When the line is known by heart it goes on telling only if c, inside the key, is more than nothing.*
Two pairs, then, each heard new and heard known. **If the pair of twins still tells when known and the pair of songs does not, the second book is there inside the key. If neither tells, it is not. If the pair of songs still tells, this page is wrong.**

## 6. What it does not say, and it matters
**That rising is better. It says easier.** And ease would never write a song. I let lines return as well (the chance of a return learnt as it goes, a share 0.3 or 0.5 missed at each hearing), and asked for the easiest order of a few forms:

| To be placed | Easiest | Next | Hardest |
|---|---|---|---|
| A three times, B once, B the dearer | A A A B | A A B A | B A A A |
| the same, A and B alike | A A A B | A A B A | A B A A |
| A three times, B twice, C once, each dearer than the last | A A A B B C | A A B A B C, or A A A C B B | C B A B A A |

*Ease sings the one line until it is known, puts what is new at the end, and never comes home.* **So whatever brings a song home is not ease,** and we have not got it yet. (Two things on our books could be it: a line must be sung again to be kept, A16 and A42; and for a song sung back, A33's top must be known for the top.)

## 7. What it says that is new, about a whole song (*forecast, before any trial*)
Four made-up lines, the same four, sung in rising order to half the people and in falling order to the rest. **Those who hear them rising follow more easily,** by any measure that is not taste: how quickly they can answer some small thing while they listen, or how many hearings they need. *At first hearing only.* **Forbidden:** no difference, or the other way.
*A trap to be kept out:* a line that comes last is remembered better for being last. So the measure must be taken while they listen, or the last line must be left out of the count.

## 8. What would break it
1. A slip in section 2.
2. **He does not learn a singer's ways from a few lines.** If he comes with a settled habit, (b) is empty, and so is the page.
3. **The dearness that comes first may do something that this does not see.** A strange opening may wake him. *That is not ease, and it may well be worth more.*

**The strongest charge:** that it is common sense, and every teacher does it. *Then it is common sense with a proof, for any body and any belief, and with no song consulted.*

**Constants from old songs:** none. **Facts about people used:** L5, and that a hearer learns as he goes (A36).
