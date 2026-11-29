# The production built into the engine (plan; the writer's word of 29 Nov 07:00 to 07:05)

The writer: "I don't want to go backwards. I'm asking you to fix things, not retreat." Asked what the fix is, he chose **"Both, in the engine"**: richer tunes and the full production, all automatic, nothing done by hand afterwards. Asked who decides the arrangement, he chose **"Engine proposes, I approve"**.

## What the nines had by hand, and where each goes

| By hand on songs 52, 54, 55 | Into the engine as | Who |
|---|---|---|
| The sound and the arrangement by section | `lib/luthier/arrange.py`: a plan in plain words (the writer approves), then the parts | maintainer |
| Every part written, changing by section | the parts writer in `arrange.py`, reading the plan; no single looped bar | maintainer |
| Harmony written as lines (749.9, `songs/p62/harm68.py`) | a general harmony-line writer, any metre | maintainer |
| The returning chorus varied (749.8) | already in (839, 962); checked on in 3/4 and 6/8 | maintainer |
| The song shaped by each section's place (749.10, `shape68.py`) | a general shaping step, any metre | maintainer |
| Later verses on their own rhythm | 749.282, on trial | maintainer |
| Full score with every part | a general engraver from the record plus the parts | songwriting session |
| The complete songbook (at a glance, section by section, for each player, arrangement, producer one-sheet, production brief, session notes) | a general songbook writer from the record plus the plan | songwriting session |

## Order

1. The arrangement plan, in plain words, for lyrics 76 and 70. The writer approves or changes it.
2. The parts written from the approved plan; the harmony lines; the shaping.
3. The engraver and the songbook writer, general.
4. Lyrics 76 and 70 through all of it with no hand step; then the raters.

## Rules that stand

A rule file before each piece of code. Every new piece off unless switched on, and the unset engine's songs byte for byte, until the writer says it goes in. The plan's choices are rules reasoned from the song's own shape (its sections, their place, their energy), said plainly as rules; no table of other songs is consulted for them.
