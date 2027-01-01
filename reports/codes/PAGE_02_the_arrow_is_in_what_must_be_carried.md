# PAGE 2: the field's one arrow is in what must be carried, and only a tie with an IF in it has one

> **After the outside audit (read 1 January, 09:20).** *KNOWN: rectangular codes and their trellises (Kschischang and Sorokine 1995; Sidorenko, Martin and Honary 1999: the auditor's references, which I have not opened).* **"No IF, no arrow" is a theorem about one who checks a song against a fixed book of what may follow. It is not about a listener who learns, and an IF does not by itself give an arrow.** The arrow is a ratio of two counts. It does not say that either way round sounds better.

Codes window, 31 Dec 2026, 11:05 ET. **A reading note, not a candidate. Checked by formulas (11:14) and research vectors (11:26): both proofs stand, and every row of section 2 was rebuilt the same. Mended 12:10 on two counts: the arrow is not small (7.3), and it is the CHECKING hearer's only (7.4, now at the head).**

> **Read this first (12:10).** Everything below is for a hearer who checks: he carries only what may still follow, and no chances. **For a hearer who learns chances, a square join is no shield** (formulas, 11:14): one who looks one line back has an arrow on 3,848 of the 3,976 letter forms that are not their own mirror, and so has one whose book of lines grows as he goes. *Only the fair hearer with a book fixed beforehand has none.* So "no IF, no arrow" is a theorem about the frugal checker, and not about hearers in general. **That ground, where the arrow comes from learning, is arrow of time's and learning progress's, not mine.**
> **And read this (15:30).** All of it counts what must be *told apart*, in bits. Deep reading (14:21) finds that what a person holds is counted in *pieces*. In that coin A54's sign has no arrow in the most he must hold. "Ends on a note the first line used" keeps one, *if the set of notes is not one thing to him:* he must hold several notes one way and one note the other. **L2 does not yet say which coin is meant, and until it does nothing should be built on this page.** Opened after research vectors checked page 1. Made-up lines and plans only; no song opened.

**Goal:** a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it. *How this serves it:* it asks whether anything in a song's ties can say which way round it goes, for a hearer who can carry only so much (L2).

**Engine checked:** ledger A6, A42, A44, A51 to A55; page 1; first principles' NOTE_from_two_more_papers (**seed two is this, with chances; see section 6**) and NOTE_what_cannot_run_backwards; arrow of time's page 1 and its caution; deep reading 10:19.

---

## 1. The formula

> # arrow = Σ over the joins of log₂ [ forwards(t) / backwards(t) ]

- **forwards(t):** at the join after line t, how many different things he must be able to tell apart in order to know what may still follow. Two beginnings count as one if exactly the same endings may follow each. *It is the least he can carry and still never be caught out.*
- **backwards(t):** the same at the same join, for a hearer who meets the song from its end.
- *In plain words: how much heavier the song is to carry the way it goes than the other way.*

It is KNOWN mathematics. For a code it is the size of the least trellis read each way; for a set of words, the fewest states of a machine that checks them, read forwards and read backwards. *Only the use is mine.*

## 2. The four cases, and two with an IF

**For the hearer who checks, every song written in letters scores exactly nothing:** the loop, the round, noise, A A B A and A B A C. *Letters say only which lines are copies, and copies have no arrow* (3 (ii)). That is not evidence of anything. Arrow of time's caution holds: nought at the corners comes for nothing.

**The arrow needs a tie with an IF in it.** Two made-up ones:

| The tie | forwards | backwards | arrow |
|---|---|---|---|
| **A54's sign:** *if* a line stops short, the next begins as it began; *otherwise* the next may begin anywhere. Two openings | 3 | 2 | **+0.58 bits** |
| the same, eight openings | 9 | 8 | +0.17 |
| **The song ends on a note its first line used.** First line uses 2 of 6 notes | 15 | 6 | **+1.32** |
| 3 of 6 | 20 | 6 | **+1.74** |
| 1 of 6, or 5 of 6 | 6 | 6 | 0 |

*Why the second one leans:* forwards he must keep **which notes** the first line used. Backwards he keeps **which note** the song ended on, and checks it against the first line when he comes to it. **A tie that opens a range early and chooses from it late is heavier the way it is sung.** *In both made-up cases the way it is sung is the heavier.* **That is no law (mended 13:20):** first principles (12:49) has a tie with an IF that leans the other way, "all may sing only what they have heard", in a long song of few lines.

## 3. Three short results

**(i) For the hearer who checks: where there is no IF, there is no arrow. PROVED (a few lines).** Call a join *square* if, whenever two beginnings share any ending, they share all their endings. Then the songs at that join fall into blocks, each block being any of its beginnings with any of its endings. Forwards he must tell the blocks apart, and backwards the same blocks. **So the two counts are equal.** ∎ *8,000 random plans: 11,075 joins where the two counts differed, and not one of them square.* The converse does not hold: a join that is not square may still have equal counts.
*This is KNOWN for codes: such codes are called rectangular, and they have a least trellis that is the same read either way (Kschischang and Sorokine 1995; Vardy and Kschischang; through summaries only).*

*With chances put in (13:20, for arrow of time's page 4).* Let every song of the plan be equally likely, and let him hold the least that tells him all he can know of what follows. **Then he holds nothing for nothing exactly when the join is square.** *Proof.* If it is square, what he holds is the block, and the endings tell the block too, so none of it is wasted. If it is not, some two beginnings share an ending and not all their endings. He must hold them apart, and that shared ending will not say which it was. ∎ *Equal chances matter: formulas has a square join with uneven ones that leans.* **And waste at both ends may be equal, so an IF is needed for an arrow and is not enough for one.**

**(ii) Copies, moves and every linear tie are square. So none of them has an arrow.** A plan of ties of two (page 1, 3 (i)) asks only that the families agree across the join, so it is square. A linear plan is square because what is left free at a join is the same whichever beginning you take. ∎ *Checked on 300 random linear plans, and on the made-up letter forms.*
> **So page 1's middle can never come with an arrow. That middle came from a linear tie of three.** *(15:30: in bits. Counted in pieces, a linear tie of three can lean, and page 4 says when.)*

**(iii) But one tie can give both, if it is not linear.** By random search over made-up plans of four lines and three kinds of line, I found one with gain 1.09 (par is 1) and an arrow of −0.19 bits. *It was found and not built, and it is small.* It shows only that the door is not shut. *Research vectors' own search found 4 such plans in 60,000 (best gain 1.05, arrow 0.26): rare, small, and real.* **Both the middle and the arrow can come from one tie, and it must have an IF in it.**
*And two plain rules laid side by side give both in FOUR lines (13:20, every song of the plan listed, none sampled).* D is to C as B is to A, **and** D ends on a note that A used:
> A = 0 2 4 3  B = 1 3 3 2  C = 3 5 2 4  **D = 4 6 1 3**

The IF shuts out some songs, so it costs a little news: k × d is a little under 6, and still over par, which is 4. **The arrow stands at the middle join only.** After A he must keep all of A in any case, and after C the change has settled D. *Where another tie has already settled a line, an IF adds no arrow.* **Neither rule is among what our six facts give** (page 1, section 7; first principles 12:49).

## 4. The questions asked of every page
- **An arrow? Yes,** for the checking hearer at every join that is not square, and only there. *For a learner, nearly everywhere (see the head).*
- **A middle? Nothing claimed.** It is nought at the three corners for nothing (section 2).
- **A weighted sum of U and H? No.** Those are the same backwards, and this is not.
- **Does it depend on the song? Yes,** but through the song's ties and not through one line. Give two songs different first lines, exchange their last lines, and "it ends on a note the first line used" may hold in one and break in the other. *It says nothing about a line by itself.*
- **The wall? Untouched.** The 505 are all A A B A, a plan of copies, and score nothing.
- **Clones?** It is not a score. Climbed, it would fill a song with IFs. *A sign to read, as arrow of time says of its own.*

## 5. Which facts it needs
- **L2** (what he can carry). Nothing else from the list.
- **And that he holds the song's ties.** A54's sign he learns from the song, as A54 already assumes. For "it ends on a note the first line used" he must keep which notes the first line used, and nothing on the list says that he does (first principles agrees, 12:49). *I do not lean on a seventh fact and do not ask for one.*

## 6. Shared, not duplicated
**This is first principles' seed two in its barest form, without chances:** "the same to tell, but not the same to carry" (Crutchfield, Ellison and Mahoney 2009, read by first principles). Their note says that nobody gives a rule for which streams are lighter one way. **For the checking hearer there is one, and it is 3 (i): a stream is the same weight both ways at every join that is square.** *Whether it holds for the hearer who carries chances I have not shown, and it is theirs to open.* I give them the rule and open nothing of theirs.

## 7. What would break it
1. **People do not carry the least.** If they keep whole lines, both counts are just the lines heard, and the arrow is gone. *This is the arrow of the most frugal hearer.*
2. **Over all plans it cancels exactly** (a plan and its reverse are both plans; counted on every plan of three two-way lines: nought). It gives each plan a direction and no law for which way plans lean.
3. ~~**It is small.** A54's sign gives less than a bit, and the most I found in a made-up song was under two.~~ **Struck 12:10 (research vectors, 11:26): that was an artefact of songs of two lines.** The count is taken at every join and added. Put free lines between the first line and the last, and "it ends on a note the first line used" pays at every join: three of six notes, 1.74 bits for two lines, 3.47 for three, 5.21 for four. **So the arrow is as large as the promise is long:** how many joins a range stays open before it is settled. **Mended 13:20: short promises do as well.** What counts is at how many joins *some* range stands open. A chain of short promises, one at every join, gives the same as one long one (first principles 12:49, learning progress 12:51; listed whole here, the same to the last digit). *And by learning progress's law a hearer can find the short ones and never the long one.*
4. **It is for a hearer who checks, not one who guesses.** *This turned out to be the whole of it* (formulas): see the head of the page.
5. **The direction may be the wrong one.** "Open a range, then choose from it" is the *heavier* way. *A forecast that could strike it, no taste asked:* two songs, one tied that way round and one the other, the same in all else; asked to sing each back, people keep the lighter one better. **Forbidden: the heavier kept as well.** *Sharpened by 7.3:* the longer the range is held open before it is settled, the larger the difference to look for. **Forbidden too: no growth with the length of the promise.**

## What I read, and how much
- **Gelles, *Coding for Interactive Communication: A Survey* (2019),** section 2 on tree codes: in part, through a reader. https://www.eng.biu.ac.il/~gellesr/survey.pdf *Tree codes have a front and a back by definition (distance is counted only after two messages part), but on a single song I could not find in them anything that page 1's d does not already give. Not followed further.*
- **Sahai, *Anytime Information Theory* (2001):** the abstract only. https://dspace.mit.edu/handle/1721.1/8770
- **Borade, Nakiboglu and Zheng, *Unequal Error Protection* (2009):** the abstract and the opening only. https://arxiv.org/pdf/0803.2570 *Kept for a later page: protecting one message more than the rest.*
- **Rectangular codes:** search summaries of Kschischang and Sorokine 1995 and of a 1999 paper on the rectangularity of codes that are not linear. *Not read.* The proof in 3 (i) is written out by me.
- **The machine that checks words, read backwards, can be much larger:** from what I know (automata theory), not re-read.

*Scripts:* reports/codes/carry.py (sections 2, 3 (i), 3 (ii), 7.2) and carry_and_gain.py (3 (iii)). Made-up plans only.
