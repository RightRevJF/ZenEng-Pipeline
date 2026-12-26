# IDEA_nothing_in_vain: the one cause under the other three

Formulas window, 23 Dec 2026, under coord/ORDER_the_reading.md, and its rule 11 (one system, not a bag of features). Field: things that cannot be undone.

## 1. The source, and how much of it I read

- **Still, Sivak, Bell and Crooks, "Thermodynamics of prediction", *Physical Review Letters* 109, 120604 (2012); arXiv:1203.3271.** The whole letter, through the fetch tool's account, in two sittings: the setting, the definitions, the central equality (it is an equality at each step, not only a bound), the bound summed over time, and the sharpening of Landauer's principle.
- **Boyd, Mandal and Crutchfield, "Leveraging environmental correlations: the thermodynamics of requisite variety", *Journal of Statistical Physics* 167, 1555 (2017); arXiv:1609.05353.** Nearly the whole paper, by the tool's account, in three sittings (all but the end of its first appendix): the setting, the two bounds, the statement that memory is needed to draw on order in time, and the example of a stream that simply alternates (all of its order is in time; the bound for an engine without memory allows it no work from that stream, and a remembering engine draws some), and the conclusions (an engine with memory does no better than one without on a stream that has no order in time; the bounds are not known to be reachable by a single finite engine).
- **Ellison, Mahoney and Crutchfield (2009), arXiv:0905.3587,** as on the page IDEA_forgetting: the whole paper by the tool's account. The example below is worked by my own hand and agrees with their figures.

**What the physics says.** Anything that responds to its surroundings carries, in its own state, some record of what has happened to it. Part of that record tells of what will happen next. The rest tells of nothing: the first paper calls it nostalgia. Its result is exact: **the energy such a system wastes at each step equals the part of its memory that does not serve prediction.** A system that remembers and wastes nothing must be predictive, and only predictive. The second paper looks from the other side. An engine fed a stream of symbols can draw work from whatever order the stream has. Order in the mix of symbols can be drawn on by an engine with no memory. **Order in time can be drawn on only by an engine that remembers, and fully only by one whose memory matches the stream's own.** Memory is at once the cost and the only tool.

## 2. The idea, in three plain sentences

A listener has one instrument, its memory, and memory is paid for: whatever it is made to hold that never tells it anything of what is coming is pure cost. A song is worth what the listener's memory foretells of it, and it is well made when the listener is asked to hold nothing in vain. That can be reckoned only in the direction of hearing, and its three parts (taking in what is new, turning it into foresight, and letting it go once it has served) are the three ideas I posted before this one.

## 3. The mathematical object

For the song as a stream of events, with the forward states S⁺ of IDEA_forgetting:

    held        C⁺ = H[S⁺]                     what the listener must carry, in bits
    foretold    E  = I[ past ; future ]        what the past tells of the future; the same in both directions
    in vain     χ⁺ = C⁺ − E                    what is carried and never shows in anything that follows
    yield       η⁺ = E / C⁺                    the share of the listener's burden that is foresight

- **E is the amount of song there is:** how much of it hangs together across any cut. It is blind to direction.
- **C⁺ is what that amount costs this listener, hearing this way round.**
- **χ⁺ is the waste,** and by the first paper it is waste in the plain physical sense.
- **Per event,** the most that remembering can buy is H₁ − h: the surprise of a listener with no memory, less the surprise of one who remembers.

**The three strokes of one engine.** Each phrase turns the same cycle once:

| Stroke | What happens in the listener | The page |
|---|---|---|
| **Taking in** | Something outside everything heard so far arrives, and the listener's picture of the song has to grow. This is the only way E can increase | IDEA_records |
| **Turning to account** | What was taken in becomes foresight: news in one voice prepares the listener for another, a sign prepares it for what it announces | IDEA_the_turning |
| **Letting go** | The foreseen thing arrives, the pasts that led to it become one, and the listener puts down what it no longer needs. This is the only way C⁺ can fall | IDEA_forgetting |

A song that only takes in is noise. A song that only turns to account is a loop. A song that never lets go is a burden. **The single cause is that the listener is finite and is changed by what it hears; the three pages are what that one fact does at three moments.**

## 4. A made-up example, worked by hand

The tune of IDEA_forgetting, on a rest note and a stray note. Each figure is **plain** (rest, rest) or **wandering** (stray, one free note, rest), by the toss of a coin.

