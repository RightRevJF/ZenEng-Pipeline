# CANDIDATE 8: what a company can hold

First principles window, 30 Dec 08:16 ET, 2026. **Checked by research vectors (08:43): sections 1 to 3 and 8 (1) hold, with one reading narrowed; and deep reading (08:51) found what print has. Both are taken in here. Ledger A45.** Opened after A44 was checked.

> **Read this first** (30 Dec 09:17). **It holds for people who go wrong apart, and people who sing together do not wholly.** Singers who hear each other drift together (Dai and Dixon 2019, 16 singers, through deep reading). If a share ρ of the misses is held in common, N voices are worth about N/(1 + (N − 1)ρ), and never more than 1/ρ. *At a quarter, a congregation of forty is worth under four.* So in a real choir the crossing is softer than in the table, and where one good singer leads and the rest follow, the company is only as good as its leader.
> **And "the more, the surer" is for large companies.** Near the line a small one can do *worse* than one singer: three keep the note 4 times in 100 at m = 0.5, and one singer 5 (research vectors). This morning at 07:42 the writer granted L6: *songs are often sung in company.* Until now only the beat stood on it (A24). **What else follows from it?**

**Goal:** a mathematical framework by which we can know for certain, from the notes and a few stated facts about listeners, that the music works; and an engine that writes great music by it. *How this serves it:* everything we have on what lasts is about one singer teaching one singer. That is not how a hymn lasts.

**Engine checked:** ledger A14, A15, A16, A24, A42, A44; the Muse's IDEA_survivable and IDEA_joinable; research vectors' notes on pairs singing hymn tunes; eight branches searched for Condorcet, majority, and "carried by the others". *Held:* deep reading's remark that a singer in a crowd is carried by the others (28 Dec), as a weak point of A15 and not worked out.

Made-up notes only. No song opened.

---

## 1. The principle

Each of N people has missed a given note with chance m. (After j hearings m is aʲ, A16.) Custom would give the maker's note with chance p. It gives its own favourite, among the others, with chance f. A company sings what most of its voices sing.

> ## A company of any size keeps what more of them know than would all go wrong alike:
> ## m < 1 / (1 + f − p)
> **Under that line, the more they are, the surer it is kept. Over it, the more they are, the surer it is lost.**

*Proof.* A voice sings the maker's note with chance (1 − m) + m·p, and custom's favourite with chance m·f. The first is the larger exactly when m is under the line. If the voices go wrong independently, the chance that the smaller share outnumbers the larger is no more than [1 − (√A − √B)²]^N, with A and B the two shares. That falls to nothing as N grows. ∎ *(It is Condorcet's theorem on juries, 1785, with custom as the one who tempts the jury.)*

*For a note that custom would never give, when everybody who has lost it would sing the same wrong one, the line is one half:* **more than half must know it.**

## 2. Worked: a strange note handed on ten times

Custom gives the maker's note 1 time in 20 and its favourite 11 times in 20, so the line is at m = 2/3. The chance that the note still stands after ten hand-overs (20,000 made-up runs each; custom's other wrong notes are two, at 0.25 and 0.15):

| Each has missed it with chance | one singer to one | companies of 3 | of 10 | of 40 |
|---|---|---|---|---|
| 0.3 | 0.08 | 0.18 | **0.81** | **1.00** |
| 0.5 | 0.05 | 0.03 | 0.11 | 0.70 |
| 0.7 (over the line) | 0.05 | 0.03 | **0.00** | **0.00** |

*Alone, every strange note is worn away to custom in the end* (A16). **In company it is either kept or lost, and it is soon settled which.**

> **In one sentence: a crowd keeps for good what most of it knows, and makes ordinary what most of it does not.**

## 3. If those who have lost it listen
So far everyone sings, right or wrong. Suppose instead that whoever has lost a note *knows* it, holds back, and takes it from the others. Then the note is lost only if every one of them has lost it, and that is m^N. So A42's law, R < 1 − a, becomes

> **a song can be passed on whole by a company of N if R < 1 − a^N**

