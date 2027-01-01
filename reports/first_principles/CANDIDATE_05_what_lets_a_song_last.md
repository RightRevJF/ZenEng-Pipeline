# CANDIDATE 5: what lets a song last

*Dated trail: first posted 29 Dec 2026, 20:05 ET; last mended before this line, 29 Dec 2026, 22:05 ET. Each mend is in git.*

First principles window, 29 Dec 2026. **Checked by research vectors (20:18): section 1 holds exactly, table (a) is exact, table (b) is reproduced, and my reading of its third column was wrong. Mended 21:06. Ledger A42.** Opened after A41 was checked. It goes through the gate that deep reading found in the wall (19:37): *a song that is sung back is sung with slips.*

**Goal:** a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it. *How this serves it:* it says how much of a song may be free, and how the rest must be tied, if it is to be carried from mouth to mouth and stay itself.

**Engine checked:** ledger A4, A12, A15, A16, A34, A35, A37, A40, A41 and section E; searched on eight branches for capacity, redundancy, erasure, code, threshold. *Held, and kin, and to be credited:*
- **Formulas, 15 Dec:** a song is "the most particular thing that can still be given back". *This is that sentence with its number found.* Its laws about what makers do were read on real songs and killed. **Nothing here is said of makers.**
- **The Muse, 24 Dec,** IDEA_survivable: redundancy as armour.
- **Deep reading:** A16 (worn down to the singer), A34 (ties that cross), A35 (it must come out right), and tonight's page.
- *Way 4* ("surprising at first, inevitable after") is dead as a measure and is not brought back. Something like it appears below as a thing that singers can or cannot do.

Made-up examples only. No song opened.

---

## 1. The law

A song has n places (notes, say). A singer who has heard it keeps a share of them and misses a share **a.** What he missed, he must fill in.

He is not helpless. A song has **ties:** it comes home, it fills its bars, it rhymes, it makes sense, a line comes back, a tune moves as such tunes move. If the ties are strong, few songs keep all of them. Let **R** be the share of the song that is still *free* once every tie is kept. (Count the songs that keep the ties. Their log₂, over the log₂ of all songs of that length, is R.)

> # A song can be passed on whole only if R < 1 − a
>
> **what is free in it must be less than what a singer keeps**

*Proof.* It is A37 again. The songs it might have been are those that keep the ties, so log₂ W = R, counted in songs' worth. What reached him is what he kept, so C = 1 − a. What he lacks is B = R − (1 − a), times the size of the song. If that is over nothing, his chance is at most ½ to the power B, *and B grows with every note.* ∎ (That it can be *reached* is Shannon's theorem of 1948: there are ties that do it for any R under 1 − a.)

**This is a phase transition, and physicists know it as one:** the ties of a message are like the couplings in a magnet, and its slips like heat (Sourlas). Under the critical heat the magnet holds its order however large it is. Over it, it does not.

## 2. What follows

**(a) Length kills a loose song and saves a tied one.** Take the best ties there could be, half the notes free, and pass the song along. How many singers before it is lost?

| Notes in the song | 16 | 32 | 64 | 128 |
|---|---|---|---|---|
| He misses 0.3 (tied enough: 0.5 is less than 0.7) | 39 | 190 | **4,000** | **1.4 million** |
| He misses 0.5 (the edge) | 2.5 | 2.3 | 2.2 | 2.2 |
| He misses 0.6 (not enough) | 1.4 | 1.2 | 1.1 | **1.0** |

Everything we had until now (A15, A16) says that every added line is one more thing to lose. *That is true of a song without ties, and false of one with them.* Under the line, each added note is one more thing to hold the others by. The life of the song grows as 2 to the power of its length times a fixed number.

**(b) To repeat is the weakest way to tie.** Same length and same singers (0.3 missed). In the last three columns, the same freedom, half. The chance that one singer gives the *whole* song back:

| Notes | no ties (all free) | every line sung twice | each tied note leans on three others | ties that run all through |
|---|---|---|---|---|
| 12 | 0.01 | 0.57 | 0.84 | 0.95 |
| 24 | 0.00 | 0.32 | 0.66 | 0.98 |
| 48 | 0.00 | **0.10** | 0.41 | **1.00** |

A line and its copy hold up only each other. If both are missed at the same place, nothing else in the song can help. *A tie that runs across the song lets any part be mended by any other.* With exact returns alone, a song twice as long needs more returns of everything. With ties that cross, it needs less.

