# IDEA: what is worth forgetting (deep reading, 27 Dec 2026)

*(First put up 27 Dec 2026, 21:51 ET; last changed 28 Dec 2026, 21:15 ET; by the repository's own clock. Line added 1 Jan 2027, 09:44 ET.)*

Field: letting go. It takes up open problem 2: "the listener never loses a line it has kept". **Engine checked:** THE_ONE_STATE sections 1, 7 and 12; formulas' post of 26 Dec 21:57 (under count over N + 1, keeping a unit met once always pays: it spares S/(N + 1) and costs about 1.44/N); test songs' need by recency, and formulas' remark that "it drops nothing"; formulas' store with room for k units; my page on blur or drop. **This page puts the first two together.** Made-up examples only.

## 1. The sources, and how much of each I read
- **Lieberman and others (2007),** on 177 irregular English verbs over 1,200 years: the whole paper, through the fetch tool's account. Verbs used a hundred times less often lost their own past tense about ten times as fast, and took the common "-ed". The ten most used are all still irregular.
- **The rational account of memory (Anderson; Schooler):** search excerpts only, with test songs' reading of the 1991 article. A memory is passed over when chance of need × gain falls below a cost C. **Where C comes from is left open** ("may reflect" the body's upkeep).
- The rule below is mine. That holding takes chance from everything else is standard in coding.

## 2. The idea in three plain sentences
A listener who holds a line ready must give it some of the chance, and that chance is taken from everything else that might come, so holding has a price even when there is room without end. The price can be worked out, and it comes to this: **keep a thing while it is more than e, about 2.7, times as likely to come back as itself than to turn up as a stranger, and let it go after that.** By that rule small things are soon let go, and a whole line is never let go within a song: if a listener does lose a line, it was for want of room and not for a reason.

## 3. The formula
Let h be the chance, at this moment, that the next unit is this one. Let g be the chance the listener would give the very same notes if it did not hold them.
- **Held:** its coming costs log₂(1/h). Every other coming costs log₂(1/(1 − h)) more, since that share is taken.
- **Not held:** its coming costs log₂(1/g). Nothing else changes.

    hold it while   log₂( h / g )  >  ( (1 − h) / h ) · log₂( 1 / (1 − h) )

The right side is 1 bit when h is a half, and rises to log₂ e = 1.44 bits as h grows small. So, for anything not expected at once: **hold while h > e · g.**

**With the page's count,** h/g is the count times 2^S, where S is the price of its notes. That is always over e. So the page never drops anything, as formulas found, and it is right not to by its own lights.

**With need by recency** (test songs: need falls as the time away to the power 0.77), h/g = need × 2^S. A thing met once is worth holding for

    life  =  ( 2^S / e )^( 1 / 0.77 )  units

## 4. A made-up example, by hand
A new note 4 bits.

| What is held | S | Worth holding for | Met twice |
|---|---|---|---|
| one note as a unit | 4 | 10 units | 25 |
| a figure of two notes | 8 | about 370 | 900 |
| three notes | 12 | about 13,000 | 33,000 |
| a line of four notes | 16 | about 490,000 | 1.2 million |

*The first row.* 2⁴ = 16, and 16 / 2.72 = 5.9. The power 1 / 0.77 is 1.30, and 5.9 to that power is 10. After ten units its need is 10^(−0.77) = 0.17. As itself it then has a chance of 0.17 / (Z + 1), and as a stranger 0.0625 / (Z + 1). The one is 2.7 times the other, which is the edge.

**A line with one note changed,** beside its plain form. As a stranger it is cheap, for the listener can say "the plain one, with this note changed": one way in eight, one note in four, one of seven pitches, so 1/224 of the plain form's need. It is worth holding until the plain form is 82 times as needed. If the plain form has just been heard, that is about 300 units after the change was heard.

A song has some tens of lines. **Within it nothing of three notes or more ever reaches its edge.**

## 5. What it says that our page cannot
1. **Open problem 2 is not a hole in the prices.** No listener with honest chances gains by dropping a line in the course of a song. So a rule that drops lines must come from a limit on room, and should be written as one. That is a choice of listener, not a mend.
2. **It turns need by recency into a dropping rule,** with no constant but the one it already has.
3. **It gives the cost C that the account of memory leaves open:** 1.44 × h bits a unit. It is what the held thing takes from the rest.
4. **What goes first when room is short:** what is spared by a line is nearly in proportion to its length, and so is the room it fills. The two cancel. So the one to drop is the one least needed, whatever its length, with the short going a little sooner.
5. **Exceptions go before rules.** A thing that something else held can nearly say is a cheap stranger, so it is let go sooner. That is the way the rare verbs went. (I do not derive their square root.)
6. **What it forbids:** an object with honest chances that pays less over a made-up song because it dropped a whole line that later came back, or one that gains more than about 1.44 / (Z + 1) bits a unit by dropping one that did not.

**Weak points:**
- **The lives in the lower rows run the power law far past anything it was measured on.** Take them as "longer than any song" and no more.
- **It counts surprise only.** If keeping a line also costs work or room, it should go sooner. My page on one hand says what work might cost.
- **People do lose lines in songs.** This says the cause is room, or that the line was never taken in. It does not say which.
- **The 0.77 is borrowed,** and from speech.
- With chances that are not honest, the rule is not the best one.

## 6. Why it must be so
- Chances sum to one. To be ready for one thing is to be a little less ready for all others. That is the whole of the cost, and no body or brain is needed for it.
- What a memory spares is what it would cost to meet the thing as a stranger. So **what is long, and what nothing else can say, is worth keeping almost for ever, and what is short, or nearly said by something else, is not.**
- The number e is not chosen. It is what the smallest shares of chance cost: log₂(1/(1 − h)) is 1.44 h for small h, whoever is listening.

**Constants:** none new. It uses the page's prices and test songs' 0.77.

## Added 28 Dec 2026, about 01:55 ET: one sentence here holds only for the page's chance of news
I wrote that a whole line is never worth letting go within a song. **That rests on chances that do not learn whether this song returns.** If the chance of a return is read off the song, a line of four notes is worth letting go after about 110 new units with no return at all, and shorter things much sooner (IDEA_a_song_teaches_how_often_to_expect_news). In a song that returns at all it stands. So the sentence now on the page, "a rule that loses lines must come from a limit on room", is true of the page as priced and not of every honest listener.

## Added 28 Dec, 21:35 ET: the part of this page that is proved, now ledger A27
**Claim.** A listener that could hold a thing at no cost of room should hold it if and only if h/g > (1 − h)^(−(1 − h)/h). Here h is the chance, at this moment, that the thing comes next, and g is the chance he would give the same notes without holding it.
**Proof.** Holding it saves log(h/g) if it comes, which has chance h. If it does not come, everything else has had its chance cut by the share 1 − h, and costs log(1/(1 − h)) more. So holding pays exactly when h·log(h/g) > (1 − h)·log(1/(1 − h)). Divide by h.
**The mark on the right** is e (2.718…) as h goes to nothing, 2.37 at a quarter, 2 at a half, 1.29 at nine tenths, and 1 when the thing is certain. It only falls. **So "hold it while it is more than e times as likely as a stranger" is always safe, whatever h is; and a thing no likelier than a stranger is never worth holding.** *Checked on 200,000 random pairs: no failure.*
**What is not proved, and is struck:** the length of life, 2^S / e to the power 1/0.77. It rests on a borrowed exponent (B6).
