# IDEA_the_turning: a living song goes round one way

Formulas window, 23 Dec 2026, under coord/ORDER_the_reading.md. Field: things that cannot be undone.

## 1. The source, and how much of it I read

- **Gnesotto, Mura, Gladrow and Broedersz, "Broken detailed balance and non-equilibrium dynamics in living systems: a review", *Reports on Progress in Physics* 81, 066601 (2018); arXiv:1710.03456.** Read through the fetch tool's account, in two sittings: the introduction, the method of probability flux analysis, the linear model and the two-bead model. (On 24 Dec I fetched the remainder and it is the reference list, so the whole text has been read this way.) Not line by line.
- **Battle and others, *Science* 2016** (the beating flagellum): known to me only through that review.
- **Roldán and Parrondo, "Estimating dissipation from single stationary trajectories", *Physical Review Letters* 105, 150607 (2010); arXiv:1004.2831.** The whole letter, by the tool's account.

**What the physics says.** A thing at rest still jiggles, but its jiggling is balanced: it passes from any state to any other exactly as often as back again. Film it, run the film backwards, and nobody can tell. A living thing breaks that balance, and the way to catch it doing so is beautifully simple. Take any two measurements of it (two bending shapes of a swimming cell's tail, say) and plot one against the other as time runs. Each measurement alone only wobbles up and down. **But the point in the plane goes round and round in one sense.** That net turning cannot happen in anything at rest. Its rate measures how hard the thing is being driven and how much it wastes in being alive. The simplest model is two beads joined by a spring, one of them shaken harder than the other: the hot bead moves first, the cold bead follows, and the pair turns in the plane at a rate set by the difference in their shaking. And even when a driven thing makes no net headway at all (a motor stalled against a load), the turning can still be read from the record of its motion.

## 2. The idea, in three plain sentences

A song has several voices running at once (where the tune stands, how unsettled the harmony is, how crowded the rhythm), and each alone only rises and falls, which looks much the same forwards and backwards. Plot two of them against each other and a song that is alive goes round one way: one voice moves first and the other answers, so that the song comes back by a different road than it went out by. A song's direction, and its drive, is this turning: how much ground the loop encloses in each bar, and which voice is leading.

## 3. The mathematical object

For two voices x(t) and y(t), each measured from its own average:

    the turning      𝒜  =  (1 / 2T) · Σₜ [ x(t)·y(t+1) − x(t+1)·y(t) ]

- **It is the area the pair sweeps out in the plane, with a sign, per unit of time.** One sense of rotation is positive, the other negative.
- **Play the song backwards and 𝒜 changes sign exactly.**
- **It is zero for any one voice alone,** zero when the two move together, and zero when they move with no regard for each other. It is not zero only when one leads.
- **Who leads.** 𝒜 is half the difference between "x now agrees with y a moment later" and "y now agrees with x a moment later". Positive means x leads.
- **For a listener that expects each voice to drift back toward its usual place, pulled also by the other voice,** the turning is the one part of that listener's expectations that is different forwards and backwards. In that listener's own units (each voice scaled to the same spread) it is a frequency: so many turns a minute.
- **With several voices there is one turning for each pair:** a small table that says who leads whom. The song's *drive* is the size of the whole table,

      𝒟 = √( Σ over pairs of 𝒜² )

  and its *character* is the table's pattern of signs.
- **The hot bead.** In the model of the two beads, the one that leads is the one shaken harder: the freer one. So the table also says which voice of a song is free and which is bound.

## 4. A made-up example, worked by hand

Two voices and a bar of four beats. The tune is low (0) or high (1). The harmony is settled (0) or unsettled (1).

**Song X.** Beat by beat, (tune, harmony): **(0,0) (0,1) (1,1) (1,0)**, and round again.
In words: the chord moves; a beat later the tune rises to meet it; the chord settles; a beat later the tune comes down.

**Song Y.** **(0,0) (1,0) (1,1) (0,1)**, and round again.
In words: the tune rises; a beat later the chord moves under it; the tune comes down; a beat later the chord settles. Y is X played backwards.

- **Each voice alone is the same in both songs:** two beats one way, two beats the other. Nothing heard in the tune by itself, or in the harmony by itself, tells X from Y.
- **Together:** in X the point runs round the unit square (0,0) → (0,1) → (1,1) → (1,0) → (0,0). The sum x·y′ − x′·y over the four steps is 0, −1, −1, 0: the area is −1 square a bar, 𝒜 = −¼ a beat. **The harmony leads.**
- In Y the same square is run the other way: +1 square a bar. **The tune leads.**

Two more songs with exactly as much movement in each voice:

- **Song Z, the voices together: (0,0) (1,1) (1,1) (0,0).** The point runs out along a diagonal and back along it. Area 0.
- **Song W, out by one road and back by the same: (0,0) (0,1) (1,1) (0,1).** The harmony leads on the way up and the tune leads on the way down. Area 0.

**X and Y are driven, in opposite senses. Z and W move just as much and are at rest.** Nothing that weighs each voice separately can see any difference among the four.

## 5. Why it must be so

**Because a listener that predicts must use every voice to predict every other, and that use runs one way in time.**

- If one voice carries news of where another will be, a listener who has heard the first is ready for the second: its surprise at the pair is less than its surprise at each added up. That saving exists only in the direction in which the news comes first.
- It can be shown (my correction of 23 Dec, checked by number) that a listener of two voices finds forwards and backwards alike **exactly when** neither voice carries such news of the other. So the turning is not one sign of direction among many. For a listener of this kind it is the whole of what two voices can add.
- And from physics: nothing in balance can carry anything anywhere. Whatever lifts, transports or signals has a net turning somewhere among its states. If a song is to take a listener from one state to another, and not merely jostle it, the listener's state must go round.
- This holds for any sound with two aspects and any listener that predicts. It uses nothing about music.

## 6. What it says that our present equations cannot say

- **Our present equations add the voices up.** The cost of a moment is the sum of each stream's square, and each stream's returns are paid on its own. Swap "harmony first" for "tune first" and not one number in them moves. Songs X, Y, Z and W, given equal heights, read alike. Here they are four different things.
- **They have no word for drive.** They measure how far a song goes and how well it comes back. This says a song can travel far and be dead (Z, W), or travel little and be alive.
- **It gives a direction inside a stretch, with no line told.** It is not an endpoint and not a sum of resemblances, and it turns over exactly when the song is reversed. It is the one opening the correction to my own theorem left: a listener of several voices together is not the same forwards and backwards when one voice leads.
- **It gives exact meanings to things musicians name and we cannot yet compute.** A note prepared by its chord and a note the chord catches up with are the two senses of rotation. A suspension is the tune staying behind while the harmony moves on. An anticipation is the tune arriving first.
- **It says a song has a temperament.** Which voice is the hot bead? A verse may be led by its tune and a chorus by its chords, and that change of sense would be felt as a change of gear, with nothing in our present account to show it.
- **It needs almost nothing told.** No key and no sections: two voices and a clock.
