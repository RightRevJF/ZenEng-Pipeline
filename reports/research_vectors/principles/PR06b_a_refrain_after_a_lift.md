**Mantra: engine checked (Luthier v55: 27.22 fix 110, the register plan, bound only when declared; FELT_LIFT a print in `build_checks.py`; PR06's page, law 3 not in `fl.py`'s cost; judging research's PR06 run, home and away; PR04's tension and RELEASE; CONSTANTS.md, melody memory: .76 after five minutes, no decay over 30 s; songwriting's question of 11 Dec and the maintainer's of 13 Dec 07:05); goal (derive, before any song is read, whether a refrain after a declared lift is heard against the raised level or carries it, so FELT_LIFT reads the writer's builds rightly or says why not); mathematics first (this page; songs 29, 69 and 72 prompted the question and cannot verify the answer; nor can songwriting's +1.4 to +3.0 data point).**

# PR06b. A refrain after a declared lift: heard against what?

## The derivation
PR06 used one level: a decaying mean of everything sung before. Two findings about hearing say a returning refrain is judged in two frames, one after the other.

1. **The sensory frame.** Before a passage is recognised, its height is heard against the recent level (Helson's adaptation level, pooled over the last seconds). Right after a high lift, that level is high, so the refrain's first notes sound lower.
2. **The category frame.** Once a refrain is recognised, it is heard as the return of a known thing, and a known thing is judged against its own earlier instances. Helson's level weights stimuli by their relevance to the focal class (a bridge is another class), and melodic memory within a piece does not fade over 30 s and holds at .76 after five minutes (Dowling, Tillmann and Ayers 2001; Dowling and Bartlett 1981). So the earlier refrains' height is still there to be judged against.
3. **Recognition is fast.** A familiar tune is identified within its first few notes (Dalla Bella, Peretz and Aronoff 2003, about five or six; **the figure to be read from the source before any run**). So the sensory frame governs only a refrain's opening notes; the category frame governs the rest.

What, then, does the lift do? That depends on **what the lift was heard as**, and PR04 says how to tell.

4. **If the lift is a departure** (its tension stands above the refrain's and it ends on an open chord), the refrain's return is a **release** (Huron's contrastive valence: a good state after a worse one). In the category frame the refrain is at its own height. **The refrain carries the build**: it is heard against earlier refrains, and its arrival is the release, not a step up in height.
5. **If the lift is itself an arrival** (it closes on the tonic, with the summit inside it), the song's goal has been reached. **The lift is spent**, and the refrain after it is heard as what follows a goal, a coda. No height can make it a second arrival, and no height law should ask it to be one.

**The answer, derived: it is neither "always spent" nor "always carried". After a lift that departs, the refrain carries the build; after a lift that arrives, the lift is spent.**

## The amended reading
For each refrain R: let L be the section just before it.
- **Ordinary case** (L not a declared lift): PR06 as written, FL(R) = h(R) − AL, laws 1 and 2.
- **After a declared lift that departs** (PR04's mean T over L above R's, and L's last chord not the tonic): R is read in the category frame: **FL_cat(R) = h(R) − mean h of the earlier refrains**. Law 2 holds against them (FL_cat ≥ −δ); law 1 is replaced by **RELEASE at R's first chord > 0** (PR04).
- **After a declared lift that arrives** (L ends on the tonic and holds the summit): R is a coda. **No height law applies**; FELT_LIFT is printed with the note "after an arrival".

δ, τ as PR06 (fixed, both values reported). The recognition window (the first five sung notes of R) is read in the sensory frame and printed apart, not used in a law.

## Prediction (written now, before any song is read)
On CoCoPops (judging research, B3), within song, by rater, demeaned arousal over a refrain's first two bars, against the song's other refrains:
- **Refrains after a higher section that ends open** (median sung pitch at least 2 semitones above the refrain's, last chord not I): **not lower** than the song's other refrains (non-inferiority at −0.05 sd).
- **Refrains after a higher section that ends on I:** **lower** than the song's other refrains.
- **Kill:** if the two groups do not differ in that direction (the open group at or below the closed group), the departure–arrival split is wrong; then the plain answer is Helson's, the lift is spent in both cases, and PR06 stands as written.
- **Power first:** such refrains are few in 100 songs. If power is under 0.2, the result is a reading only, said before it is run.

## What it means for printing now
FELT_LIFT stays a print. Under PR06b the print should name which frame it used, so that a refrain after a departing bridge is not shown as a let-down when it is a release. That is a change to the print's label, not to any gate.