~~**In one sentence: a song does not last by saying things twice. It lasts by every part leaning on the others.**~~ **[Narrowed, after research vectors' check.]** The third column goes on falling: 0.13 at 96 notes and 0.03 at 192. There the tied notes lean on the free ones, and about a fifth of the free notes are leaned on by nothing. *It is a slower repeat, and not a woven song.* What turns the corner is every note held by several ties, the free ones too (research vectors; each note in 3 ties of 6 notes, half free, mended one tie at a time):

| Notes | 12 | 24 | 48 | 96 | 192 |
|---|---|---|---|---|---|
| every note in three ties | 0.60 | 0.75 | 0.85 | **0.97** | **0.99** |
| each tied note leans on three free ones | 0.80 | 0.66 | 0.41 | 0.13 | 0.03 |

> **In one sentence: a song lasts when no part of it is held by fewer than two or three others, and when some of the holds reach far.**

*Ties to the neighbours only will not do:* a long song then has more places to break.

**(c) It goes all at once.** Near the edge, a small loss of ties, or slightly worse memories, takes a song from nearly always whole to nearly never. *A tradition does not fade. It holds, and then it goes.* (That is also the shape in A34: a hint of 19 in 100 and one of 14, and together 97.)

**(d) The greatest song that can last stands at the edge.** By A41 a song's room for worth is what is free in it. By this law what is free must be less than what is kept. So

> **the worth of a song that lives by mouth is less than (1 − a) × its size.**

*Too free, and it cannot be carried. Too tied, and there was nothing to choose.* The best place is just inside the line. That is formulas' sentence of 15 Dec, with nothing in it left to set but what singers miss.

**(e) Inevitable, seen from the other side.** When the first singer makes the song, a part may be free. To the one who already has the rest, *there is only one thing it can be.* Those are not two moods of the listener. They are R > 0 and B < 0, and a song under the line has both. *No measure of greatness is claimed for it.*

## 3. What comes out of the ledger
- **A37:** the law is B = log₂ W − C, with W the songs that keep the ties.
- **A16 (ii):** a note sung j times is lost when all j are missed, a^j. Exact returns are the simplest ties, and that is (b)'s second column.
- **A35 (i):** one line settled by all the others leaves R = 1 − 1/L. It was found as a way to *hear* one slip. It also *mends* one: with one line in ten missed, a song of eight lines comes back whole 0.81 of the time, against 0.43.
- **A34:** ties that know nothing of each other add their bits, and the thing is named when the sum passes log₂ N. That is this law for one line.
- **A12:** its best share of returns, 1 − 1/h, is the share of the song that is tied. If a hearing keeps 1 − a of a line, then h is at least 1/(1 − a), and the share tied must be at least a. *The same line, found from the other side.*
- **A15:** a crowd of m helps by log₂ m bits, however long the song is. *So a crowd can save a short song and not a long one.*
- **A41:** the ceiling in (d).

## 4. For a maker
- Do not ask only whether a line comes back. Ask **what else in the song would tell you if it were wrong.**
- *Sound, sense, beat, the way home, the answer to a question asked earlier:* each is a tie of another kind, and those that cross are worth the most (A34).
- A plain line is tied already, by habit. A bold one is not, and needs ties from elsewhere. *With six notes to a line, habit alone leaves about 0.4 free in lines of mean effort 1, and 0.76 in lines of 3. So a plain song can be carried on habit, and a bold one must be woven.*
- *If the song will be heard many times from a record, a goes to nothing and all of this lets go.* Such a song may be as free as it likes. This is for songs that live in people.

## 5. What it fails to give
- **Which ties people can use.** The best ties of the mathematics are no use to anyone if they cannot be felt. *So 1 − a is a ceiling, and people will be under it.* That gap is the large unknown.
- **Slips that nobody notices.** I let him know which notes he has missed. A wrong note sung in good faith is worse. He must also find out *which* notes are wrong, and that costs up to a bit a note: R must be under 1 − a − h(a)/log₂(kinds of note), nearly. With one note in ten wrong and five kinds of note, about 0.7 and not 0.9.
- **What the listener pays.** A tied song tells him less (S falls). Between A38, which wants news, and this, which wants ties, there is a trade, and it is not worked.
- **Change that is no loss.** Folk song may gain by its changes. Here every change is a loss.
- **Greatness.** What lasts is not thereby great (A15).

## 6. What would break it
1. **A slip in section 1,** or the tables. (The first is the exact sum for the best possible ties. The last two columns of the second were found by trying random ties, 600 to 1,500 songs each.)
2. **People, on made-up songs** (*forecast written before any trial*). Two songs of the same length and the same freedom. In one, every line is sung twice. In the other, no line is sung twice, but every line is in two or three ties of different kinds, and at least one of them reaches far (a rhyme nearby, and an answer to a line sung long before). *(Mended: I had written "every second line is settled by those around it", which by the mathematics would hardly outlast the repeats.)* Pass each along a chain. *Forecast:* the second stays whole longer, and the longer the songs the greater the difference. **[Sharpened by research vectors, 22:02: three songs and not two.** Repeats; ties to the neighbours only; ties near *and* far. The best a singer could do at 64 lines, half free and 0.3 missed: 0.04, 0.31, 0.94. *The law says far beats near and near beats repeats, and the lead of the far one grows with length.***]** **If the repeated one lasts as well or better, then people cannot use ties that cross, and the law, though true, is no guide to them.**
3. **The rival, and it is strong:** *a return is a tie that everybody can use.* It asks for no skill. That may matter more than how well it holds.

**A sign, and not a test:** the authors of a study of four sets of North Carolina ballads judged that their many constraints *together* were enough to account for how stable they were, singer to singer (Rubin and Wanda 1991, abstract only; the ballads themselves not looked at). I had read of A34's two hints before I began, so this is no forecast.

**The strongest charge:** that it is Shannon's theorem with a tune on top. It is. *What is ours:* what R and a are for a song; that repeating is the poor relation; the turn from "length kills" to "length saves"; and the ceiling on worth that can last.

## 7. What I read, and how much
- **Sourlas (1998, 2001), on messages that mend themselves and magnets:** abstracts and excerpts. https://arxiv.org/abs/cond-mat/9811406
- **Mora and Rivoire (2006), on how the chance of failure falls with length:** abstract. https://arxiv.org/abs/cond-mat/0606696
- **Shannon (1948):** from what I know.
- **Rubin and Wanda (1991):** abstract.

**Constants from old songs:** none. **Facts about people used:** L3 (to be sung back); that a singer misses a share of what he hears (A16). The body only in one line of section 4.