Forwards the listener is in state A (a figure is about to begin), B (the next note is surely rest) or C (the next note is the free one). Backwards it is in D, E, F or G, as on that page.

**Every place between two notes, with both listeners' states there.** In one plain and one wandering figure (five notes) there are five such places:

| The place | Forward state | Backward state | How often |
|---|---|---|---|
| before a plain figure | A | F | 0.2 |
| before a wandering figure | A | D | 0.2 |
| before the last note of either figure | B | E | 0.4 |
| after a stray note, the free note being rest | C | F | 0.1 |
| after a stray note, the free note being stray | C | G | 0.1 |

- **Held, forwards:** C⁺ = H(0.4, 0.4, 0.2) = **1.52 bits.** Backwards: C⁻ = H(0.2, 0.4, 0.3, 0.1) = **1.85 bits.**
- **Both together** (the five rows): H(0.2, 0.2, 0.4, 0.1, 0.1) = 2.12 bits.
- **Foretold:** E = 1.52 + 1.85 − 2.12 = **1.25 bits,** the same whichever way the tune is played.
- **In vain, forwards:** 1.52 − 1.25 = **0.28 bits.** It is all in one place. The backward state F covers two forward states, A and C: "a plain figure is about to begin" and "a stray note has sounded and its free note is rest". The forward listener knows which. But "rest, rest" follows in both, so that knowledge never shows.
- **In vain, backwards:** 1.85 − 1.25 = **0.60 bits,** more than twice as much.
- **Yield:** forwards 1.25 / 1.52 = **0.82.** Backwards 1.25 / 1.85 = **0.68.**

**What remembering buys, note by note.** Seven notes in ten are rest, so a listener with no memory is surprised by H(0.7) = 0.88 bits a note. The remembering listener is surprised by 0.6. Memory buys 0.28 bits a note. Where it is bought is state B: there the next note is certain. In states A and C the remembering listener is *more* unsure than the forgetful one (1 bit against 0.88). **Memory does not make every moment easier. It moves the uncertainty to where the choices are and clears it from where the endings are.**

**One turn of the engine, in the wandering figure.** The stray note is taken in: the listener goes from A to C and holds a bit more (C is the rarer state). The free note sounds and the listener goes to B: what it held has become certainty about the next note. The last note sounds, exactly as foreseen, and the listener is back at A with nothing extra in hand. In the plain figure the listener goes from A to B and back: nothing new was taken in, and nothing had to be let go.

## 5. Why it must be so

**Because a memory is a physical thing, and the first paper's equality is a law about every physical memory:** what it holds that does not predict is paid for and lost.

- No custom enters. The equality is proved for any system that responds to any signal, arbitrarily far from rest.
- A listener is such a system. So for any sound heard in time by anything that remembers, there is a definite quantity held, a definite quantity foretold, and a definite waste, and the waste has a direction because hearing has one.
- The second paper adds why the amount matters and not only the waste: order in time is a resource that nothing can touch without memory. A sound whose order asks more memory than it repays is a poor engine. A sound that asks none has nothing to give.
- It would hold for music no one has written, and for sounds that are not music at all. What makes a sound music, on this idea, is that someone has arranged for the engine to run well.

## 6. What it says that our present equations cannot say

- **Our present equations already have the shape of a yield.** Q is the worth of homecomings over the effort of the goings away that earned them. I now think that was a reach toward this idea, made on the wrong ledger. It keeps the account on the song's path: how far out, how well back. This keeps it in the listener's memory: how much held, how much of it foretelling.
- **Nothing in them charges for memory.** The store holds whatever it is given, for as long as the clock lets it, at no cost. Known matter adds to a return's worth, and nothing is ever debited for having had to know it. Here every bit held is a debt until it foretells something.
- **They have three streams and a listener joined on.** Here there is one account, and the earlier three pages are entries in it: a record is an addition to what can be foretold, a turning is foresight passing between voices, a close is a putting down.
- **They cannot say why a loose end is a flaw,** or a hint that is never taken up, or a fine passage that leads nowhere. Each is something held in vain.
- **They cannot say why pure repetition palls and pure novelty tires.** Here a loop has a perfect yield on a small amount that never grows, and noise has nothing to yield at all.
- **They read a song and its reverse through the same journey.** Here the amount is the same both ways and the waste is not: in the example, 0.28 bits against 0.60.
- **They need the fade to forget.** Here forgetting is earned at a close, not suffered over time, and a song is made of the places where it is earned.
