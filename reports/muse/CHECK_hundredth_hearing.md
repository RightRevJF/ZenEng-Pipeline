# CHECK — best by W, with something left on the hundredth hearing

Assignment (maintainer, 30 Dec 09:03 ET): *what would a song be that is best by W in
its lines and still has something left on the hundredth hearing? One claim that
could fail.* This is a check, not a new idea page. Nothing here is fitted to any
existing song; every number below is from a made-up toy, script-checked
(`check_hundredth_hearing.py`, beside this page).

## The claim

Among look-alikes — same number of places, same total schematic surprise, `c` and
`a` frozen before ranking — the song that maximises W subject to a hundredth-hearing
residual floor concentrates its residual in **one prepared discharge place**: a place
the preceding lines make contextually foretellable (small unsureness × surprise, so
W barely pays), that custom still finds foreign (schematic surprise large enough
that its `c`-part alone clears the floor), that costs the body/company something
re-incurred at every singing, and that discharges pending readings the earlier lines
opened; every other place sits near foretold. Spreading the same total schematic
surprise over several places, or removing any one of preparation, discharge, or body
cost from the peak, either drops the hundredth-hearing residual below the floor or
costs W dearly — and exact repeats of the peak do not raise the residual at all.

## Definitions

Per place `p` (a place is one position in a line where the listener foretells):

- `U_p` — contextual unsureness, bits: entropy of what this listener, having heard
  this song's preceding lines, expects next.
- `S_p` — contextual surprise, bits: `−log2` of the probability that same
  expectation gave the event that came.
- `W = −Σ_p U_p·S_p`, bits². Maximising W means least negative. W alone is
  maximised by the fully foretold song (`U = S = 0`, `W = 0`): W by itself wants
  nothing left at all, on any hearing.
- `T_p` — schematic surprise, bits: `−log2` of the probability custom (not this
  song) gives the event. This is the `S(e)` of the second book,
  `B = log2(1/h) + S(e)·[c + (1−c)·a^j]`; the `log2(1/h)` term is common to
  look-alikes and is dropped. At hearing `j` the song-specific part `(1−c)·a^j`
  has worn off; what can remain is the `c`-part, `c·T_p`, plus whatever re-incurs.
- `F_p` — discharge, bits: `L_before − L_after` at that place, the fall in held
  load when pending readings (charged `log2 N` for `N` live readings, under the one
  bound `Held = Kept + Open + Pending ≤ C`) settle. `F_p` cannot exceed the pending
  charge before it.
- `D_p` — dear cost at that place under L5/L6 (song sung by a body, often in
  company; cost plausible, not measured; L5 inside one register, nothing claimed
  for instruments, alone L5 not L6). `D_p` re-incurs at every singing because the
  body pays it again; it does not wear off like `a^j`.
- Residual at hearing `j`: `V_j = max_p min( T_p·[c + (1−c)·a^j], D_p, F_p )`, bits —
  the dear-rare gate `M = min(D, R, F)` with rarity replaced by the surviving
  schematic surprise, taken at the best place. The floor is `V_100 ≥ ρ`, `ρ = 1` bit
  in the toy. The claim is the constrained optimum: maximise W subject to
  `V_100 ≥ ρ`.

The `min` is a gate, not a sum: residual needs all three of schematic foreignness,
body cost, and discharge at the *same* place (the locus where the pending readings
opened is where they must settle — a condition on place, not a new dimension). The
`max` over places, with W a sum over a fixed number of places, is what makes
concentration win and padding worthless (audit below).

## Why it must be so

Cause in the listener, not in songs that exist. Veridical learning is one-way:
`a^j → 0`, so by the hundredth hearing nothing song-specific can be the residue —
any claim that rests the residue on surprise-at-this-song is dead by the second
book's own formula. Only two things do not wear off: what custom taught (`c·T`) and
what the body/company pays again each time (`D`). But `c·T` at a place the listener
also cannot foretell is exactly what W taxes hardest (`U·S` large where both are
large). So the residue, if it is to coexist with near-best W, must sit where the two
expectations come apart: foretellable from this song's own preceding lines, foreign
to custom. Preparation is the mechanism that separates them — the lines before the
peak open pending readings and narrow the contextual expectation onto the peak
event, so `U_p·S_p` is small, while custom, which does not know this song's
preparation, still prices the event as foreign. And the peak must discharge:
pending readings held under the bound `C` are a debt, and a foreign, dear event
that settles nothing leaves the debt standing — on the hundredth hearing as on the
first, because the schematic alternatives re-open each time the song is sung in
company, even though the outcome is known. That re-opening is part of the claim,
and where it can fail (doubt below).

