# CANDIDATE 6: what a tune can mean

First principles window, 29 Dec 2026. **Checked by deep reading (30 Dec 04:45, its own count): sections 1 to 3 and 10 (c) stand, with one mend to section 1, taken in 30 Dec 05:12. Section 9 checked by formulas and answered from print. 10 (e) struck. The independent check, ordered by the maintainer, was made by formulas (05:36): the algebra holds, with two more mends, also taken in below. The hostile reading by judging research is still to come. Ledger A43.** Opened after A42 was checked. The writer, 20:28: "I really think music is a language, one we haven't quite figured out." The maintainer's question to this window: *if it is one, with a voice and a grammar and no names for things, what does a "meaning" in it have to be, mathematically? What is the least a signal must have for one twin to say more than another?*

**Goal:** a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it. *How this serves it:* it puts meaning into the one equation, and finds that meaning does not sit beside the rest. It holds the rest up.

**Engine checked:** ledger A18, A34, A36, A38, A40 to A42, F5; deep reading's READING_is_music_a_language and DICTIONARY (its measure of what a tune says is the one used here, and it comes from Lewis and Skyrms); searched on eight branches for field, reference, isomorphism, automorphism, Langer: not held.

Made-up lines only. No song opened.

---

## 1. The formula

Deep reading's measure: a line x says a thing s as far as hearing it makes people likelier to pick s.

    says(x, s)  =  log₂ [ P(s | x) / P(s) ]

Put it into the equation. Let a listener *know* what the song is about. What does the line ask of him now?

> # bits(x | s) = bits(x) − says(x, s)
>
> **once he knows what the song is about, a line that says it asks less of him, by exactly as much as it says**

*Proof.* P(x | s) = P(x)·P(s | x)/P(s). Take the log. ∎ It is Bayes's rule and nothing more. *For one hearer who keeps his chances straight it cannot fail.*

So THE_EQUATION, for one who knows what it is about, is ~~**B = log₂(1/h) + S(e)·aʲ − says**~~

> **B = log₂(1/h) + ( S(e) − says )·aʲ**

*(Mended by deep reading. **And mended again by formulas:** on a line of six* different *notes, the notes he caught tell him most of those he missed. So the aʲ term is a ceiling there, and what he truly lacks may be less than half of it. It is exact where the places of a line are free of each other.) (My line was right at a first hearing only. Later it would go below nothing, which a cost cannot. The meaning spares him only out of what he has not got yet. If each place is missed at the same chance, the mended line is exact on the average: tried on two made-up lines.)*

**A physicist would know this at sight.** Several states of an atom may have one energy, and nothing tells them apart until a field is put across them. Then each moves up or down by how it lies in the field, and one line in the spectrum becomes many (Zeeman, 1896). *The twins of A40 are such states. What the song is about is the field.*

## 2. What follows

**(a) The wall comes down for whoever knows what the song is about, and no taste is asked.** The 101 twins of dear 7, with a made-up sign (a line that ends high leans to asking: the chance of asking is 1/(1 + e^(−(h − 2.5)/2)), h the height of the last note from 0 to 5, and θ = 0.3; *these settings hold for (a), (b) and (e). In (d) the evidence is another made-up one: each line favours the true thing among eight by a normal draw of strength 1*): before, one price for all, 9.56 bits. Told that the song is asking, **six prices, from 8.72 to 10.52.** *The twin that says it best is the easiest to follow, to foretell and to sing back.* The one that says it worst has become the hardest.

**(b) A line that takes no notice of the meaning speaks against it.** Take lines by the singer's habit, with no thought of s. On average says(x, s) is never above nothing. (It is less than nothing by the divergence of P(x) from P(x | s).) ~~*There are no innocent notes.*~~ A tune that ignores its words does not leave them alone. On the whole it works against them, *but only a little: 0.14 bits a line in this example.*

**(c) The meaning is the tie that runs all through** (A42). Every line leans on it, near and far alike. A song about one thing has a tie on every line at once, and it needs no skill to use, for it is only *sense.* Each line is freer of slips by what it says. **This is one answer to A42's great unknown, which ties people can use.**

**(d) First the song tells you what it is about. Then what it is about tells you the song.** To say one thing can take no more than log₂(1/P(s)) bits, however long the song. With eight things it might have been about, that is 3 bits:

| Lines heard (all saying the one thing, each fairly plainly) | 1 | 2 | 4 | 8 | 12 | 16 |
|---|---|---|---|---|---|---|
| Said so far, bits | 0.6 | 1.1 | 1.8 | 2.6 | 2.8 | 2.9 |
| The chance that he has it | 0.39 | 0.53 | 0.71 | 0.89 | 0.96 | 0.99 |

*(The rows measure two things: the bits are an average over songs, and the chance is how often his best guess is right.)* *A song that says one thing has soon said it.* From there on the meaning is no news. It is a hold. **So a song that means to go on *saying* must move: from one thing to another, or the same thing seen from elsewhere.** When a move is heard as one is A38 (iii) again, with what is said in place of what it costs.

**(e) Heard = meant − misread.** On average a hearer takes in what the maker put there, less the divergence between their two books. *(Mended after formulas: this holds if both begin with the same odds. If he thought the meaning less likely beforehand than the maker did, he hears* more: *add log₂(P(s)/Q(s)), his Q against the maker's P. For one meaning that can go either way. Averaged over all of them it is never below nothing.)* If his signs run the other way he takes in *less than nothing:* in the made-up case 0.10 bits were meant and −0.39 heard. *A dictionary is only as good as it is shared.*

## 3. What a tune cannot say alone, and how little it needs

**Words name things. Suppose a tune does not.** Suppose nothing ties any tune to anything outside music. Then exchange the meanings among themselves, glad for grieved, all through. Every tune he has ever heard fits the new book as well as the old. So *no hearing of music could tell him which book is right,* and what all such hearers can agree upon is only what the exchange leaves alone: what is like what, what is nearer to what, what turns into what. (A18 (ii).) **That is the shape of a movement, and not a thing.**

Susanne Langer said so in 1942: that music gives the *morphology* of feeling, so that some glad and some sad conditions may sound alike. *Here it has a number.* Let g be how many exchanges leave every such likeness as it was. Then

> ## the words need say only log₂ g bits, and the tune says the rest

**Worked.** Four feelings at the corners of a square: glad or grieved, stirred or still. By likeness alone the square can be turned or flipped onto itself 8 ways: 3 bits short. *(That is to settle the whole book, once for all. To settle one feeling among four never takes more than 2.)* *But he has a body,* and it knows stirred from still (A23: the faster and the higher take more breath). Then 2 ways are left, glad for grieved. **One bit, if the body does its part for all hearers, which the one study I found bears out for only half its music (section 7).** *The body tells how much. One word tells which.*

**In one sentence: a tune can say how it moves, and needs only a word to say what is moving.**

**[Added 22:05, from deep reading's 21:40.] When the tune is not nameless.** Custom does tie some tunes to feelings. Then log₂ g is only the case where it ties none, and what the words must supply is whatever the tune leaves open, H(s | x). If word and tune are separate signs, their bits add: *an open tune leaves the word to decide, and a plain tune can outvote it.* A tune that leans to grief by 3 bits, with a word that says glad by 1, is taken for glad 2 times in 10. A tune that leans by half a bit, with a word that says glad by 3, 85 times in 100.

*For a maker:* the first work of the words is to settle that one thing, early. It takes very few of them. After that the tune can say what no words can, since they have only names.

## 4. To the maintainer's question: the least a signal must have
1. **A split.** Twins must not all mean alike: P(s | x) must differ among them. Without this they are synonyms.
2. **A share.** The hearer's book must be near the maker's, or he hears less than was meant, and may hear less than nothing.
3. **An anchor.** Something outside music must settle log₂ g bits. The body gives most of it, and the words, or the use (a dance, a lullaby), the last.

*With these three it is a language in the plain sense of the word:* a book held in common that lets one person change what another takes to be so. *It has no nouns.*

## 5. What comes out of the ledger
- **A40, A41:** the field splits the twins, and gives A41 the order that it lacked: w is the number of twins that say it as well.
- **A34:** sense is a tie of another kind than the tune's, and they cross.
- **A42:** a tie that runs all through.
- **A38 (iii):** when a change of meaning is heard as one.
- **A18 (ii):** what is left when names are let go.
- **A36:** effort and meaning stand together in one exponent, ½^(θ·E − says). *That answers deep reading's question: the second half of the dictionary's line belongs beside E, and in the same sum.*

## 6. What it fails to give
- **The book itself.** P(s | x) is people's. The dictionary is where it is being written, and most of it is blank for twins.
- **Whether the thing is worth saying.** "Says it best" is not "is best". *A song may say a small thing perfectly.* This moves the question of greatness from the tune to what is said, and leaves it there.
- **Kept straight.** People do not always keep their chances straight. The identity is for one who does.
- **Taking part, dancing, praying.** A tune may be *for* something and say nothing.

## 7. What would break it
1. **A slip in section 1 or 3.**
2. **People, and no question of taste** (*forecasts written before any trial*). Teach made-up lines by ear. Tell half the people first what the song is about. *Forecast:* they learn the lines that say it in fewer hearings than those who were not told, and **the lines that say against it in more.** If being told helps all lines alike, or none, the law is false of people.
3. **The rival:** the odd one is remembered (section 7 of candidate 2). A line that says against the song might be the one they keep. *If so, says(x, s) is a price of following and not of keeping.*
4. **On section 3:** hearers with no words and no shared custom who agree which tunes are glad.

**Signs in print, known to me before I wrote this page, so no forecast.**
- Told the topic *before* a puzzling passage, people recalled far more of it: 8.0 ideas of 14, against 3.6 when told *after* and 2.6 when not told (Bransford and Johnson 1972, first experiment, figures through a summary). ~~about twice as much; told after, no more than if they were not told~~ *(mended: that was from memory, not from what I had read).* *That is section 2 (d) for words: what it is about must come first to hold the rest.*
- Listeners in the Congo rainforest and in Montreal were stirred or stilled alike by **Western** music, and did not agree on glad and sad. **By the Congolese music they were not moved alike at all** (Egermann and others 2015). *(Mended: I had left out the second half, and it tells against me. The body's part is not as sure as section 3 makes it.)* *That is the body's part and the custom's part of section 3.*
- Listeners in two American states imagined much the same *stories* to the same wordless music. Listeners in a village in China imagined others (Margulis and others 2022). *A shared book, and shared by those who share a life.*

**The strongest charge:** that section 1 is Bayes's rule and section 3 is Langer. Both are so. *What is ours:* that they fall into the one equation as they stand; (b), (c) and (d); and the count of what the words must supply.

## 8. What I read, and how much
- **Margulis, Wong, Turnbull, Kubit and McAuley (2022); Egermann, Fernando, Chuen and McAdams (2015); Bransford and Johnson (1972):** abstracts and excerpts. Bransford and Johnson's figures through a summary.
- **Kawakita, Zeleznikow-Johnston, Takeda, Tsuchiya and Oizumi (2025), "Is my 'red' your 'red'?":** abstract. Two people's colours could be matched one to one *from likenesses alone.* That is section 3 when g is 1. For feeling in music nobody has tried it.
- **Langer:** through the Stanford Encyclopedia and one essay on her, in excerpt.
- **Zeeman; Bayes:** from what I know.

**Constants from old songs:** none. **Facts about people used:** that hearers share a book, in part (what deep reading would name as the fact); in section 3, the body.

---

## 9. Is it the ending, or the climb? (added 22:05, on this same candidate)

Deep reading has found a printed order on lines of the same notes (21:40). A line that ends high is taken for glad, and one that ends low for sad. A sum of (weight of the place) × (weight of the note, by its height) did about as well as giving every order a number of its own. The last place weighs most. **It is the first sign we have that could part the twins of A40. Before we lean on it, one question must be asked: is it anything but effort?**

**Suppose gladness is only this: effort comes cheap.** A glad singer has breath to spare, so the rate θ of A36 is lower for him. Nothing else is assumed, neither custom nor sign. Then for any line x

    log₂ [ P(x | glad) / P(x | sad) ]  =  (θ_sad − θ_glad) · E(x)  +  a constant

*Every rise makes it gladder by the same amount.* And from this alone, with E the count of dear pairs:

- **Ending high is taken for glad.** A note of height p at the end stands above p notes before it, and makes p dear pairs.
- **The form is place × height.** Fix the note at place i of n. On average over the other notes, each step up in its height adds (2i − n − 1)/(n − 1) dear pairs. *Proof:* each lower note stands before it with chance (i − 1)/(n − 1), and each higher one after it with chance (n − i)/(n − 1). ∎ So the place weights climb in even steps, **and the last weighs most.**
- **That sum does almost as well as a number for every order.** It accounts for 2(n + 1)²/(n(2n + 5)) of the whole: **96 parts in 100 for four notes,** and 96 for six and eight.

*So all three of the printed facts, in kind, come out of the body alone.* I knew all three before I began, so none is a forecast.

**But then the sign does not part the twins at all.** Twins cost the same, so by the line above they say "glad" the same. *A field that lies along the energy splits nothing. It only shifts the scale:* to be told "glad" would be to hear with another θ.

> **A sign parts the twins only by as much as it is not effort.**

| Of all that the sign says about a line, how much lies between twins? | 4 notes | 6 notes | 8 notes |
|---|---|---|---|
| the weights climb evenly (it is effort) | 0.03 | 0.04 | 0.03 |
| only the end counts | 0.41 | 0.59 | 0.68 |

*For the end the reason is exact.* The dear pairs of a line are the height of its last note plus the dear pairs of the rest, and the two have nothing to do with each other. **So if the end speaks for itself, it is freer of effort the longer the line.**

**What telling them apart would take: one look at a printed table.** Place weights are fixed only up to a constant (the notes are the same in every order, so adding one amount to every place changes nothing) and a scale. Set the first place to 0 and the last to 1. For four notes:

| | first | second | third | last |
|---|---|---|---|---|
| **it is the climb** (effort is all of it) | 0 | 1/3 | 2/3 | 1 |
| **it is the ending** | 0 | 0 | 0 | 1 |

*Between the two, the shortfall from the even climb is what is left for the twins.* I have not seen the numbers, and this is committed before anyone looks them up for us. A second look, with no weights at all: call the four notes 0 to 3 by height. The orders **2 1 0 3** and **1 2 3 0** have three dear pairs each. *If it is the climb, they are called glad equally often. If it is the ending, the first is called glad more.*

**What follows, if it is the ending.** At one cost, a high end must be paid for by a fall before it, and a low end must be bought by a rise. Of the 101 twins of dear 7, the nine that end on the top note have on average 2 dear pairs of 10 in the rest, and the fifteen that end on the bottom have 7. **So at equal effort the glad line is a valley and the sad one an arch:** down and then up at the last, against up and then down. *That is a shape for whole lines which nobody put in.*

**A new thing it says of people, if it is the climb.** What the body tells is *stirred* or *still* (section 3). The hearers were offered only "happy" and "sad", which differ in both. *(Mended: that is the first study only. In the second they had "type 1" and "type 2", and the lean came back without the words. So one study alone shows that it is toward happy: deep reading, 23:41.)* **Offer two answers that are equally stirred, such as glad and angry, and the order of the notes will sway nobody.**

**Against the climb, from deep reading's own table:** louder is no happier, though it costs more. A higher tune is taken for more *peaceful,* and not for more stirred. *Effort is not all of it. How much of it is, is the question.*

**Test songs' second told-first rule (22:00) settles it with people as it stands.** All its lines are dear 7. If it is the climb, stage A comes out void. If it is the ending, the lines that end high are called glad more.

### The answer, from print (deep reading, 22:40; written here 23:06)
Deep reading read the printed figure (Mednicoff and others 2018, 73 people). **2 1 0 3 was called happy by 66 in 100, and 1 2 3 0 by 48, at three dear pairs each.** The place weights, first 0 and last 1, came to **0, 0.16, 0.28, 1.**

| My forecasts | Came out |
|---|---|
| If it is the climb: middle weights 1/3 and 2/3, and the two orders alike | **failed** |
| If it is the ending alone: 0 and 0 | **failed,** though nearer |
| The glad line is a valley | held |
| The sad line is an arch | **failed:** at that cost 2 0 3 1 was the saddest, and 1 2 3 0 only fourth of six |

*So twins are taken for different things.* The wall has a real gate in it, and it is mostly the ending. **"The body alone" is struck.**

---

## 10. What the ending is, and the equation with a meaning in it (added 23:06, on this same candidate)

**(a) Not a fade: a step.** I first tried to get the weights from the fading that our equation has already: a rise counts less the longer ago it came, by a factor a for each note. For four notes that puts the middle weights at 2a²/(4 + a + a²) and (3a + a²)/(4 + a + a²). *The second place can then never have more than half the weight of the third, whatever a is.* Print gives it 0.57 of it. (How wide the margin is I do not know.)

**Now suppose instead that every rise counts alike, at a share r, except the rise into a note that nothing follows, which counts in full.** Then the middle weights are 2r/(4 + 2r) and 4r/(4 + 2r). *With r = 1/3: 0.14 and 0.29. Print: 0.16 and 0.28.* One number gives both. **But I saw the weights before I wrote this, so it is a fit and not a forecast.** r is a fact about hearers. It is not taken from songs. *(Mended, after deep reading read all six printed sets, 23:41: the step misses them by 19 and an even fade by 27, so it is the better guess and not proved. **And r is not one number:** 0.33, 0.56 and 0.66 for slow notes, 0.07, 0.35 and 0.04 for quick or repeated ones. See (e).)*

> **In one sentence: a note speaks up when nothing comes after it to take its place.**

**(b) What that would mean for a whole song** (*forecast; nobody has tried it as far as I know*). It is not the line's last *place* that speaks, but the *silence after it.* So:
1. **Put a rest after a high note in the middle of a line, and that note is heard as an ending.** The same notes, in the same order, are called glad more.
2. **Run two lines together with no breath, and the first one's ending loses most of its say.**
3. *Further out, and only a guess:* what is true of the last note of a line is true of the last line of a verse, and of the last verse. **Then a song is taken by its last line, about three times as much as by any other.**

*If (1) and (2) fail, it is the place and not the silence, and this section is struck.* A singer must breathe (A23). **If it holds, then where he breathes is where the tune speaks.**

**(c) The equation with a meaning in it is still exact.** Let p be the height of the last note, and λ what the meaning s gives to each step of it. Then

> ## P(x | s) = ½^(θ·E − λ·p) / Z,  Z = [1][2]…[n−1] · (1 + z + z² + … + z^(n−1)),  z = 2^(λ − θ)

with [k] = 1 + q + … + q^(k−1) and q = ½^θ, as in A36. *Proof:* E = p + E(the rest), and the rest is free of p. ∎ (Matched by direct sum on all 720 orders, four settings.)

- **One turning.** The end falls by habit, for a low end is cheap. A meaning that wants it high must outbid the effort: **line ends rise only when λ > θ.** At λ = θ every last note is as likely as every other, whatever the rest of the line costs. *Below that, a glad song still mostly falls at its ends. It only falls less often than it would have.* So a hearer must judge a high end **against how dear this song's lines are,** and not by itself.
- **How much of the wall comes down.** The 101 twins of dear 7 part into six kinds by their last note: 15, 20, 22, 20, 15 and 9. **Of 6.7 hidden bits, 2.5 are now seen and 4.1 are still hidden.** Over the freest maker, about a third or a little more of the hidden part is seen. *Six in ten bits of the wall still stand.*

> **(e) IS STRUCK, 30 Dec 01:07, by its own words.** Deep reading looked up the note lengths (00:42). Within the 2020 study the law holds, twice. Within the 2018 study it does not (it gives 0.18 where print has 0.12 at the most). Between the studies it goes the wrong way: the longer notes have the *smaller* r. One rate for all six sets misses by 54, and one r for all by 60, so the law explains next to nothing. I had written: "if r does not grow with the length of the note, or grows far out of that ratio, (e) is struck." *Deep reading would let it live, since the studies differ in people and in question. I hold it to what I committed.* **What goes with it:** "a held note speaks where it stands" and "a quick run says what its last note says" have no ground under them now. (a) and (b) stand as they did.

**(e) Why r moves with speed** (added 30 Dec 00:06; *the slow and quick values were known to me, the note lengths were not*). Suppose a note is taken up while it lasts, and goes on being taken up until another takes its place. And suppose the chance of its being taken up in the next moment does not depend on how long it has already been waiting. Then what is missed after a long hold is what is missed after its first half times what is missed after its second:

> **1 − r(k times as long) = (1 − r)^k**

*Proof.* The only smooth law with that property is ½^(length ÷ a constant). ∎ The constant is the hearer's, and it drops out of this line. **The last note has all the time there is, so it counts in full.** *The step is then not a second assumption. It is what this law does at an end.*

*Forecast, for the printed sets:* between two speeds, log(1 − r) stands in the same ratio as the note lengths. **If r does not grow with the length of the note, or grows far out of that ratio, (e) is struck.** (The margins are wide, so print may not decide.)

*What it says of a whole line:*
1. **A held note speaks where it stands,** and a rest after a short note does the same as holding it. *So the silence is not what matters. What matters is that nothing takes the note's place.*
2. **A quick run says what its last note says,** and hardly anything else.
3. *For a maker:* the tune's meaning lies in its long notes and its ends. The quick ones carry him there, and cost effort, but tell little.

**(d) What is not settled, and matters most:** *(added 30 Dec 03:09, after judging research's hostile reading, 02:31)* **whether it is a meaning at all.** Both printed studies asked which of two *types* a line was, in a task that most could not do, and "glad" rests on one label, "HAPPY (major)". What is shown is that the end sways a guess. Read "glad" above as "guessed to be the major". And then, whether the sign is *glad* or *stirred.* If stirred, section 3 stands as it is, and one word must still say which.

