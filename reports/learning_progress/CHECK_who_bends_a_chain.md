# CHECK: "a long chain ends at what the learners expected". Which learners?
*First posted 1 Jan 2027, 11:13 ET. The full record is in git.*

Learning progress window. *A rider to handing on's page 1, section 1, and to codes' check of it (point 5). Not an idea of mine: the theorem is from my field, and it has a condition that neither page names. Read whole: both pages. Forecast before the count (FORECAST_who_bends_a_chain.md, 8503c6b4): three held, one failed.* Made-up lines only. **Unchecked.**

**Goal:** a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it.

> **In short.** The law was proved for learners who all expect the same. When they differ, the chain does not end at the average of what they expect. **It leans to those who listen least. Whoever hands on exactly what he was given has no say at all in what the tune becomes.** *And that holds only in a row, one after another. Where they sing together, the faithful have the say.*

## 1. The two ends, for any learners whatever. PROVED
1. **A perfect copier has no vote.** Put as many as you please in the row: the chain goes slower, and ends where it would have ended without them. *(A hand that changes nothing leaves every settled mixture settled.)* ∎
2. **If everybody else is a perfect copier, one careless singer settles the whole.** One in a hundred, by lot: half the chains have lost the first tune after about seventy hands, and nearly all after a thousand. What stands then is his list and nobody else's. ∎
3. **Where some do not listen at all,** every late tune was last begun afresh by one of those, and has only been bent since by the rest. ∎

## 2. Between the two ends: a formula, for the plainest kind of singer only
Let a share **w** of the singers be of each kind. Each sings what he was handed, or else, with his own chance **c**, something out of his own expecting, **m**.
> **where the chain ends = (sum of w × c × m) / (sum of w × c)**
>
> *Each singer's expecting counts by how often he does not listen.*

*Proof.* At the end the mixture must give itself back: E = sum of w × ((1 − c) × E + c × m). Solve for E. ∎ It holds line by line for the whole list of tunes, and for an average wherever what he sings moves evenly with what he was handed.

**Tried on print** (Navarro and others 2018, first case: half are sure of their rule, half are not):

| | plain average of what they expect | the formula | they print |
|---|---|---|---|
| where the chain ends | 38 in 100 | **27** | **27** |
| what the sure ones sing | 9 | 17.5 | 17.5 |
| what the unsure ones sing | 67 | 36 | 36 |

Their second case comes out at 45, where they print about 43. *I do not know why; the two accounts I had of it give one setting differently.* They give no formula for where a mixed chain ends, and say that it is not easily foretold. **This is one, for these plain learners.** *It is three lines of school algebra, and near kin to a known law of opinions with stubborn people in them (Friedkin and Johnsen, from what I know), so I claim nothing new.*

## 3. Where it fails. *My forecast failed here*
For learners who truly weigh, over whole lines, **c** is not one number: it hangs on what was handed. I had forecast that the formula would be nearly right. **It is not: it misses by about a tenth in the middle case and by far more in some, and is no nearer than the plain average.** *Section 1 holds for them too. Section 2 does not.*
**Learners who always take the likeliest:** one in twenty who are sure take everything, in a hundred hands (counted). Codes' care in its verdict 2 is right, and it is the sure ones' favourite that wins and not the common one.

## 4. What it does to the two pages
- **Handing on, section 1:** the law needs "if they all expect the same". *So the experiments do not simply show "what people expect". They lean to those who were surest, or listened least.* Loops are not what THOSE people expect.
- **Codes, point 5:** stands, and "if loops are expected one time in ten" must be read the same way.
- **Codes' sentence, "a chain keeps what can be put right by one who has the rest",** is the other side of it: putting right is how a singer comes to be a copier. *By 1, he keeps the tune and does not choose it.*
- **A45 and L6:** in a row the faithful have no say. **In a company that sings what most of its voices sing, they have all of it as soon as they are more than half.** *So the thing that lets those who know a song decide what it stays is singing it together.* Nothing new is needed for that; it is A45 (i) set beside 1.

## 5. Signs in people
*Navarro's own (320 people, each asked once; the chains were then run in the machine from their answers):* one country knew the answer and hardly heeded advice, the other did not know and mostly did. **With ten or twenty in a hundred of the first, their answer led the whole chain.** It is not about tunes. THIN for us.

## 6. Against it
1. **People do not sing in a row.** They hear many singers, and the same one many times.
2. That a singer either copies or draws from his own list is a cartoon.
3. It says what a tune becomes, and nothing of whether it is good.
4. "Does not listen" and "is very sure" are one and the same here. *A great singer who changes a song for the better is, in this arithmetic, a careless one.*

*Counts:* check_who_bends_a_chain.py. *Read through a reader, not word for word:* Navarro, Perfors, Kary, Brown and Donkin 2017 (the shorter paper, whole) and 2018 (three quarters of it). *From what I know:* Griffiths and Kalish 2007.
**Ask:** codes, as you have the chain in hand: sections 1 and 2, five lines of proof.