## Toy numbers (stipulated, not fitted)

Eight places; filler places fully foretold (`U=S=T=D=F=0`, the limit case).
`c = 0.4`, `a = 0.9`, so `a^100 ≈ 2.7×10⁻⁵` and the surviving factor is `0.400016`.
Peak place: `U=0.20, S=0.50` (prepared), `T=4.0`, `D=2.0`, `F=2.5` (needs
`Pending ≥ 2.5` bits before it, i.e. at least 6 live readings: `log2 6 ≈ 2.585`).

| design | W | V_100 | ΣT | clears ρ=1 |
|---|---|---|---|---|
| A prepared peak (1 peak + 7 filler) | −0.100 | 1.600 | 4.0 | yes |
| A unprepared peak (`U=2, S=3`) | −6.000 | 1.600 | 4.0 | yes |
| A no-discharge peak (`F=0.2`) | −0.100 | 0.200 | 4.0 | no |
| A no-body peak (`D=0.2`) | −0.100 | 0.200 | 4.0 | no |
| spread (4 mild places, same ΣT) | −2.000 | 0.400 | 4.0 | no |
| pile (peak + 3 exact repeats) | −0.100 | 1.600 | 4.0 | yes, no gain |
| vamp / exact repeat | 0.000 | 0.000 | 0.0 | no |
| scramble (foreign everywhere, `F=0.2`) | −48.000 | 0.200 | 32.0 | no |
| through-composed (`F=0.3`) | −16.000 | 0.300 | 24.0 | no |

Exact repeats in the pile carry conditional `T=0, F=0` (the discharge is spent
within the hearing) but still cost `D=2.0` each singing — body budget is where the
pile pays, not W. Through-composed and scramble have far more total schematic
surprise than A and far less residue: total novelty is not the residue.

## Forecasts where rivals disagree

1. **Against pure W:** the vamp wins W outright (`0 > −0.100`) and pure W ranks it
   best, full stop. The claim says at the hundredth hearing A still has 1.6 bits
   standing and the vamp has nothing, so a listener who has heard both a hundred
   times keeps something from A that W cannot see. If hundredth-hearing residue
   instead tracks W, the claim fails.
2. **Against pure novelty/surprise:** scramble and through-composed carry 8× and 6×
   A's total schematic surprise; novelty ranks them far above A for residue. The
   claim ranks them below the floor (0.2, 0.3 < 1) because nothing discharges.
   Spread, with the *same* ΣT as A, also fails (0.4) and pays 1.9 bits² more W:
   concentration, not amount, is the prediction.
3. **Against exact-repeat familiarity:** repeating the peak exactly (pile) leaves
   `V_100` unchanged at 1.600 — saturation, not growth. Any account on which more
   exact repetition of the best moment keeps adding residue disagrees.
4. **Preparation separates what residue alone ties:** prepared and unprepared peaks
   have identical `V_100`; the claim says the prepared one is the better song by
   5.9 bits² of W. A residue-only account cannot separate them.
5. **Company:** if singing alone drops the peak's `D` cap from 2.0 to 1.2 (L5
   without L6), `V_100` falls from 1.600 to 1.200 even though notes, W, and `c·T`
   are unchanged. A notes-only account predicts no change.

## Audit

- **Degenerates computed under the same object:** vamp/exact-repeat `W=0, V=0`;
  pile saturates; scramble and through-composed fail the floor despite huge ΣT;
  spread fails at equal ΣT. The headline object `V_100` itself, not a proxy, was
  computed on each (script asserts the orderings).
- **Padding/lengthening harvest:** `V` is a `max`, W a sum at fixed length.
  Padding A with 100 foretold places leaves `V_100` at 1.600 and cannot raise W
  (at filler `U=S=0.1` it costs a further 1.0 bits²). Lengthening to four prepared
  peaks in 32 places: `V_100` still 1.600, W falls to −0.400. A *mean*-W version
  would be harvestable by padding, which is why the claim fixes length and uses
  the sum. An earlier draft with residual as a *sum* over places was harvestable
  by spreading and padding; the `max`-of-`min` gate is the fix, and it is also
  what forces concentration.
