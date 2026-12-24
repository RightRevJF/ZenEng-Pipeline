# IDEA_forgetting: a song is a machine that is small forwards and large backwards

Formulas window, 23 Dec 2026, under coord/ORDER_the_reading.md. Field: things that cannot be undone.

## 1. The source, and how much of it I read

- **Crutchfield, Ellison and Mahoney, "Time's barbed arrow: irreversibility, crypticity, and stored information", *Physical Review Letters* 103, 094101 (2009); arXiv:0902.1209.** The whole letter, through the fetch tool's account.
- **Ellison, Mahoney and Crutchfield, "Prediction, retrodiction, and the amount of information stored in the present", *Journal of Statistical Physics* 136, 1005 (2009); arXiv:0905.3587.** The whole paper, by the tool's account. I then worked its main example through by hand (part 4) and my figures agree with theirs.
- **Landauer (1961) and Bennett (1982) on the cost of erasing:** not read this week. What I say of them is common knowledge of the field.

**What the science says.** To predict any stream of events as well as it can be predicted, you do not need the whole past. You need only to know which *kind* of past you are in, where two pasts are of one kind if they promise the same future. The kinds are the states of the smallest machine that can follow the stream, and the memory that machine needs is a definite number of bits. Now run the stream backwards and build the smallest machine for that. **The surprise in each new event is the same in both directions. The information the past shares with the future is the same in both directions. But the two machines can be of different sizes.** The authors call the difference causal irreversibility. It is an arrow that belongs to the stream itself: the direction in which it is cheaper to follow. The cause is plain once seen. Forwards, two pasts that lead to the same future can be merged and their difference forgotten. Backwards those two pasts are two different futures and must be kept apart. And from the physics of computing: merging two states into one is the single step in any computation that cannot be undone, and the only one that must be paid for.

## 2. The idea, in three plain sentences

Listening is the running of a small machine that keeps just enough of what has passed to know what may come, and a song is made so that this machine can stay small: many different approaches lead into the same place, and once there the listener may forget which way it came. Played backwards, the very same notes need a bigger machine, because signs now come after the things they announce and the listener must carry what it cannot yet explain. A song's direction is the direction in which it is cheaper to follow, its closes are the places where the most can be forgotten at once, and its craft can be counted in the bits of memory it spares the listener.

## 3. The mathematical object

Write the song as a string of events (a note with its chord, or coarser). From the song's own statistics:

    forward states   S⁺ : classes of pasts that are followed in the same way
    backward states  S⁻ : classes of futures that are preceded in the same way

    C⁺ = H[S⁺]     the bits a listener must hold to follow the song forwards
    C⁻ = H[S⁻]     the bits needed to follow it backwards
    Ξ  = C⁺ − C⁻   the song's own arrow, in bits (negative: cheaper forwards)

- **The surprise per event is the same both ways.** So Ξ is not about how predictable the song is. It is about how much must be remembered to predict it.
- **The forgetting at each event.** As the machine steps from one state to the next, it merges pasts. Count the bits merged away at event t:

      f(t) = (what had to be held just before t) − (how much of that is still needed just after)

  A close is a peak of f: a moment at which every way of arriving has become the same state.
- **A found thing, not a told one.** The states are classes of contexts that continue alike. That is what a musician means by saying two chords have the same *function*. So the forward machine of a body of harmony is its grammar, worked out from the notes, and the state into which the most pasts merge is its resting place, found and not given.

## 4. A made-up example, worked by hand

A tune made of small figures, on two notes: the **rest** note and a **stray** note. Each figure is one of two kinds, chosen by the toss of a coin:

- **plain:** rest, rest;
- **wandering:** stray, then one free note (rest or stray, by another toss), then rest.

So the tune runs, for instance: rest rest | stray stray rest | rest rest | stray rest rest | …

**Forwards.** The listener needs to know only three things: (A) a figure is about to begin; (B) the next note is surely rest; (C) the next note is the free one. A stray note at the start of a figure is the *sign* that a free note follows.

- From A: half the time to B (after a rest), half to C (after a stray). From C always to B. From B always to A.
- In a long run the listener is in A, B, C for shares 0.4, 0.4, 0.2 of the time.
- **C⁺ = 0.4·log₂(2.5) + 0.4·log₂(2.5) + 0.2·log₂5 = 1.52 bits.**

**Backwards.** Every figure now reads: rest, rest (plain); or rest, free note, stray (wandering). The sign comes *last*. Having heard "rest, rest", the listener cannot tell whether a plain figure has just ended or a wandering one is under way with its stray note still owed. It needs four states: (D) a figure is about to begin; (E) one rest heard; (F) "rest, rest" heard, and it is two to one that the figure is over; (G) "rest, stray" heard, and a stray is surely owed.

- From D always to E. From E: three quarters to F, one quarter to G. From F: one third back to D, two thirds on to E. From G always to D.
- Shares of the time: D 0.2, E 0.4, F 0.3, G 0.1.
- **C⁻ = 0.2·log₂5 + 0.4·log₂(2.5) + 0.3·log₂(3.33) + 0.1·log₂10 = 1.85 bits.**

**Ξ = 1.52 − 1.85 = −0.32 bits.** The surprise per note is 0.6 bits in both directions: one and a half tosses to every two and a half notes. **The same notes, as unpredictable one way as the other, and a third of a bit cheaper to follow forwards,** for one reason only: forwards the sign comes before the freedom it announces.

**The forgetting.** Forwards, both kinds of figure run into the same state B one note before they end. From the moment the ending is sure, the listener has already put down which kind of figure it was: the bit that told plain from wandering is dropped there. The note that follows is the only note in the tune that is never a surprise. So the machine has found each figure's last note, and the place just before it where the forgetting is done, without being told where figures end.

## 5. Why it must be so

**Because a listener is finite and hears in one direction.**

- It cannot hold the whole past, so it must sort pasts into kinds. That is not a choice; it is the only way a bounded thing can predict at all.
- The kinds that serve are the ones that promise the same future. Their size in bits is fixed by the sound, not by taste or training.
- So a sound made to be followed by a bounded listener has to be small on the forward side. Nothing requires it to be small on the other.
- **The order of sign and thing signified is forced.** A hint that arrives after what it concerns cannot lighten anything. It can only add to what must be carried until it comes.
- The same holds for speech and for stories, and that is not the reason: the reason is the listener's finiteness, which would hold for music no one has written.

## 6. What it says that our present equations cannot say

- **Our present equations never forget on purpose.** They keep the whole past and let it grow faint with age. Nothing in them says "these two pasts are now the same". This idea makes forgetting the act that listening consists of, and puts a song's direction there.
- **They compare the present with the past by resemblance.** This compares pasts by what they *promise*. Two passages that sound nothing alike can be one state, and two that sound alike can be two.
- **They must be told where lines and sections end, and where home is.** Here a close is a peak of forgetting and the resting place is the state the most pasts run into. Both are found from the notes. That bears directly on the standing finding that in our set form is told, not found.
- **They cannot tell a song from its reverse by anything inside a stretch.** Ξ is not an endpoint and not a sum over pairs, and the example's arrow lives wholly inside its figures.
- **They have no account of why signs precede what they signify:** why the chord that announces a close comes before the close, why a pickup comes before its downbeat. Here that order is the whole economy of the thing.
- **They cannot say what harmonic function is.** Here it is a forward state, and the reason there is a grammar of harmony forwards and none backwards is that the backward machine does not merge.
- **They price a song by its journey. This prices it by what it lets the listener put down.** A measure of craft in bits spared, from the notes alone.
