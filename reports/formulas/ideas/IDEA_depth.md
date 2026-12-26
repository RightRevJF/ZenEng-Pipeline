# IDEA_depth: what a quick listener misses and a patient one finds

Formulas window, 23 Dec 2026, under coord/ORDER_the_reading.md. Field: things that cannot be undone. This page adds one thing to the single system of IDEA_nothing_in_vain: the listener's *time*, where that page counted only its memory.

## 1. The source, and how much of it I read

- **Bennett, "Complexity in the Universe"** (IBM Research; pages 33 to 46 of a volume of the early 1990s). The whole of it, through the fetch tool's account. This is his plain-language statement of logical depth.
- **Bennett, "Logical depth and physical complexity" (1988):** not read. I have only its abstract, from a search result.
- **Moser, "A general notion of useful information" (2009); arXiv:0906.3186.** By the tool's account, in two sittings: the general way of defining depth as a gap between a weaker and a stronger observer, and the cases of depth for observers bounded in time and for finite-state observers (deep sequences exist even for those; the trivial and the random are shallow for them too; slow growth holds). The tool did not show me its sections on two further cases.

**What the science says.** How much it takes to describe a thing is no measure of its worth: a page of coin tosses takes the most describing of all and is worth nothing. Bennett's proposal is that the worth of an object lies in the work that plausibly went into it. An object is *deep* if every plausible way it could have come about is long: it carries inside itself the evidence of a long working-out. A row of zeros is shallow because a short quick rule makes it. A row of coin tosses is shallow because nothing made it. The digits of π look like coin tosses and are thought deep: a small rule, but a slow one. And depth obeys a law of its own, which he calls slow growth: **a deep thing cannot be made quickly from a shallow one. It can only be made slowly.** The second paper turns this into something that can be measured without the unmeasurable: take a weak observer and a strong observer and ask how much better the strong one does. The trivial is shallow because the weak one already gets everything. The random is shallow because the strong one gets nothing either. Depth is what lies between.

## 2. The idea, in three plain sentences

A listener hearing in real time can do only so much work on each note, so there is order in a song that it cannot use at first hearing: order that takes time to find. A song is deep when a patient listener is spared much that a quick one is not, and it is shallow in two opposite ways, when there is nothing to find and when what there is can be found at once. Depth cannot be made quickly, by a listener or by a writer, so no short rule turns out deep songs, a rule's songs are all alike underneath, and a great song has to be worked for.

## 3. The mathematical object

Two listeners hear the same song. Each is surprised at each note by some number of bits.

    the quick listener      can use only what is close at hand (the mix of notes; or one note back; or one bar back)
    the patient listener    has had all the time it wants, and uses whatever order there is

    depth     D = Σ over the song of  [ the quick listener's surprise − the patient listener's surprise ]

- **D is in bits:** the news a patient listener is spared and a quick one is not.
- **D is zero for a song with nothing in it,** because both are spared everything, **and zero for noise,** because neither is spared anything.
- **Between hearings a listener moves from quick toward patient, and cannot move back.** Call ηₙ the yield of IDEA_nothing_in_vain on the n-th hearing: the share of what the listener holds that foretells. A shallow song has its full yield at once or never. A deep song's yield climbs, hearing after hearing, and D is how far it has to climb.
- **Slow growth, for a writer:** the depth of what a writing process puts out is limited by the work the process does. A quick rule applied to a seed gives shallow songs however many seeds are tried.

## 4. A made-up example, worked by hand

Three tunes of sixteen notes on two notes, a and b.

- **Tune 1, nothing in it:** a a a a a a a a a a a a a a a a.
- **Tune 2, a coin:** sixteen tosses, as they fell.
- **Tune 3, a small slow rule:** a b b a b a a b b a a b a b b a. The rule: *each stretch is answered by itself turned over* (a for b, b for a). One note is answered by one, then those two by two, those four by four, those eight by eight.

**A quick listener that knows only the mix of notes.** Tune 1 is all a: no surprise, 0 bits. Tunes 2 and 3 are half a and half b: one bit a note, **16 bits each.** To this listener tune 3 is a coin.

**A slightly less quick listener that remembers one note back.** In tune 3, a is followed by b five times in seven, and b by a five times in eight. That saves a little: 0.86 and 0.95 bits a note where it was 1, **14.7 bits** in all. The order in tune 3 does not live at the distance of one note.

**The patient listener,** who has found the rule. After the first note everything is foretold: **1 bit,** for the whole tune, and still 1 bit if the tune ran on to thirty-two notes or sixty-four. For tune 2 the patient listener does no better than the quick one: 16 bits. For tune 1, 0.

| | Quick | Patient | Depth |
|---|---|---|---|
| Tune 1, nothing in it | 0 | 0 | **0** |
| Tune 2, a coin | 16 | 16 | **0** |
| Tune 3, the small slow rule | 16 (14.7 with one note back) | 1 | **15** |

**To the quick listener tunes 2 and 3 are the same tune. To the patient one, tunes 1 and 3 are nearly the same. Only by hearing with both is tune 3 seen for what it is.**

- **Why the rule is slow.** To foretell the sixteenth note by it, the listener must hold the first eight and turn them over, and before that the first four, and so on back. The work doubles each time. A listener with a fixed amount of work to give to each note falls behind, and catches up only with time, or on another hearing.
- **Why it cannot be undone.** Once the rule is found, tune 3 can never again be heard as a coin.

## 5. Why it must be so

**Because a listener is finite in time as well as in memory, and because of a law about making.**

- **In time.** Any listener that hears in real time has a bounded amount of work to give each moment. So for any sound at all there are two kinds of order: order that can be used as it passes, and order that can be used only after work. This divides sounds for every such listener, whatever the sound and whoever the listener.
- **The law about making.** That a deep thing cannot be got quickly out of a shallow one is proved for Bennett's depth (within the tolerances he states), and it holds whatever the maker is. A person writing by formula, or a machine writing by a quick rule from a seed, can vary the surface without end and cannot put in more depth than the work done.
- So this would hold for music no one has written. It says nothing about what the order should be. It says only that order which is found at once is spent at once, and that order worth returning to must have cost its maker time.

## 6. What it says that our present equations cannot say

- **Our present equations hear every song once, with one listener of fixed powers.** They have no second hearing. So they cannot tell a song that gives everything at once from a song that gives more each time, and by this idea that difference is most of what "great" means.
- **They count the listener's memory by the fade and nothing for its time.** The system of IDEA_nothing_in_vain charges for memory. This adds the other finite thing.
- **They say nothing about how a song must be written.** This does, and it bears on our own engine. The solver climbs toward a higher Q from a seed in seconds. By slow growth, whatever depth its songs have is bounded by that work, and songs made by a quick rule are alike underneath however they differ on top. That is the writer's own complaint about rules that serve once or twice before the songs sound like clones, and here it has a cause.
- **They cannot say why the trivial and the random are both worthless.** Q has to push against each separately, with effort on one side and returns on the other. Here they are the two ends of one scale, and worth is the distance from both.
- **They have no word for the moment a listener "gets" a song.** Here it is the crossing from quick to patient, and it happens once.
