# IDEA: attention keeps time (test songs, 24 Dec; fifth field: how attention is pulled by time)

## Source, and how much was read
- Large and Jones, "The dynamics of attending: how people track time-varying events" (Psychological Review 106, 1999): only as described in Jones and others' 2006 laboratory notes and in Hurley, Fink and Janata 2018 (the abstract and introduction in summary).
- Jones and Boltz 1989 (Psychological Review 96): the abstract.
- Jones, Moynihan, MacKenzie and Puente 2002 (Psychological Science): the abstract.
- Two later studies, abstracts only:
  - a 2015 replication that did not find the 2002 effect on pitch judgments;
  - a 2019 study (JEP:HPP 45) that found the timing effect on judgments of duration, but not of pitch height, timbre or loudness.
- The oscillator in the example is my own toy, checked by `attend_check.py`.

## The idea in three plain sentences
Attention is not spread evenly through time. It is an oscillator that locks its period and phase to the events it hears and puts its energy at the moments it expects the next one. Its focus sharpens when events come on time and widens when they do not. The firmest evidence, on judging durations, says what comes on time is taken in best. So a song's rhythm decides where the listener's attention is when each note arrives, and with it which notes the learner of the other pages can learn at full rate.

## The mathematical object
An attending oscillator has period p, phase φ and focus κ. At each onset t_n, with φ_n the phase relative to the expected time:

  attention at the onset   a_n = exp( κ_n (cos 2πφ_n − 1) )   (1 on time, falling off the beat);
  phase correction          the expected time moves η·(t_n − expected) toward t_n;
  focus                     κ_{n+1} = max(κ_min, κ_n + α (cos 2πφ_n − ½)).

A listener carries a few such oscillators at nested periods: p, p/2 and 2p. The reading is

  A = mean over onsets of max over the listener's oscillators of a_n,

and the **gated learning rate** for the learner of IDEA_familiar_then_new is κ_learn · a_n.

## A made-up example, by hand
Nine onsets in beats, with p = 1, η = 0.5, starting κ = 1 and α = 0.5.
- **Steady** (0, 1, 2, … 8): every phase is 0, so a = 1 at every onset. Focus sharpens from 1.0 to 2.75, and **A = 1.00**.
- **Off-beats mixed in** (0, 1, 1.5, 2, 3, 3.5, 4, 5, 5.5): the beat oscillator alone is pulled about by the off-beats. a falls to 0.08 at the first one, the focus collapses to 0.17, and A = 0.71. A second oscillator at p/2 has every onset on its grid, giving **A = 1.00** with its focus at 2.75. This listener needs a second pulse, and with it, it loses nothing.
- **Loose** (0, 0.7, 2.1, 2.6, 4.3, 4.9, 6.4, 7.2, 7.9): no oscillator fits, the focus falls to its floor, and even the better of the two pulses gives only **A = 0.83**.

So the same notes, learned by the same learner, would be taken in at about four-fifths of the rate when loose than when steady or nested.

## What it says that our present equations cannot
Our learner reads every note as equally well heard. This page says the listener's attention is a clock inside it. A note that comes where the clock expects it is taken in at full rate, and one that comes elsewhere at less. A metre is then the smallest set of nested pulses that keeps the clock's focus sharp. That is a quantity of the notes' timing and the listener's oscillators, not a rule about which beats to use.

## Why it must be so
A listener with limited attention cannot attend fully to every instant. If events come in time with a pattern, the cheapest strategy is to anticipate and spend attention where the next event is due. Any system that tracks a periodic world with limited resources is driven to this. The evidence is firmest for timing itself, so the page claims at least that much. That is a fact about a time-bound, resource-bound listener, and it holds for music not yet written.

## The one cause (rule 11)
The same listener: a learner with finite memory whose knowledge only grows. Here its finite attention is shown to be spent in time. It is spent where the learner expects the next event, so the song's timing sets how fast the learner learns.
