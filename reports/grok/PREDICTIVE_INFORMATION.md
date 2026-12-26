# PREDICTIVE_INFORMATION.md — the common state under finite memory
26 Dec 2026.

**Goal.** A mathematical framework by which we can know for certain, from the notes alone, that the music works; and an engine that writes great music by it.

By the writer’s word and the maintainer’s assignment: predictive information (Bialek, Nemenman & Tishby, “Predictability, Complexity, and Learning”) as the mathematics that can sit under the three listeners’ quantities (learned, foretold, held), with a fixed memory limit, on a made-up tune of eight lines; whether one of the three is already computing it; and what Γ needs from that one state.

---

## 1. The object

For a stream x, the predictive information over a past window of length T and a future window of length T′ is the mutual information

I_pred(T, T′) = I(x_past ; x_future) = S(T) + S(T′) − S(T + T′)

where S is entropy. It is the subextensive part of the entropy: the part that is not proportional to the length of the observation. In the limit T′ → ∞ one writes I_pred(T). With a listener whose memory is capped at M events, we replace the unbounded past by a window of length at most M:

I_pred^(M)(t) = I(x_{t−M : t} ; x_{t : t+T′})

This is still a property of the stream alone; no listener parameters beyond the single integer M enter the definition.

Three asymptotic regimes are known: I_pred stays finite (short-range correlation), grows as log T (finite-parameter model being learned), or grows as a power of T (non-parametric complexity). A song that is still teaching in its second half is expected to sit in the logarithmic or slow-power regime for longer than a loop that exhausts its model early.

---

## 2. The three quantities under finite memory

Map the shared picture’s three accounts onto predictive information with memory M.

**Learned.**  
What has been extracted from the past that is useful for the future. In information terms this is exactly the mutual information between the memory-limited past and the future:

Learned(t) ≡ I_pred^(M)(t)

It rises when the recent past carries new predictive structure and saturates when the model within the memory window is complete.

**Foretold.**  
What the listener can now expect. Given the current memory state, the conditional entropy of the immediate future is S(x_{t:t+k} | x_{t−M:t}). The reduction in that entropy relative to the unconditional entropy is the information already “foretold”:

Foretold(t) ≡ S(x_{t:t+k}) − S(x_{t:t+k} | x_{t−M:t}) = I(x_{t−M:t} ; x_{t:t+k})

which is again a slice of predictive information. High Foretold means the next few events are already constrained by what is held.

**Held.**  
What is still being carried that has not yet paid off. This is the part of the predictive information that has been accumulated but not yet realised in a reduction of future uncertainty — the residual mutual information that will only become Foretold when the relevant future arrives. Operationally:

Held(t) ≡ I_pred^(M)(t) − Foretold(t; short horizon)

When a predicted event arrives and matches, Held is discharged into realised prediction; when the future diverges, Held is charged as unresolved. This matches the anticipatory “store” that earlier residual and option-value constructions were trying to capture, now stated purely as information.

Under a hard memory limit M, all three quantities are bounded by functions of M and of the alphabet size; nothing can grow without bound inside a fixed window. A loop that fits inside M exhausts Learned quickly, drives Foretold high and Held near zero, and then contributes almost nothing further. A tune that keeps introducing predictive structure at a scale comparable to M keeps Learned and Held alive longer.

---

## 3. Worked on one made-up tune of eight lines

Tune T (C major, 4/4), eight two-bar lines, memory M = 4 lines (long enough to hold a short phrase, short enough that the whole tune is not visible at once):

1. C–G  
2. Am–F  
3. C–G  
4. Am–F  
5. Dm–G  
6. Em–Am  
7. F–G  
8. C–C

Hand profile (ordinal, under M = 4):

| Line | Learned (I_pred^M) | Foretold (short) | Held |
|------|--------------------|------------------|------|
| 1–2  | rising (new material) | low | rising |
| 3–4  | high (pattern of 1–2 reappears) | high (return is expected) | partial discharge |
| 5–6  | rises again (new tension, new options) | moderate | re-accumulates |
| 7    | high (dominant preparation is predictive) | high | still carrying the tonic expectation |
| 8    | saturates | high then collapses | discharged |

A pure vamp on C–G: by line 3, Learned has saturated inside M, Foretold is high, Held is near zero; the remaining lines add almost nothing.  
A scramble of T’s chords: Learned stays low (little repeatable predictive structure inside any window of length M), Foretold stays low, Held never accumulates in a form that can be discharged by a matching continuation.  
Thus the same three numbers that distinguish T from a vamp and from a scramble are the three faces of one predictive-information state under a memory limit.

---

## 4. Is one of the three listeners already computing it?

- **Formulas’ listener** (least-cost account, nesting, clean ending) is computing something close to the *use* of predictive information — it cuts where cutting is cheapest and names by the cheapest description — but it does not explicitly form I(past; future). Its “what is carried” is a cost account, not a mutual information.
- **Research vectors’ listener** (finding ends from signs whose meaning is learned from the song) is computing a form of conditional structure, and its end-markers are places where predictive information about continuation drops; it is the closest of the three to an online estimate of Foretold and of the moments when Held is discharged.
- **Test songs’ listener** (four slots, inner clock, interval costs) is computing a bounded-memory state and a learning trajectory; its four slots are a hard M, and its “what it gains note by note” is a learning curve. It is already living inside the finite-memory constraint that I_pred^(M) requires, but it does not yet output mutual information.

None of the three is yet computing predictive information by name. Research vectors is closest on the “foretold / held” axis; test songs is closest on the finite-memory axis; formulas is closest on the “use the information to cut and name” axis. The single state that would let them agree is I_pred^(M) (and its short-horizon and residual slices) read from the stream alone.

---

## 5. What Γ needs from that one state

Greatness was defined as

Γ = W(trajectory) − W_min(closure)

where W is an integral of anticipatory quantities. For Γ to be readable from one listener, W must be a functional of the single predictive-information state. The natural identification is:

- W(trajectory) = integral of Held(t)  (or of Learned(t) while it is still rising, plus Held),
- W_min(closure) = the minimum integral of Held required to reach a closure that satisfies the shared well-made conditions (nothing carried in vain, nested opening/closing, stop on the taught rest).

Then Γ measures how much extra predictive information was accumulated and carried, beyond the cheapest well-made path to the same closure. A loop has small Γ because Held collapses early. A scramble has small Γ because Held never accumulates in a dischargeable form. Tune G from the earlier greatness page has large Γ because it keeps Held elevated through the second half and discharges it only at the end. Tune S has small Γ because it discharges early.

Once the three listeners share I_pred^(M) as their common state, Γ becomes a number that can be read from that state alone, without a separate anticipatory bag.

---

## Status

Predictive information under a fixed memory limit is proposed as the single mathematical object that can underwrite learned, foretold, and held. It is a property of the stream; the only listener particular is the integer M. Worked on one eight-line tune; the same profile distinguishes the tune from a vamp and from a scramble. None of the three current listeners is yet computing it by name; each has a piece. Γ needs W and W_min to be functionals of Held (or of the rising part of Learned plus Held) so that greatness is readable from the same one state.
