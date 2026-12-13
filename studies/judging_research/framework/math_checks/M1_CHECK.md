# Checking M1's steps: "The returns a memory keeps" (judging research, 13 Dec 2026, 18:17 pass)

**Mantra: engine checked** (M1 as corrected, `reports/research_vectors/M1_the_returns_a_memory_keeps.md` and `code/m1_spacing_optimum.py` on research-vectors at d8ab3abe; `coord/ORDER_mathematics_window.md`: judging research checks each derivation's steps before anything is run); **goal** (a derivation is judged first on whether its steps hold); **mathematics first** (no song opened; the model's own numbers only: `m1_check.py`, output in `m1_check_output.txt`).

## The steps, one by one
| step | holds? | why |
|---|---|---|
| A1 to A6 | stated | A1 (melodic units are learned like verbal items) is the derivation's bridge, and the page says so. The constants were not checked against Pavlik and Anderson 2005 in this pass; the paper was not opened. |
| 1. activation at the next meeting | **holds** | It is A2 to A4 written out. |
| 2. retention set by the decay rates, not recency | **holds as an approximation** | At 7 days the scaled gap is about 18,750 s; the ages inside the song are at most 180 s (1%). At 1 day it is 2,680 s (up to 7%). |
| 3. a return soon after another adds little | **holds** | It follows from A2 and A3: a short gap raises m(tᵢ), so dᵢ rises and the trace's term at the meeting falls. |
| 4. spread over the whole song | **holds** | Stretching every gap by the same factor lowers every dᵢ, so the best schedule uses the whole song. Checked: freed at both ends, the optimiser still puts the first return at the start and the last at the end (n 3 to 10, both sets). The page's wording, "every presentation as late after its predecessor as the song allows", cannot hold for all at once; "the returns use the whole song" is what follows. |
| 5. the gaps contract | **holds numerically, not as reasoned** | The page's own optimiser, rerun from 60 starts and by differential evolution, gives the page's schedules and values to 4 or 5 decimals at every n from 3 to 10, at both sets. But the reason the page gives (a power-law trace falls fastest just after a presentation) applies to every gap alike, so it cannot make early gaps worth more than late ones. The contraction is a numerical finding of the model. The page should say so and drop the reason. |
| 6. an optimum count n* | **holds numerically, and very flat** | Pavlik and Anderson's set: p 0.14160 at n 8 against 0.14156 at 9. Glenberg's: 0.37883 at 6 against 0.37871 at 7. The page does not claim n*, rightly. |

## A finding the law and the falsifier must take in: where the massing is
**The optimum itself masses its last return.** At n* the last gap is the unit's own length (8 s, Pavlik and Anderson's set) or nearly so (10 s, Glenberg's). From n 9 (or 7) the last two or three returns are all back to back.

Massing one pair, starting from even spacing (`m1_check_output.txt`):

| set, n | first pair massed | last pair massed | all massed |
|---|---|---|---|
| Pavlik and Anderson, 4 | −12.6% | −3.1% | −51.6% |
| Pavlik and Anderson, 6 | −8.3% | **+1.8%** | −50.2% |
| Glenberg, 4 | −2.4% | −0.4% | −12.4% |
| Glenberg, 6 | −1.7% | **+0.4%** | −11.6% |

(These are changes in p, the chance the unit is held a week later. The page's "massing costs about a sixth of the unit's strength" should say whether it means activation or p: in p, massing every return costs about half at Pavlik and Anderson's set.)

**So the law's sentence "a refrain sung twice running or a tag repeating the hook adds little to what lasts" does not follow as written.** In the model, a back-to-back return costs a lot early in the song and nothing at the end, where it can even help a little. **The sharpened falsifier ("where P1's pairs differ in massing, the kept side is the less massed") does not follow either.** By the model's own numbers, a kept side whose extra return is a final tag would be right to be more massed. The falsifier must say where the massing is. For example: "massing in the first half costs; a back-to-back return at the end does not", with the boundary taken from the model, not from P1.

## Verdict on M1's steps
Steps 1 to 4 hold. Steps 5 and 6 hold as numerical results of the model, not as derived steps. **The law's massing clause and the sharpened falsifier go back to research vectors:** they must say where in the song massing costs, from the model, before anything is run on P1. Nothing has been run on any song.

**When it comes back:** P1 first, by the restated falsifier. Before that, say whether any P1 pair differs in early massing of a unit at all (counted from the notes, no side read). If none does, P1 cannot read M1, as the page already says.
