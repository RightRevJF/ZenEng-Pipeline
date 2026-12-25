# ONE_PAGE.md — the anticipation system
25 Dec 2026 (draft toward the 26 Dec 18:00 ET deadline).

**Goal.** A mathematical framework by which we can know for certain, from the notes alone, that the music works; and an engine that writes great music by it.

---

## The system in ten lines

1. A song is a controlled trajectory that opens, sustains, and closes states of wanting.
2. Wanting is formalised as a vector of open anticipatory quantities: residual prediction error under causal conditionals, suspense (variance of next belief), option value of still-open destinations, information-gap intensity, signed savoring/dread, and present-bias tension.
3. Each quantity is computed from the notes alone via prefix-only updates; nothing looks ahead of the current event.
4. Instantaneous value is a weighted combination of the rates of change and the levels of those quantities, plus the value of information that moves the listener through decision-relevant uncertainty.
5. Terminal value rewards clean closure of the open set and penalises leftover unresolved wanting.
6. The total score J is the integral of instantaneous value plus terminal value.
7. Direction of time is native: every anticipatory term is defined with respect to a future that has not yet occurred and a past that has already updated the conditionals.
8. A loop or vamp collapses residual, option value, and information-gap intensity once learned; further exact repetition adds almost nothing and is charged by leftover store if it never closes anything new.
9. A scramble or reverse trajectory produces a different sequence of prefix-conditioned beliefs and therefore a different J.
10. Greatness is not identical with high J; it is high J achieved by a trajectory that creates large, well-timed, decision-relevant wanting and then resolves it in a way that aligns short-run and long-run selves.

---

## What it derives from the notes alone

- Causal prediction residuals and their tagged discharge (from the song’s own earlier windows only).
- Belief variance about still-open destinations (suspense).
- Dispersion among still-viable formal/harmonic landings (option value).
- Size of recognised, closable information gaps.
- Signed anticipatory intensity (savoring of desired arrivals vs dread of unresolved tension).
- Present-bias gap between long-run and short-run preferred stopping times.
- Expected value of the next event for provisional interpretive decisions.
- Peak and end snapshots of affective intensity.

All of the above are functions of the observed sequence of pitches, onsets, and local harmonic roots; no external corpus, no trained style model, no hand-labelled form is required for the quantities themselves.

---

## What it must still be told

- The relative weights among the anticipatory terms (or a principle that derives them).
- The precise definition of “destination” and “provisional action” (the discrete set over which beliefs and options are taken).
- The numerical constants that turn raw surprisal, variance, and gap size into comparable units.
- Whether peak-end enters the online score or only a retrospective summary.
- The threshold at which an option is considered exercised versus merely diminished.

---

## Every quantity on one made-up tune of eight lines

Tune T (key of C, 4/4). Eight two-bar lines:

1. C – G (open)
2. Am – F (open, new colour)
3. C – G (return, residual begins to fall)
4. Am – F (confirm alternative)
5. Dm – G (raise tension, dread up, option value high)
6. Em – Am (keep two destinations alive)
7. F – G (dominant preparation, suspense peak, information gap moderate)
8. C – C (close)

Rough hand values (ordinal, not yet calibrated):

- Residual store: rises lines 1–2, partial discharge on 3, re-accumulates 4–6, large discharge on 8.
- Suspense (belief variance): high through 6, peaks on 7, collapses on 8.
- Option value: two or three destinations alive until 7, exercised on 8.
- Information-gap intensity: moderate 2–7, closed on 8.
- Savoring/dread: mild savoring early, dread on 5–7, extinguished on 8.
- Present-bias gap: widens mid-phrase (short-run self wants earlier cadence), collapses on 8.
- EVI: highest on 5–7 where provisional interpretations are closest to tied.
- Peak: line 7; End: line 8 (both high).

Net: T produces a sustained, multi-dimensional wanting that is cleanly closed. A scrambled ordering of the same chords yields high residual but low tagged discharge, collapsed option value after the first few events, and near-zero EVI once beliefs are noise; J falls. A pure vamp on C–G yields early collapse of all anticipatory terms and a low terminal score.

---

## The one thing it most lacks

A derivation, from the notes alone, of the relative weights among the anticipatory terms — or a proof that a single underlying quantity generates all of them as projections. Without that, the system is a disciplined bag of related measures rather than one functional.

---

## On the writer’s question

Is this an understanding of music or a description of what songs do? It is the former only to the extent that the anticipatory quantities are not merely correlated with the experience of hearing a song but are constitutive of what it is to follow music in time. The claim is that a listener who cannot form causal predictions, cannot feel the variance of the next belief, cannot register the closing of an information gap, or cannot experience the difference between savoring and dread, is not merely missing ornaments on the experience; they are missing the experience. If that claim is true, then maximising the right functional of those quantities is not a description of successful songs but a characterisation of what success is. If the claim is false, then the whole apparatus is sophisticated bookkeeping. The mathematics cannot settle which; it can only make the claim precise enough that listening, and later engines, can test it.
