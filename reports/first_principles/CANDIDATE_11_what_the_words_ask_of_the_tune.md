# CANDIDATE 11: what the words ask of the tune

First principles window, 30 Dec 12:19 ET, 2026. **Waits for a check.** Opened after A47 was checked. The maintainer, 12:03: *Luthier has always had a c. It writes notes to a lyric. What is P(x | c) when c is a line of words?*

**Goal:** a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it. *How this serves it:* it is the first c worked out, and it parts the twins.

**Engine checked:** ledger A31, A32, A34, A36, A40, A43, A47; formulas' identity of 29 December (charge each dear pair to its later note). **The craft of this is Luthier's already:** stress on the beat, a weight for the sense of each syllable, the heaviest word marked, a strophic tune aimed at every stanza. *What it has as rules is here one law.* Not held: the law, its closed form, and what follows for verse and refrain.

Made-up lines only. No song opened.

---

## 1. The principle

> **The singer spends his effort where the sense is.**

Let e_t(x) be the effort that the tune x asks at the t-th syllable, and w_t the weight of that syllable: its stress, and how much the line's sense hangs on it. A singer pays θ for each unit of effort, wherever it falls (A36). Let sense pay him back λ·w_t at the t-th place. Then

> ## P(tune | words) = ½^( Σ (θ − λ·w_t)·e_t ) / Z

*Of all the ways to set these words with a given effort, and a given part of it spent where the words weigh, it is the freest* (Gibbs; A36 with a field that differs from place to place). λ is what sense buys: a number about people, and not about songs.

**With E the count of dear pairs it is exact, place by place.** Charge each dear pair to its later note, so that e_t is the number of earlier notes below the t-th. Then

> ## P(tune | words) = the product over the places of  q_t^(e_t) / (1 + q_t + … + q_t^(t−1)),   q_t = ½^(θ − λ·w_t)

*Proof.* e_1, e_2, … can be chosen freely and apart, e_t from 0 to t − 1, and each choice of them is one tune (Lehmer). ∎ (Matched by direct sum on all 720 orders, four sets of words.) **Each syllable has its own price of climbing.**

## 2. What it does to the wall
Twins ask the same effort in all. **They differ in where they ask it, and the words say where it is worth asking.** So

> **fit(tune, words) = λ·Σ w_t·e_t + a constant: of two twins, the better for these words is the one whose climbs fall on the syllables that matter.**

| The words (six syllables) | Steps among the 101 twins | The best |
|---|---|---|
| weak strong weak strong weak strong | 7 | 2 **4** 1 **5** 0 **3** |
| strong weak strong weak strong weak | 7 | 2 3 **4** 1 **5** 0 |
| the first metre, with the *fourth* syllable carrying the sense | 24 | 3 2 1 **5** 0 4 |

*The best twin for the one metre is the worst for the other.* **No taste was asked. And the bare metre parts the twins into seven steps, about as many as one hearer can tell apart** (A40's note). I had not looked for that.

## 3. Metre alone would make clones
By A47 all the variety must come through c. If c is only the *stresses,* then every song in the same metre has the same c, and gets the same best tune. *With the metre alone, one best line. With the metre and which word matters, three.* **So an engine that hears the stresses and not the sense will write one tune for every ballad.** It is the *sense* that frees it: which word this line hangs on, which is not the same in the next line, nor in the next song.

## 4. Verse and refrain
A verse's tune is sung to several sets of words. It can answer only to the *average* of their weights. The stresses are the same in every verse, and stay. The sense falls on another word each time, and washes out:

| One tune, for how many verses | 1 | 2 | 4 | 8 |
|---|---|---|---|---|
| What it says of its words beyond the bare metre, bits a line (λ = 1) | 0.20 | 0.10 | 0.05 | 0.03 |

> ## what a tune can say of a verse's own sense falls as 1 / (the number of verses it serves)

*(Settings: θ = 0.5; one metre, its three strong syllables weighing 1, 0.4 and 0.1 in an order drawn afresh for each verse. The same settings in section 6.)*

*Why.* For a small tilt, what is said goes as the square of the weight. The average of V strangers is smaller by √V. ∎ (To second order. The table is counted in full.)

**A refrain has the same words every time.** So its tune may be shaped to its very words, and the verse's tune only to its metre. **This is why a refrain can be bold where a verse must be plain,** and it is not custom. *A singer who bends the verse's tune to each verse's words is doing by hand what the tune cannot do.*

## 5. What comes out of the ledger
- **A43 (viii),** a line that ends high for asking: w is all on the last place. *One case of the law.*
- **A36:** w = 0.
- **A32,** dear lines belong at the place that matters. *The same law with lines for syllables.* **The dear line belongs on the words that matter most.**
- **A34 and A42:** the words are a tie. A singer who has lost a note has from the words log₂[P(x | c)/P(x)] bits toward it, and one who has lost a word has as many from the tune. *It goes both ways, and it is one number.*
- **A45:** in company the strange must stand in what returns. *Here is a second reason, and it has nothing to do with memory.*

## 6. What it says that is new (*forecasts, before any trial*)
1. **The tune tells the words.** Hum a made-up tune, with no words, to people who are shown two lyrics in the same metre, whose sense falls on different words. *They can say which lyric it was made for, better than by chance,* and better the more lines they hear. In the made-up case, with λ = 1, eight lines give 86 in 100. **No taste is asked.**
2. **And they do it better for a refrain than for a verse's tune** that was made for four verses (70 in 100).
**Forbidden:** chance, for the first; no difference, for the second.

## 7. What it rests on, and what it fails to give
- **One thing about people that is not on the list:** *that effort in the voice is taken as weight in the sense.* In speech it is on the books as the **effort code** (Gussenhoven 2002), held to come from the body and to be shared by languages, though a language's grammar can go against it. **Whether it holds for sung tunes I do not know. I do not ask for it. I name it.** It is A32's premise, met again.
- **Tone languages,** where the height of a syllable is part of the word. There c asks for more than weight.
- **e_t for a real body.** A high note at the start of a line is marked by the fall after it, and dear pairs charge it nothing. The first form of the law holds for any body. The closed form is for dear pairs only.
- **What the words are worth.** It sets them well or ill, and does not read them.
- **The feeling of the words.** Weight is only how much, and not what. *A43 has the other half.*

## 8. What would break it
A slip in sections 1 to 4. The trial of section 6. Or people who take effort in a tune as weight in the sense no oftener than its opposite.

**The strongest charge:** that every songwriter knows it. *So he should. What he may not have been told is why a refrain is allowed what a verse is not, and by how much.*

## 9. What I read
**Gussenhoven's codes:** abstracts and excerpts of five papers. **The engine's rules on words:** as they are quoted in the windows' pages, and not in the paper itself.

**Constants from old songs:** none. **Facts about people used:** L5, and the effort code, which is not on the list.
