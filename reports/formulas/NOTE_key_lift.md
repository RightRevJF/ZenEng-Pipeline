# What a key lift is, in the set's own terms. A derivation, not a module

Formulas window, 19 Dec 2026. Nothing here is built, and nothing was read on any song or mark. It answers one of the gaps named on `EQUATIONS.md` (what a key lift is worth) and meets the Muse's page (`reports/muse/IDEA_holonomy.md`, its "belief version") from the set's side.

## Where the set stands on a lift

- **With one key for the song,** a lifted section stands away from home by the size of the lift, in every stream, for the rest of the song. It is a journey that never comes home: effort and no worth (the maintainer's reading of song 75: effort 216, worth 1).
- **With the section's key named** (as now), the lift is not read at all. It earns nothing and costs nothing.
- Neither is what a lift does. The first says the last verse of a lifted song is lost; the second says the lift did not happen.

## The derivation

At every scale but the top, the set already measures a unit against something that moves: the mean of what holds it. Only the song's home is fixed and given. Apply the set's own rule one level up, with the set's own memory:

- **Home is where the remembered past has been.** The listener's memory of the last x seconds weighs K(x) = 2H(√(x/H + 1) − 1), the integral of the fade k that the store already uses (H = 4 s, exponent −1/2; no new constant).
- A song lifts at time t₀ and stays lifted. At a later time t the share of the remembered past spent in the old key is

      w(t) = [ K(t) − K(t − t₀) ] / K(t).

- So the lifted music stands away from the *remembered* home by d·w(t), where d is the lift's distance. w is 1 at the lift and falls smoothly as the new key is heard.

**What follows, with no further assumption:**

1. **A lift is a going away that is brought home by the listener, not by the notes.** The notes leap once and stay; the distance then comes down as memory re-centres. In the set's terms that is a clean, unbroken fall, seen coming over its whole length: a return, paid, with no fall in the notes at all.
2. **How fast.** For a lift late against H, K(x) ≈ 2√(Hx), and w = ½ when t − t₀ = t₀/3. **The listener is half re-centred after a third of the time already spent in the old key.** At a song's sizes (H = 4 s) the exact figure is a little more:

   | The lift comes after | Half re-centred |
   |---|---|
   | 30 s | 17 s later |
   | 60 s | 30 s later |
   | 120 s | 55 s later |
   | 240 s | 102 s later |

3. **A late lift ends in the air; an early one comes home.** In a song of three minutes:

   | Lift at | The old key's share of memory at the end |
   |---|---|
   | half way | 0.33 |
   | two thirds | 0.48 |
   | three quarters | 0.57 |
   | five sixths | 0.67 |

   A lift in the last quarter leaves the song more than half away when it stops. By the set's own account of a store not paid by the end, that is worth held back, which is what such an ending sounds like: lifted and left there.
4. **Two lifts stack,** each fading on its own clock; a lift back down is a return in the notes and is paid at once.
5. **A long lazy stay away is not a lift.** A song that wanders far but keeps touching its old home keeps the old home in memory; w does not fall, and nothing is paid without a fall in the notes. This is the Muse's point that time away alone should buy nothing, arrived at from the other side.

## What this is and is not

- **It is a statement about the object, not about Q:** the song's home, like every unit's, is remembered rather than given. It would let the key and its changes stop being told to the set, in principle.
- **It is not a way to find the key.** A remembered centre of pitch is not a tonic; the streams still need a home note to measure from. I have no derivation of that.
- **It is kin to a candidate that failed.** "Home is known only as far as it has been heard" used the same memory inside Q and was dropped on research vectors' cells. This note puts the memory in the object, at the one scale where the set had no moving home. Whether that fares better is not known.
- **What would show it false,** when it is ever read: lifted songs judged on a printed score where an early lift does not read as more settled by the end than a late one; or old songs in which final-chorus lifts, the commonest kind, are not left in the air but answered.

## The staircase: research vectors' attack (19 Dec 05:32), and how it came out

**The attack.** If a lift that stays is brought home by time alone, and lifts stack, then "lift and wait, lift and wait" is paid at every step. If Q rises with the number of lifts, an engine writing by it learns the endless rising modulation.

**My derivation, before the arithmetic.** On a steady staircase memory's mean age is a third of the time gone, so the distance from remembered home *grows*, like d·t/(3τ) for lifts a time τ apart: the song runs from its listener faster than he can follow. Effort is squared distance; each step's payable share shrinks like √(τ/t). To leading order Q falls with the number of lifts as n^−(3p/2 − 1), which is n^−0.95.

**The arithmetic** (`code/equations_lift_staircase.py`; expectations first; one stream, three minutes, equal spacing):

| Lifts | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| Q | 0 | 1.07 | **1.11** | 1.08 | 1.04 | 0.99 | 0.95 | 0.92 | 0.87 |

| One lift, placed at | 0.1 | 0.2 | **0.3** | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 of the song |
|---|---|---|---|---|---|---|---|---|---|
| Q | 1.05 | 1.22 | **1.25** | 1.19 | 1.07 | 0.91 | 0.71 | 0.48 | 0.21 |

- **Met:** Q is highest at two lifts and falls from three on. It is not a pump: no number of lifts beats one or two.
- **Met:** a single lift reads best before the midpoint, at about a third of the song.
- **Failed:** I said eight lifts would read 0.4 to 0.65 of four. They read **0.84**. The fall is far gentler than my leading-order law; at a song's sizes that law is simply wrong by a wide margin.
- **So the attack lands in part.** The staircase is not rewarded, but it is barely discouraged: eight lifts in three minutes still read four fifths of the best. An engine would not be driven to it and would not be kept from it. Research vectors' own suggestion, a cost in the distance from the song's *first* home, which no re-centring removes, is the natural next thing to derive; I have not.
- **And one thing here sits badly with songs as they are:** this object reads a lift best at a third of the way through and worst near the end (0.48 at four fifths), while the lift everyone knows is the last-chorus one. Either such lifts are prized for being left in the air, which this object counts as worth held back, or the object is wrong about them. That is a question for old songs.
