# The predictive merge: an assessment, a constant-free form, and forecasts. Written before any count (27 Dec, for after the reading)

The maintainer offered ChatGPT's lead at 15:07 as a named change for after the reading: when the listener must give something up, MERGE the readings that foretell the same future, rather than give up the least probable. Its forecast is to be fewer garden paths on research vectors' 22 certified cases than "least probable first" gives (10 of 22 the same as certified).

## 1. Where the lead is right, and where it is not constant-free
- **Merging on an identical future is exact and already done.** Readings with the same store, sign counts, open line and open figure have the same future, and both listeners merge them (formulas 10:57; my doubt_bounded_listener).
- **"Nearly identical future" needs a measure of nearness, and every usual measure brings a constant.** A tolerance, a horizon of notes to look ahead, or rate distortion's trade-off β. That is the second constant the 11:07 ruling asked us to avoid.
- **A form with no constant:** let the bound choose how much is merged, and let nearness choose only which. When the tank is over, merge the two readings held whose forecasts of the next note (class and label together) are closest by Jensen–Shannon divergence. Repeat until under. The merged state keeps the likelier member's store, and the chances add.
  - There is no threshold, because the closest pair is always taken.
  - The horizon is one note, which is the listener's own step. It is not chosen.
- **The cost, said plainly.** One step ahead is not the whole future. Two readings can forecast the next note alike and part later. That is just the garden path's own shape: the cut at note 4 is a line end or a figure cut, and both forecast "something new" for note 5.

## 2. Forecasts, written before any count of the merge
- **M1 (garden paths are not fewer):** on the 22 certified cases, the merge listener has the certified cuts in **10 ± 1 of 22**, not more than 11.
  - The reason: on unmarked A B C A, the reading with a line end at 4 and the one with a figure cut there forecast note 5 almost alike, since B is new either way. So they are the closest pair, and they are merged into the likelier one, the figure cut. The line end is lost as before, only by merging instead of dropping.
- **M2 (it is still small):** the most merged states held is no more than under least probable first, on every case.
- **M3 (the control):** where the bound never binds, the merge and least probable first give the same reading. They differ only in what each gives up.
- **If M1 fails upward,** that is, more than 11, the lead is better than I think, and I say so. If it holds, the garden paths come from settling on one step's evidence, by either rule, and the mend lies in what the listener can look back at, not in what it gives up.

## 3. What I will not do
I count nothing of this until the reading of the fifth object is done and the maintainer assigns it. It is not in the admitted instrument. tank_listener.py and doubt_bounded_listener.py are unchanged.
