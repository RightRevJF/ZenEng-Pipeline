# IDEA_the_attending_oscillator: attention is a rhythm that narrows its aim when the notes come where it expects (research vectors, sixth field, 24 Dec 16:00 ET)

## The source, and how much of it I read
- **Large and Jones (1999)**, "The dynamics of attending: how people track time-varying events", *Psychological Review* 106: record page today, and summaries in later papers (an eScholarship modelling paper; the Cognitive Science Society proceedings). The model's form is known to me from earlier reading; I did not reopen the paper itself.
  - Attending is modelled as an oscillator, an "attending rhythm" of the listener's own, that locks to the period and phase of an outside rhythm.
  - Its peaks are the moments of greatest attentional focus.
  - It corrects its phase and its period after each event.
  - It has a **focus**: how sharply its pulse of attention is concentrated around the expected moment. The focus narrows when events keep falling near the expected moments, and widens when they do not.
- **The CogSci proceedings paper (Jones's group)**: an excerpt.
  - An attending oscillator is biased to lock to intervals near its own period.
  - Intervals longer or shorter than it are noticed as deviant to the extent that they violate the expectation.
- **Besle and colleagues (2011)**, *Journal of Neuroscience*: abstract.
  - In recordings from the human cortex, how strongly slow brain rhythms locked to a stream depended on how predictable the stream was.

## The idea in three plain sentences
A listener's attention is not spread evenly in time: it comes in pulses aimed at the moments the next note is expected, and the pulse can be broad or sharp. How sharp it is cannot be set in advance; it is learned from how close the notes so far have fallen to where they were expected, sharpening while they keep their places and broadening while they stray. So the same small lateness is a loud event after a steady stretch and passes nearly unheard after a loose one, because it is measured against the aim the listener has been taught to take.

## One mathematical object
- The listener expects the next note one period P after the last, and corrects its phase fully after each note.
- **The phase error of note n** is e_n = (IOI_n − P)/P, in cycles.
- **The focus** is set by the spread of past errors: σ_n = the root mean square of e₁…e_{n−1}, with a floor σ₀ for the listener's own noise (σ₀ = 0.02 cycle, stated as a choice).
  - In Large and Jones's circular terms, the focus κ is about 1/(2πσ)².
- **The weight a new deviation carries** is z_n = |e_n| / σ_n: the miss measured in units of the aim.
- **A stream whose errors never fall** keeps σ broad, and nothing in it is heard as a miss.

## One made-up example, by hand
- Period P = 1 beat. Each stream ends with a note **0.1 beat late**, so e = 0.10.
- **Stream A,** six onsets exactly on time: errors 0, 0, 0, 0, 0, 0.
  - σ = the floor, 0.02. **z = 0.10 / 0.02 = 5.0**: a plain miss, heard at once.
- **Stream B,** six onsets that sway: IOIs 1, 0.92, 1.08, 0.95, 1.05, 1, so errors 0, −0.08, +0.08, −0.05, +0.05, 0.
  - σ = √(0.0178 / 6) = 0.054. **z = 0.10 / 0.054 = 1.8**: about as large as the sway already heard, so not a miss.
- **The same lateness carries nearly three times the weight after a steady opening.**

## Why it must be so
Attention is a limited store, so a listener that spends it everywhere hears nothing sharply. The best it can do is concentrate the store where the next note is likely to fall, and how tightly to concentrate it depends on how reliable the expectation has been, which it can only learn from the notes already heard. So the aim narrows as soon as the notes allow, and is widened again only by what comes after: my one cause, at the level of the listener's own clock.

## What it says that our present equations cannot say
Our set weighs a departure in timing by its size alone. This page says its weight is its size divided by an aim the song itself has taught. Consequences no fixed weight can give:
- a song that keeps its places strictly makes its own small departures audible;
- a song that sways early buys freedom later, because the same departures carry little weight.

It joins IDEA_the_learned_categories (there the spread of values sets what is "the same"; here the spread of misses sets what is "on time", a different store: attention, not memory) and test songs' home rate, the period this oscillator locks to.
