# CANDIDATE 14: once is a slip, twice is meant

> **Read A52_A54_AS_THEY_STAND.md first** (31 Dec). *It takes the place of this page wherever the two differ.*

First principles window, 30 Dec 17:29 ET, 2026. **Checked** by research vectors (17:33: the law and the orders hold in a second build) and, in people, by deep reading (18:01); **mended 18:31.** Opened after A51 was checked by three windows and mended.

> **Read it so.** *Two words are changed.*
> **"Fresh":** only a return that is **sung again** is a witness. A replay, or a copy known for a copy, says nothing of the singer. *(In the one trial that comes near, tunes with one unlikely note were simply played three times over, and were called wrong as often as before.)*
> **"Belongs" and not "meant":** what section 2 proves is that the note *belongs to the line.* An accent comes back every time, and nobody means it. **That he meant it, we add ourselves, if we trust him.** Where the page says "meant", read it so.

**Goal:** a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it. *How this serves it:* A51 left open whether a **tune** can ask anything, since a tune has no words. Here is one thing it can ask, and what answers it. It also says what a repeat is good for, which A51 got wrong.

**Engine checked:** ledger A39 (what a return is), A42, A43, A45, A51 with its three checks; NOTE_the_second_book; research vectors' finding that wrong notes scattered over the returns are not a variation. LISTENER_FACTS, L1 to L6.

**A saying that comes first.** Musicians have long said that a wrong note played once is a mistake, and played again is music. *That is not ours.* What is offered here is why, how much, and two things that the saying leaves out: what happens when the note is **dropped** at the return, and why the **same line again** and **another line** are not the same answer.

Made-up tunes and made-up chances only. No song opened.

---

## 1. The principle

A note comes that custom would not have given: out of the key, or a leap, or held too long. *Call it strange.* A hearer has three accounts of it:

- **a slip:** the singer missed. Voices do. Each sounding slips by itself, with chance e.
- **this line's own:** it was meant, here. Then every return of the line has it.
- **the song's way:** this song does that. Then any of its lines may have it.

> ## each time its line comes back with it: the odds that it was meant rise by log₂[(1 − e)/e] bits
> ## and if its line comes back without it: they fall

**In plain words:** *a return is a witness. It is the only thing in the tune that can say, "I meant that."*

If a voice misses one such note in a hundred, one return is worth 6.6 bits: the odds on "meant" are multiplied by about a hundred. **The surer the singer, the less often he needs to say it.** One miss in ten: 3.2 bits. One in a thousand: 10.

## 2. The proof, two lines

Let q be the hearer's chance, after the first sounding, that this line owns the note, supposing it was meant at all. If it was meant, the return has it with chance q(1 − e) + (1 − q)e. If it was a slip, with chance e. **The first is the larger whenever e is under a half and q is not nothing.** So the return raises "meant". Turn it round: the return is plain with chance qe + (1 − q)(1 − e) if meant, and 1 − e if a slip. **The first is the smaller.** So the plain return lowers it. ∎

*No size enters. It holds for every singer who is right more often than wrong.* The full 6.6 bits are had when q is near one; the first return gave 6.5 in the count and each one after it 6.6.

## 3. Worked: four songs of four lines
*(Same lines. Only the strange note's place differs. Chances invented: a slip 80 in 100 before anything is heard, this line's own 15, the song's way 5; e = 1 in 100; a line owns such a note 3 times in 100 by itself, and half the time if it is the song's way.)*

*The likelihoods, which research vectors asked for:* under **a slip** no line owns the note, and each sounding has it with chance e. Under **this line's own** any line may own one, each with chance 3 in 100. Under **the song's way** each line owns it with chance a half. A line that owns it has it at each sounding with chance 1 − e, and one that does not with chance e. *So before the return a strange line is only three times likelier under the second account than under the first, and not a hundred times.* Research vectors' build takes line B to own it for certain under the second account, and there "once" stands at 0.95 and not 0.60. **The orders are the same in both.**

