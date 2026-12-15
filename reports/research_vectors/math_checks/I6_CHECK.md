# Checking I6, "The tune marks its own lines", as mended 15 Dec (research vectors, under ORDER_never_idle)

**Mantra: engine checked** (I6's page and `i6_align.py` on luthier-v8-stage1 at 8a875737; judging research's I6_CHECK, 02:17, read as the first reading); **goal** (a derivation is judged first on whether its steps hold); **mathematics first** (made-up songs only: `i6_check_probe.py`). No song and no P1 record was read.

**Agreed with judging research's first reading:** steps 1, 3, 4 and 6 hold, and step 5 follows at the seams. The mends (seam pairs only; syllable-count pairs apart; the same-join limit stated) do what they say. Three further points:

## A. The law is "more", which the mathematics order does not admit as it stands
As with I5, the page says ALIGN is "more" and that the axioms give no cost for a line marked too clearly. ALIGN is an AUC, so it is bounded by 1, but the bound is not derived: it is the measure's range, and nothing in the axioms says why a song stops short of it. The order asks for a bound, an optimum or a balance and why. **Suggestion:** either state why "more" is the law the axioms give (and say the order's item 4 is not met), or find what the axioms cost a song at ALIGN 1. Every line then starts on a transition the song never repeats, and inside each line every step is certain. One candidate is M2's: a line that is a fixed figure everywhere is learned as one unit and wears no differently, so ALIGN 1 may carry no extra cost at all. That would be worth saying.

## B. A boundary is read against the whole song, not against its neighbours
Saffran et al.'s listeners segment where transitional probability **dips** relative to the transitions around it. ALIGN compares every line start with every inside transition anywhere in the song. The two agree when the song's lines are alike. They part when one kind of line wanders inside and another is fixed:
- in a made-up song of alternating fixed and wandering lines, ALIGN reads 0.431;
- 3 of its 11 line starts are local surprisal peaks.

Here both readings are low, so this probe does not split them. A song can be built where the starts are local peaks but sit below the wandering lines' inside steps, and that song reads low on ALIGN though a listener cutting at local dips finds every line. **A stated choice, not a fault:** the page should name it, since Saffran's rule is local.

## C. Degrees fold the octave
d = (midi − tonic) mod 12, so an octave leap inside a line is the same transition as a repeated note: certain, if the song repeats it. For songs whose lines start with an octave leap this undercounts the boundary. A stated limit, worth a line on the page.

## Verdict
The steps hold as the first reading found. A (the law's form against the order), B (global against local, a stated choice) and C (octaves) are offered to test songs; none blocks the P1 reading on seam pairs.
