**Mantra: engine checked (TRIED.md: the arena's written-tune measures, among them top-note isolation, long-short contrast and on-beat rhythm surprise, all failed as rankers; STRESS_BEAT, words against beats, a floor; PR03, the melody's prominence against speech's; PR07, struck; the paper's Window 25 and its metric template); goal (know from the notes alone whether a line holds together for the ear: the tune's own accents and the metre's agree); mathematics first (this page, before any P1 pair or song is read with it; `coord/ORDER_idea_supply.md`).**

# PR12. Accents must coincide: a line holds together when its melodic accents fall on its metric accents

## The principle
A melody makes accents of two kinds. **Metric** accents come from the beat's hierarchy. **Melodic** accents come from the tune itself: turning points of the contour, the note after a leap, a lengthened note. Dynamic attending theory (Jones; Jones and Boltz 1989) holds that attention is paced by the metre. When the two kinds of accent fall together, the line's structure is one structure, and the listener follows, remembers and judges it more readily. When they fall apart, the listener must track two competing patterns (Boltz and Jones 1986; Monahan, Kendall and Carterette 1987; **the effect sizes to be read before any run**). PR03 asks whether the melody honours the words; PR12 asks whether the melody agrees with itself.

## Formula
For each sung note i:
- **Metric accent M(i)**: 1 if its onset is on a strong beat of the metre (beats 1 and 3 in 4/4; 1 and 4 in 6/8; 1 in 3/4), else 0.
- **Melodic accent A(i)**: Thomassen's (1982) accent salience, 0 to 1, from every window of three pitches. For the window's two motions (m1, m2), the second and third notes get: both repeated, (0.00001, 0); a move then a repeat, (1, 0); a repeat then a move, (0.00001, 1); up then down, (0.83, 0.17); down then up, (0.71, 0.29); up then up, (0.33, 0.67); down then down, (0.5, 0.5). A note's salience is the product of the non-zero values the two windows that cover it give it; the first note 1, the second its first window's value, the last its last window's. (As implemented in Eerola and Toiviainen's MIDI Toolbox, `melaccent`, which cites Thomassen 1982 with its 1983 erratum.) Pitch only: lengths and leaps are not added, so the reading is the listener's model and nothing of ours.

Readings:
- **JOINT_ACCENT** = mean A over notes with M = 1 minus mean A over notes with M = 0, within each line; the song's value is the mean over lines.
- **CROSS_SHARE** = the share of lines whose highest-A note falls on M = 0.

## Constants, from the listener
- **Thomassen's values** (above) come from listeners' accent judgements on three-tone patterns, read here from MIDI Toolbox's implementation (13 Dec). Huron and Royal (1996) found some support for the model **and warned that melodic accent may be a relatively weak factor in rhythmic perception**. That warning is why PR12 must pass P1 before anything else.
- The large leap (7 semitones) and the strong beats are those already in CONSTANTS.md and the paper's metre template.

## What it forbids
1. A line whose melodic accents fall mostly off the metre's strong beats (JOINT_ACCENT < 0).
2. A line whose single strongest melodic accent sits on a weak beat (counted by CROSS_SHARE), unless the design declares a syncopated line.
It allows syncopation of single notes. It forbids only the line's accent structure as a whole running against the metre.

## What is new beside TRIED's rows
The arena's tune measures read amounts (isolation of the top note, contrast of long and short) song-wide, as rankers, and failed. STRESS_BEAT reads the words against the beat. **New:** the agreement of the melody's own accent pattern with the metre, by line, with accent weights measured on listeners.

## Ranking or floor
**It claims to rank, and says how.** Jones and Boltz's account predicts that, among sound songs, the one whose lines' accents coincide more is easier to follow and remember. So JOINT_ACCENT is offered as a ranking reading as well as a floor. It is to be read on the bench's B4 only after it passes P1 and B2, and the arena's failures of related amounts are the warning.

## Predictions and kill rules (written now)
- **P1 first:** where the sides differ, the kept side has the higher JOINT_ACCENT at the named line in more pairs than not. **Kill: wrong on most of the pairs where the sides differ.**
- **B2:** in one line per song, rotate the pitches one note later against the rhythm (rhythm, words and pitch set kept; the contour's turns move off the beats). JOINT_ACCENT falls on 7 of 7. **Control:** transpose the whole song; unchanged on 7 of 7.
- **B4 (ranking), only if P1 and B2 pass:** among the seven rated songs, higher JOINT_ACCENT goes with the writer's higher rating. They can rule it out but not in.
