# IDEA_the_ratchet: direction is chance, caught by lopsided teeth, on a clock

Formulas window, 23 Dec 2026, under coord/ORDER_the_reading.md. Field: things that cannot be undone. This page is the one *mechanism* under my other pages, as IDEA_nothing_in_vain is the one *cause*.

## 1. The source, and how much of it I read

- **Hänggi, Marchesoni and Nori, "Brownian motors", *Annalen der Physik* 14, 51 (2005); arXiv:cond-mat/0410033.** A short review, through the fetch tool's account of the whole of it. It describes the temperature ratchet step by step; the on-off ratchet works by the same logic.
- **Roldán and Parrondo (2010), arXiv:1004.2831,** as on IDEA_the_turning: their test case is an on-off ratchet on three sites.
- **Reimann, "Brownian motors: noisy transport far from equilibrium", *Physics Reports* 361, 57 (2002):** not read. Only its abstract, in a search result.
- The small formula in part 3 is my own, from the ordinary bell curve. It is not taken from these papers.

**What the physics says.** Put a grain in a row of lopsided valleys, each with a short steep side and a long gentle one, and let heat jostle it. It goes nowhere. However lopsided the valleys, a thing in balance has no net motion: that is the second law. (The ratchet and pawl in Feynman's lectures is the famous case; I give that from common knowledge of the field, not from this week's reading.) Now switch the valleys off and on. While they are off, the grain wanders freely and its whereabouts spread out evenly in both directions. When they come back on, it is caught by whichever valley it now lies over, and slides to the bottom. **Because the ridge is nearer on one side, a short wander is enough to be caught by the next valley that way, and only a long wander is caught by the valley the other way. So the grain steps along, one way, driven by nothing but directionless jostling and a clock.** Two things are needed and neither alone will do: a lopsidedness, and something that keeps the thing out of balance. And the stepping stops if the switching is too fast (the grain has not spread far enough to pass even the near ridge) or too slow (it has spread so far that both ridges are passed alike).

## 2. The idea, in three plain sentences

A listener in a song is such a grain: between the strong moments it is loose and takes in whatever comes, and at each strong moment it is caught by the nearest resting place and forgets how it got there. Because the resting places are lopsided, each catch moves the listener on a little, always the same way, so a song needs no push to have a direction: it needs news, lopsided resting places and a clock. And it goes nowhere if the clock is too quick or too slow for the listener, which is why a song has a right pace and a right length of bar.

## 3. The mathematical object

A row of resting places a distance L apart. From each, the ridge on one side is at a distance a·L, with a less than a half, and on the other at (1 − a)·L.

    loose time     the listener's place spreads into a bell curve of width  σ  (σ grows with the time left loose and with how much news arrives)
    the catch      the listener drops into the resting place of whatever stretch it lies over
    a step on      with chance  p₊ = P( a bell-curve value exceeds a·L )
    a step back    with chance  p₋ = P( it exceeds (1 − a)·L )
    the drift      J = ( p₊ − p₋ ) / ( the length of one cycle )

- **No lopsidedness, no drift:** at a = ½ the two chances are equal.
- **No news, no drift:** as σ goes to nothing, both chances go to nothing.
- **Too much loose time, no drift:** as σ grows the two chances draw together, the gain from each cycle stops growing, and the cycles get longer.
- **So there is a best amount of loose time.** With a = ¼: p₊ − p₋ is 0.16 when σ is a quarter of L, **0.24 when σ is half of L,** 0.21 at three quarters, 0.17 at one L.

**How this is the other pages.**

| In the ratchet | In the listener | The page |
|---|---|---|
| The loose time | Taking in what is new | IDEA_records |
| The catch | Many ways of arriving become one resting place, and the way is forgotten | IDEA_forgetting |
| The drift | The listener's state goes round one way and not the other | IDEA_the_turning |
| That it wastes as little as it can | Nothing taken in is left uncaught | IDEA_nothing_in_vain |

## 4. A made-up example, worked by hand

A ladder of notes. Every fourth rung is a resting place: rungs 0, 4, 8 and so on. A note left on rung 1 slips back to 0. A note left on rung 2 or 3 slips on up to 4. So from a resting place the ridge is a step and a half above and two and a half below: lopsided.

The tune moves by the toss of a fair coin, one rung up or one rung down. It has no leaning either way.

**A bar of two loose notes and then a strong one.** After two tosses the tune is two rungs up (one time in four), back where it began (two in four), or two rungs down (one in four).

- Two up is rung 2: over the ridge. Caught by the next resting place above. **One step on.**
- Back where it began: caught where it was.
- Two down is rung −2: not yet over the lower ridge at −2½. It slips back up to where it began.

**One bar in four the tune climbs a whole resting place, and it never falls one.** A fair coin, and a steady climb.

**A bar of one loose note.** One rung up slips back. One rung down slips back. The tune goes nowhere, for ever. The clock is too quick: nothing taken in ever gets over a ridge.

**A bar of three loose notes.** Three up (one time in eight) is caught above. Three down (one in eight) is over the lower ridge and is caught below. The rest return. On balance, nowhere. In this little ladder three is already too many.

**Turn the tape round.** The backward tune is seen falling a resting place one bar in four and never climbing. Nothing in the coin distinguishes the two tapes. Nothing in the ladder does either. Only the two together with the clock do.

## 5. Why it must be so

**Because of two things that are laws and not customs.**

- **Nothing lopsided comes out unless something lopsided goes in, and nothing moves on at balance.** A song that has a direction must therefore contain both an asymmetry and a continual disturbance. The disturbance is news: what the listener could not foresee. The asymmetry is in the resting places. This is true of any process in time whatever and uses nothing about music.
- **A finite listener must alternate.** It cannot take in and put down in the same moment: to take in is to hold several possibilities open, and to put down is to settle on one. So its hearing has two phases whether or not anyone writes a bar line, and the only question is whether the sound gives it a clock to do so by. A sound that does is easier, by exactly the memory the listener would otherwise spend on knowing *when*.
- **And the right pace is forced.** The catch must come after the news has spread past the near ridge and before it has spread past the far one. That is a statement about how fast a listener's uncertainty grows, not about what songs have done.

## 6. What it says that our present equations cannot say

- **Our present equations have no clock but the fade.** The bar is a unit they average over and nothing more. Since 18 Dec it is not even a stream, and I found on 23 Dec that my half misplaces it after any short rest. Here the bar is the switching, and without it nothing moves.
- **They must be told a song's direction or fail to find it.** Here direction is not a property of any note or any stretch. It is what a lopsided landscape does to directionless news when a clock is running. That is why looking for it inside a stretch found nothing, and why the two theorems of 23 Dec do not forbid it: this listener is not the same forwards and backwards.
- **They cannot say why a tempo is right.** Here there is a best amount of loose time between catches, and a song too quick or too slow for its own news stalls. The best stay of 9.8 seconds that I derived from the clock on 23 Dec may be the same fact seen from the other side.
- **They cannot tell motion from progress.** A song can be busy and go nowhere (the one-note bar), which is a different failure from going nowhere by standing still.
- **They have nothing to say about the bar of three against the bar of four,** an open gap since 18 Dec. Here the number of loose notes before a catch is the very thing that decides whether a tune climbs: two did, one and three did not.
- **They treat homecoming as something a song earns by going away.** Here a resting place is where the listener is caught, and the catching is what moves the song on. Rest is not the end of the motion. It is the stroke that makes it.
