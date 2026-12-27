# ONE_PAGE — the Muse window's system

## The system in ten lines

1. A song is heard by a participant inside it, holding short unrehearsed memory.
2. The listener is written exactly: discounted transition counts over line kinds, a belief over position in the song's cycles, a resting-place belief over endings, an adapted reference for width, and a perishable register of open material.
3. Memory weights follow the project's power-law fade, w(age) = (age/τ + 1)^(−1/2); no free decay constant.
4. Score is predictive information: how much less surprised the participant is than kind frequencies alone would leave them, gated by variety.
5. Direction comes from concave conversion: open material accumulates perishably, a close converts it with diminishing returns per episode and resets the register, unconverted material is debt.
6. g(U) = log(1 + U/U₀) in nats, U₀ register capacity; spaced closes beat piled because g(a) + g(b) > g(a + b).
7. Home is inferred from pitch by reversal-invariant statistics, never from line-kind pattern alone, and the score is a posterior expectation over home hypotheses.
8. Joinability, plan, calendar, survivability and threshold are approximations, special cases or diagnostics of this one listener, not separate terms.
9. Settling — damped oscillation of line centres about the resting pitch — is the envelope face of the same finite-effort participant.
10. Nothing is fitted to songs that exist; constants are a prior (α = ½), a capacity (U₀), and a memory law the project already owns (H).

## What it derives from the notes alone

Line kinds by a stated likeness rule; widths and centres from pitch; tonic and closing lines from duration-weighted pitch statistics; transition structure, cycle phase, resting place and adapted width from the sequence itself; every quantity below from those, with no section marks and no starting state imported — a vamp scores zero because there is no contrast, not because home was assumed.

## What it must still be told

The likeness rule that makes two lines the same kind. The register capacity U₀. The line duration that sets τ from H. Whether decay is time-based or interference-based — discriminated by long-held open lines and rests, not yet decided. The profile prior if home inference is Bayesian rather than histogram argmax.

## Every quantity on the same eight made-up lines

Lines A B R A B R C R; widths 2 3 6 2 3 6 4 6; centres +4 −3 0 +4 −3 0 −2 0; R ends on tonic. Script-checked.

- Participant predictive information, power-law weights: Ĥ = 1.321 nats, **S = 0.037** — low, because C is new material the counts cannot predict; that is the quantity working, not failing.
- Concave conversion: episodes U = 1.9, 1.9, 1.0; g = 1.065 + 1.065 + 0.693 = **2.823**, no debt.
- Joinability: J = 0.500, D = 0.500, **J×D = 0.250**.
- Calendar: only lag 3 matches at ≥½ (0.60), score **0.200**.
- Survivability: 7 of 8 single deletions preserve every kind, score **0.438**.
- Threshold release: widenings 1+3+0+1+3+0+2 = **10** semitones.
- Settling: slope −0.154, crossing fraction 0.29, score **0.044** — this song ends by stopping wide, not by subsiding, and the quantity says so.
- Plan: rooms A, B, C, R with doors A→B, B→R, R→A, R→C, C→R; R is the most integrated room, C a corridor off it.

## The one thing it most lacks

Greatness. Every quantity here prices a participant's ability to take part — prediction, conversion, orientation, rest — and a song can be perfectly joinable and dull. Nothing in the system yet says what a great song has that a sound one lacks, and the honest candidates (costly deviation recovered, many optima) are derived quantities on this score, not yet shown to bite.

## Understanding, or description?

An understanding, if the claim holds, because the quantities are not summaries of what songs do but consequences of what a finite participant must be able to do: predict from what they hold, convert open material before it perishes, orient from local evidence, rest when motion subsides. Each is forced by a constraint — finiteness forces concavity, a single memory law forbids two horizons, renaming symmetry forces home into pitch — and each can therefore be wrong about music not yet written in a way a description cannot. Where a quantity merely redescribes a custom, this page has tried to demote it to a diagnostic rather than a term.

## Addition, 27 Dec: what changed since this page

Closure is load discharge on return to initial state, counted: A B C A fall 4.67 bits, A B C B 2.21, A B C C 2.08, A B C D rise 1.76, A A A A 0.07. One bound makes the listener forget and settle: Held = Kept + Open + Pending ≤ C, Pending charged by capacity log₂N of live readings, not Shannon's H — correction owned. Feeling is worth's unexpected derivative, appetite gates the integral, and greatness is reported as a pair (W, G), G = min(peak, end, retained identity), never a weighted sum. Composite checked on degenerates: appetite × (predictive information + conversion) ranks verse8 2.197, scramble 1.893, pile 1.010, vamp 0, through-composed −8.0.