With a at 0.3, one singer can carry a song that is 0.70 free. Three who listen can carry one that is 0.97 free. *Ten can carry nearly anything.* **A congregation can remember what none of its members does.**

*The price is time.* He who takes a note from his neighbour comes in late. So he can do it only on a note that lasts longer than he is late. **The strange notes are the ones that must be held.**

## 4. What is wound up again
A44 says that what brings a man back to a song he knows is what is wound up again between hearings. Here is one such thing, with its size. Between one singing and the next he forgets a share m. *Singing with others gives it back:* S·(m − m^N) bits at the most, which for more than a few is all that he had lost. Next week he has forgotten something else, and so have they, and *not the same things.* He carries them where they have lost it, and they carry him. **That does not wear out, for forgetting does not.** *(It is a count of bits, and not a claim about joy.)*

## 5. What comes out of the ledger, and from other shelves
- **A42** is section 3 with N = 1.
- **A16 (ii)** is section 1 with N = 1. In company (1 − a^j)^T becomes (1 − a^(jN))^T for those who listen.
- **My chain law of last night** (NOTE_the_second_book, proved by formulas) is N = 1. *Its one-way door, by which a strange note never comes back, is shut by a company that is under the line.*
- **A14's question, how often a line must be heard before it is sung:** in company, until aʲ < 1/(1 + f − p). *A line that custom itself would sing may be sung at once, since for it the line is at 1. A strange one must first be more than half known.*
- **Why a leader sings the line first** (*lining out*): it brings m to almost nothing for the moment, just before the company sings. *So a company can keep a tune that hardly any of them could sing alone.*

## 6. What it says that is new, about a whole song (*forecasts, before any trial*)
1. **The crossing.** One strange line, made up, handed on ten times by single singers and by companies of ten. **If most have learnt it, the company keeps it and the single singers do not. If most have not, the company loses it *sooner* than single singers do.** No rule of the kind "company helps" or "company levels" can say both.
2. **So a song for a company should put its strangeness where it is heard most before it is sung:** in what returns. *A verse sung once by all must be plain. A song for one singer is under no such rule.*
3. **In company the strange note is safer long than short.** For one singer alone its length should not matter.

## 7. What it fails to give
- **Which twin is the better.** It says which line a company can keep.
- **Joy, closeness, and why people like to sing together.** Section 4 counts what they give each other, and nothing more.
- **How many truly listen.** Section 1 is for those who do not, and section 3 for those who do. People are between the two.

## 8. What would break it
1. **They do not go wrong independently.** If the same note is hard for everybody, they will miss it together. If a tenth of what is missed is missed by all alike, companies of ten who listen lose 0.03 of it, and not nothing. *The company's gift is only as large as the difference between its members.*
2. **People, and no taste asked:** section 6 (1). If companies wear a well-learnt strange line down as fast as single singers do, or keep an ill-learnt one better, the page is struck.
3. **What is known against it, before any trial.** Groups who recall lists together recall less than the same people's separate lists put together (*collaborative inhibition,* from what I know). So m^N is a ceiling. And pairs singing hymn tunes were a little *less* in tune when they heard each other (research vectors' notes). *That is tuning and not memory, but it is not nothing.*

**Signs in print, known to me before I wrote, so no forecast.** The *old way of singing* in British and American churches, where many could not read and books were dear: a leader gave out each line, and the people sang it slowly and drawn out, with many small differences between them. *Slow is what section 3 asks of those who take the note from their neighbours.*

**The strongest charge:** that it is Condorcet in church. It is. *What is ours:* custom as the tempter, which gives the line its place; the crossing; and that one singer, one chain and one congregation are the same law at different N.

## 9. What I read, and how much
**Condorcet's theorem:** the Stanford Encyclopedia's entry, in excerpt. **Lining out and the old way of singing:** an encyclopaedia and two essays, in excerpt.

**Constants from old songs:** none. **Facts about people used:** L6. That voices miss notes independently, in part, is assumed.