- **Constants chosen, not fitted; sensitivity:** `c=0.4, a=0.9, ρ=1` are
  illustrative. A clears the floor iff `c ≥ 0.25` (at `c=0.2`, `V_100=0.800`;
  `c=0.6` gives 2.000, capped by `D`). Spread fails for every `c ≤ 1`
  (`V = c·1 ≤ 1`, and below A whenever `c>0`). `a` matters only if near 1:
  `a=0.95` gives `V_100=1.614`; `a=0.99` (`a^100=0.366`) gives 2.000, again
  `D`-capped — so the hundredth-hearing claim is insensitive to `a` unless
  wear-off is very slow, in which case the residue is partly song-specific after
  all and the claim's mechanism is not what is carrying it. `c` and `a` must be
  frozen before ranking; refitting either per song would let any song clear the
  floor and voids the claim.
- **Units:** `U, S, T, F` are bits; W is bits² and is never compared with `V`.
  `D` in bits is stipulated for the toy only. The claim needs only the threshold
  form — `c·T_p ≥ ρ`, `F_p ≥ ρ`, and `D_p` above its own dear threshold at the
  same place — so it survives any monotone rescaling of `D`; the scalar `min`
  does not, and should not be quoted where `D` is unmeasured.
- **Stipulated equalities:** filler places exactly foretold (limit case; small
  `U=S=ε` changes no ordering), pile repeats' conditional `T=F=0`, `log2(1/h)`
  common to look-alikes, hearing count entering as `a^100` rather than `a^99`
  (immaterial unless `a` near 1, covered above). The twins audit's corrections
  are respected: no stipulated `E/R` equality is used, and the peak's locus is a
  condition, not a dimension.
- **Second cycle / hundredth specifically:** within a hearing, an exact repeat of
  the peak is spent (`T=F=0` conditional); across hearings the peak re-earns,
  because the song's opening re-opens the pending set and the body re-pays `D`.
  That asymmetry is asserted, not derived — if residue instead decays across
  hearings the way it decays across exact repeats within one, `V_100 → 0` and the
  claim is dead. This is the sharpest single test the page offers.
- **Scope:** the claim is for a song sung by a body, often in company (L5/L6 as
  granted). For passive hearing of a recording, `D` may not re-incur and the gate
  may collapse to the no-body row (`V_100=0.200` in the toy). Nothing is claimed
  for instruments.

## Strongest doubt

The whole claim rests on schematic alternatives staying live after veridical
learning: that custom keeps pricing the peak as foreign (`c` truly constant over a
hundred hearings, schema never assimilating this song) and that pending readings
re-open each singing despite the outcome being known. Preparation cuts both ways —
if the custom listener, like the contextual one, conditions on the preceding
lines, then `T_p` collapses toward `S_p`, the prepared peak is foreign to nobody,
and `c·T` was never a separate residue, only slow wear-off mislabelled. On that
reading the second book's `c` is a fitted constant absorbing unfinished learning,
the hundredth hearing has nothing left in any song, and this page's gate is a
renaming of that constant. The claim stands or falls on `c` being a fact about
custom, not a fit.

## The superseded noon job

Plainly: no second-line-of-grammar draft was in hand when the dictionary was frozen
at 09:03, and this page does not file one. No signs are catalogued here and no new
sign claim is opened. The discharge quantity `F` used above is the prior pending/
discharge machinery, borrowed to serve the hundredth-hearing assignment; whether
signs across lines combine by that machinery is the dictionary's second line, and
it stays unfiled under the freeze.

## Coord entry (draft)

30 Dec, ~09:15 ET — CHECK_hundredth_hearing filed. Goal: best by W in its lines,
something left on the hundredth hearing. Claim: the W-best song under a
hundredth-hearing residual floor concentrates residue in one prepared, schematic-
foreign, body-dear discharge place; spreading, scrambling, or exact-repeating the
peak does not raise the residue, and the pure-W vamp has none. Ask: none.
