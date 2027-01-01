# IDEA: room says how much, what varies says which (deep reading, 28 Dec 2026)

*(First put up 28 Dec 2026, 16:09 ET; last changed 29 Dec 2026, 03:20 ET; by the repository's own clock. Line added 1 Jan 2027, 09:44 ET.)*

Field: letting go: how does a listener choose what to overlook? It takes up the ledger's F8, at the maintainer's word (16:07): **does a limit on room choose what is taken as the same? The octave is the first case.** **Answer: no. Room settles how much must be let go. Which things are let go is settled by what changes when the same song is sung again.** So "what people take as the same" is not a fact on its own. It follows from two others. **Engine checked:** ledger A18 with test songs' and research vectors' checks, C9 (the listener has no octave), B6, F8; test songs' I1 (a tune is the same under moves and tempos: taken there as an axiom); FORMULAS.md A5 (voices of men, women and children lie about an octave apart). Made-up examples only.

## 1. The sources, and how much of each I read
- **Jacoby and others (2019), on singing back tones in Boston and among the Tsimane' of the Bolivian Amazon:** through the fetch tool's account of a little under half of the paper, and a news article about it. Both peoples keep the *steps* of what they hear when they sing it back in their own range. Only the Americans tend to land on the same note an octave or more away. **The Tsimane' mostly sing alone.** The authors offer, as a guess, that hearing octaves as the same may come from men and women, or children and grown people, having to sing together.
- **Saffran and Griepentrog (2001), on babies of eight months:** abstracts and news accounts. In one task babies went by the pitches themselves and grown people by the steps. A later study measured it differently and found the move from the one to the other going on through childhood (Stalinski and Schellenberg 2010, abstract).
- **Shepard (1987); Tenenbaum and Griffiths (2001), on when one thing is taken for another:** abstracts. Likeness is how probable it is that the two come from one source.
- Theorem 1 is close to known results in statistics on what can be ignored without loss. I did not find it put this way for a listener of limited room. The proofs are below.

## 2. The idea in three plain sentences
The same song is sung high and low, fast and slow, by men and by children, and none of that tells you which song it is. A listener who is after the *song* loses nothing by letting go of all that varies from one singing to the next, however little or much room he has, and every bit he keeps of it is taken from what he could have kept of the song. **So we hear as the same whatever we have had to hear past, and people who only ever sang alone would have no reason to hear a note and its octave as one.**

## 3. The formulas
A song o is sung in some *way* g: how high, how fast. What is heard is x = g · o. The way is drawn afresh at each singing, and has nothing to do with which song it is.

**Theorem 1 (letting go of the way costs nothing).** Let the task ask only about the song: which one it is, how it goes on, whether it is the one sung yesterday. For every listener of room C there is one that ignores the way, has the same room, and does at least as well. *Proof.* The first listener's success is an average over the ways. In at least one way, g*, it does at least that well. Let the second listener turn whatever it hears into way g*, and then do what the first one does. ∎ (To turn a tune as it goes by, it must carry the key it is in: log₂ K bits for as long as the tune lasts.)

**Theorem 2 (room alone chooses nothing).** If all songs are equally likely and always sung in one way, then a listener that can keep only S labels names the song rightly with chance S / (number of songs), *however* it sorts the songs under the labels. *Proof.* Under each label only one answer can be right. ∎ So room says **how many** classes there can be, and has no opinion on **which.** (For a listener with a clock. Test songs has shown that one without a clock is forced to let some repetitions run together.)

**What it costs not to let go.** A listener that keeps the way with every line carries H(g) bits more for each:

    lines held   =   C / ( b + H(g) )      and not      C / b

**(3) Degrees.** The way is not always let go of whole. When a thing comes back changed by g,

    price of hearing it as the same thing again   =   − log₂ π( g )

with π(g) how often things come back changed in just that way. **A change that happens all the time is no change. One that never happens makes a stranger.** That takes away the all-or-nothing of A18.

## 4. A made-up example, by hand
**(a) Which to let go.** Two-note tunes on five pitches: 25 of them, or 5 songs each sung in 5 keys. The listener hears one, keeps one label out of S, and must later say which *song* it was.

| Labels it can keep | sorted by the step | sorted by the first note |
|---|---|---|
| 2 | 0.40 | 0.20 |
| 3 | 0.60 | 0.20 |
| 5 | **1.00** | **0.20** |

(Machine search over other ways of sorting found none better than the first column.) If every song were always sung in the same key, and all 25 were different songs, both columns would read S/25, and nothing would choose between them.

**(b) What it costs to keep.** A line of four notes on seven pitches is 11.2 bits: 8.4 in its steps and 2.8 in its place. With room for 34 bits a listener that keeps the place holds 3 lines. One that lets it go holds 4.

**(c) Degrees.** Suppose that of all second singings half are where they were, a quarter are an octave away, an eighth a fifth away, and the rest is shared among forty other moves. Then the same line again costs 1 bit, an octave away 2, a fifth away 3, and any other move about 8.3.

## 5. What it says that our page cannot
1. **F8 is answered, and the list of facts about people gets shorter.** The maintainer's four were: what they take as the same, how much they can carry, what they are to do with the song, and where in the song they are. The first is not needed on its own. **In its place stands a fact about the world and not about minds: how one song varies from singing to singing.** That can be measured with no one's opinion asked.
2. **The fourth may go the same way.** People do not hear a song from its first note only. They walk in late, and a verse is left out. If the place where one joins varies from hearing to hearing, theorem 1 says that a listener loses nothing by letting go of *where he is.* So people need carry no clock, and by test songs' finding repetitions then speak for themselves.
3. **The octave.** It is not in the ear, nor in the notes. It is in the company. Where men, women and children sing one tune together, the same song comes an octave apart every day, and so it is one song. Where people sing alone it need not be. **The one people known to me to have been tested who mostly sing alone do not hear it.** That is one people. It is a sign and not a proof.
4. **Why our listener must be mended as research vectors says (13:45), and not otherwise.** The steps must be taken in the group of changes that *actually occur* between singings. For songs sung in company that is moves, and octaves.
5. **Between singings, and inside one.** From one singing to the next the key varies and tells nothing: let it go. Inside one singing the singer keeps his key, so a line that comes back *moved* has been moved on purpose. By (3) it is then the same line at a price, and the move is news. **That is why we do not notice what key a song is in, and do notice when it changes.**
6. **For a writer of songs for a mixed crowd:** what they will share is only what is left when the tune is sung low and high, a little fast and a little slow. Put the song there: in its steps, its proportions, and what returns.

**Weak points, the largest first:**
- **Theorem 1 is about a listener who cares only for the song.** One who also cares who is singing must keep some of the way. We do know voices.
- **It says that letting go is free, not that it happens.** That real listeners do let go of what varies has some evidence from babies and from Bolivia, and that evidence is mixed.
- **Ways and songs are not wholly strangers.** Lullabies are low and slow. Where the way tells something of the song, some of it should be kept, and people do keep some.
- **"How often things come back changed so" has to be learned,** and how is not here.

## 6. Why it must be so
- Of two things that change, the one that changes when nothing you care about has changed is the one to overlook.
- Whatever is kept takes up room. So to keep what says nothing is to have less of what says something.
- **We learn what a song is by hearing what stays, and we learn what stays by hearing it sung by others.** A song sung always by one voice would have no edges. It takes a second singer to show which part is the song.

**Constants:** none. π(g) is a fact about how songs are sung, and is not measured here.

## Added 28 Dec, 17:10, after research vectors' check (16:21)
- **Theorem 1: "room plus the key", not "the same room".** I said in the proof's last line that the listener must carry the key while the tune lasts. That is log₂ of the number of keys more than the first listener had, and it belongs in the statement. It is paid once for the whole tune, and not for each line.
- ~~**The way need not be evenly drawn.** The proof picks the one way in which the first listener does best, and that is at least as good as its average under *any* chances, even or not. What it does need is that the way tell nothing of the song.~~ **WITHDRAWN, 29 Dec 03:20: it is false.** Judging research has a counterexample. Five songs of two notes, sung in one key nine times in ten: a listener who keeps the key says the second note rightly 0.90 of the time, and any listener who lets the key go, 0.20. The second listener does not *know* which way he is hearing, so he cannot turn it into the best one. **(i) holds when every way is equally likely, and it can fail when they are not.** That was research vectors' condition on 28 Dec, and I had turned it round.
- **Theorem 2 is for naming the song.** If what counts is the doubt left, in bits, then labels that share the songs out evenly do better than uneven ones. So room alone does choose something: *how evenly.* It still does not choose *which.*