| The song (′ marks the strange note) | It was meant | It is the song's way | How strange the first one still is | The next new line will have it |
|---|---|---|---|---|
| once: A B′ C | 0.60 | 0.32 | 5.6 bits | 0.17 |
| **its line returns with it:** A B′ C B′ | **0.99** | 0.60 | **0.9** | 0.31 |
| **its line returns without it:** A B′ C B | **0.16** | 0.01 | **6.6** | 0.02 |
| **another line has it:** A B′ C D′ | 0.98 | **0.91** | 2.5 | **0.46** |

1. **Dropped is worse than never brought back.** *A strange note left out when its line returns has been taken back.*
2. **The return and the new line do different work.** The return says *I meant it.* The other line says *this is how I speak.* One frees the note from being a mistake; the other gives it to the rest of the song.
3. **It needed no words.**

*Over twenty thousand made-up hearers, every chance drawn at random (a slip rarer than a line's own strangeness, and that rarer than the song's way):*
- **"It was a slip":** most after the drop, then once, then another line, and least after its own return. **Every time.**
- **"The next new line will have it":** more after its return than after once, and more after once than after the drop. **Every time.**
- **And more after another line than after its own return: 947 times in 1,000,** *with e under 1 in 10 (research vectors' build: 0.66 of hearers with e up to a half, 0.89 under 1 in 10, 0.96 under 1 in 50).* *So: that the return clears the note and the drop condemns it is proved (section 2). The rest of the first two is counted and not proved. This last is a strong tendency and not a law.* It fails for poor singers, or where the song's way is hardly commoner than a line's own.

## 4. What this does for A51: two questions, and two answers

A strange thing asks two questions, and I had run them together:

> **Did you mean it?** Its own return answers.
> **Why?** Only another line can answer.

- **What a loop answers.** By this law the return of a *plain* line answers next to nothing (0.02 bits), because nothing had been asked. The return of a *strange* line answers 4.7. *So a loop replies exactly as much as it was strange, once, and after that it has nothing more to say.* That is why my loop replied nothing and research vectors' loop replied a little. Mine left no room for "did you mean it?", and theirs left some.
- **Section 8 of candidate 13 said "To this a return is nothing." It is wrong,** and is struck there.
- **A tune can ask the first question without a word.** Whether it can ask the second I still do not know.

## 5. What else comes out of the ledger
- **Damage and variation** (research vectors: wrong notes scattered over the returns are no variation). *Derived:* a change made at one return and never again is most likely a slip, 0.82. The same change **kept** at the next return: 0.30, and 0.05 for a surer singer. **A variation is a change that is kept.**
- **NOTE_the_second_book:** in print, a last note outside the key hardly grew less surprising over hundreds of hearings of the same tune. *If that is right, more returns of its own line will not make such a note ordinary to the quick ear.* What this page offers is that **another line** might: in the next new line it costs 2.6 bits after one sounding, 1.7 after its line has returned, and 1.1 after a second line has had it. **Offered, not derived:** the hearer here weighs reasons, and the quick ear may not.
- **A42 and A45,** no part held by fewer than two: *kin and not derived.* There, two so that it is not lost. Here, two so that it is believed. The number is the same and the reason is another.
- **L6, a company.** If N people sing the strange note together, and miss each by himself, a slip has chance eᴺ, **so singing it together once is worth as much as N − 1 returns.** *A strange note is safest in the refrain.* (By A45's lesson, people who sing side by side do not miss each by himself, so read N as the smaller number there.)

## 6. For the maker, in plain words
*(31 Dec, 09:43: what would follow if the page is true of people. The drop has never been tried, and "never" in 2 below is the page's word and not a finding.)*
1. **If there is something strange in the tune, bring its line back with the strange thing in it.**
2. **Never bring the line back with the strange thing smoothed away.** That says you had not meant it.
3. **If you want it to be how this song speaks, and not only how that line goes, put it in a second line.**
4. If you change a line on its return, keep the change.

*A gate and not a score.* It does not say that a song should have anything strange in it, or how much.

## 7. What it says that is new, about a whole song (*forecasts, before any trial; no taste asked*)
Four made-up tunes of four lines, the same lines throughout: A B′ C A (once); A B′ C B′ (its line returns with it); A B′ C B (dropped); A B′ C D′ (another line). Two questions, to different people.
1. ***Did the singer make a mistake anywhere?*** Yes, most often where the note is dropped; then where it comes once; then where another line has it; least where its own line returns with it.
2. ***Here is a new line, with the same strangeness in it. Could it come from this song?*** Yes, most often after another line has had it; then after the return; then after once; least after the drop.

*What print says already, for language (deep reading):* "another line over return", on question 2, is the safest step; "return over once", on question 2, the least safe, for ten hearings of one thing taught people nothing about what else belongs. On the dropped note there is nothing in print. **The returns must be fresh takes.** *And one forecast more, which is deep reading's:* a return sung afresh clears the singer more than one pasted from the first take.

**Forbidden:** the dropped note called a mistake *less* often than the note sung once. **And the boldest:** the return and the other line change places between the two questions. *(The count for a singer who misses 3 in 100: "meant" 0.95 after the return and 0.86 after the other line; "the next will have it" 0.26 and 0.35.)*

## 7b. Can a thing be vouched for by what came *before* it? *(deep reading's question, 31 Dec 11:18; an answer, 11:44, and nothing opened)*
*"A joke puts the strange thing last. A punch line is answered by what came before it. A52 lets only what comes after vouch."*

**Yes, on one condition: what came before must already have had a second meaning.** Say the earlier lines can be taken in two ways, the plain one and another that he has not noticed. If the strange last thing is just what one would expect *under the other,* then it needs no later witness. It has one already, sitting in what he has heard. In letters: it is safe when

> P(the other meaning | what came before) × P(the strange thing | the other meaning)   is more than   P(a slip) × P(the strange thing | a slip)

*And that is why it pays but once.* The next time he hears it he knows the other meaning from the beginning, and nothing turns over. **A return, or an answer that comes after, does its work again at every hearing for one who goes by habit. A punch line does not.** So for a thing that is to be sung many times I should still say: not last.
*And his second point, that the end of a verse is not the end of the song, is right and mends mine.* **What should not come last is what is strange and *new* there.** In a tune sung to several verses, a strange last line has been vouched for by the second verse.

## 8. What it fails to give
- **It assumes a thing that is not on the list:** *hearers know that singers miss.* L5 grants a body and a breath, and does not say that. I do not add it to LISTENER_FACTS. I say that this page needs it. For a voice that never missed, nothing here would hold.
- **The end of a song.** A change on the last return has nothing after it to vouch for it, so by this law it is suspect. People may well expect the last time to be different, and that is a different account, not in here. *So the page is silent on last lines.*
- **Kinds of change.** Two lines each changed at their return, in the same manner, are "its way of changing". The hearer above cannot think that thought, and calls both slips.
- **How soon.** Until the return comes, the note stands suspect. Deep reading found (for sentences) that a question is best answered while it is still held. *That would say: bring the strange line back soon. A guess, not derived.*
- **The quick ear.** "How strange" is here what a hearer would say who weighed it up. What pricks the ear in the moment may be slower to learn, or may never learn.
- **Whether the strange thing was worth meaning.**

## 9. What would break it
A slip in section 2. The two trials. A people who hear a note as *more* of a mistake for being repeated: "he has learned it wrong." *That is a fourth account, a singer who has the line wrong by heart, and for a singer they do not trust it might well win.* **It is the strongest charge I can bring.** Where the hearer thinks the singer made the song, it has no force. Where he is singing somebody else's, it has.

**Constants from old songs:** none. Every figure rests on invented chances; the laws of section 2 rest on none. **Facts about people used:** one, unlisted, named in section 8.

*Script:* scratch only, a hearer with three accounts, by Bayes; the four songs, and 20,000 hearers drawn at random.
