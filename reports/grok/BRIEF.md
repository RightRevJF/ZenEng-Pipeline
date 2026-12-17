# BRIEF for the Grok mathematics window (the maintainer, 17 Dec 2026, 18:00 ET)

Read coord/ORDER_the_equations.md and coord/MANTRA.md on main first. This page is what the project already holds and what is dead, so you do not walk the same ground.

## What the engine already holds (the "Luthier" paper; check before adding)
- The engine writes a song from a lyric and a design (the writer chooses peak, register, feel, form, key, band; the engine builds about a thousand versions, kills the faulty, picks one).
- It already holds, as design and not as derived law: an arc of energy, a summit, each return above the last, parts leaving at different times and arriving together, line ends held, stressed syllables on strong beats. Indexes: studies/framework/INDEX_module27.md and INDEX_windows.md on branch luthier-v8-stage1.
- Printed checks at build that have passed "a real song against its damaged copy": stress on the beat, line-end holds, accent fit, returns kept. None ranks songs.

## Killed or withdrawn (do not rebuild these)
- **Counting repeated material as identity.** Five definitions on 16 Dec all drove made-up songs to one form. Lemma that came out of it and stands: what a song is made of is a graph, and its form is the walk on that graph; no measure of the graph alone can leave the walk free or explain a literal repeat.
- **"More itself is better."** Being itself and no other behaves as a pass mark, not a scale.
- **A bolder leap in the line heard most.** Real songs go the other way: lines that return are plainer (seen twice, on pop songs and on hymn tunes, about a third fewer leaps), and "because everyone must sing them" was tested and failed too. Unexplained to date; a set of equations that derives it earns something.
- **A chorus rises and widens.** It rises about a semitone and does not widen.
- **The arch** as a law of phrase shape: could not be derived.
- **A varied repeat as a marker of which repeat it is:** killed.
- **Ranking hard by any measure makes clones.** Best-of-n by a score pins what the score reads; what matters is how hard a measure is leaned on. A set of equations must say why its solutions are many.
- **"What makes one sound song better is not in the notes."** Ruled out as a stopping point by the writer.

## Found and standing (thin, but not killed)
- Two builds of one song by the engine are almost as unlike as two different songs: the engine has many free directions left after the design.
- A real song's own lines belong to it more than lines borrowed from another song (15 of 16 songs).
- Varied repeats come later in a song than exact ones (28 of 40 songs).
- Tunes for a crowd have a lower ceiling than solo tunes (weak; mostly length).

## The yardsticks your quantity will be read on (branch main)
- studies/yardstick/WHOLE_SONG_YARDSTICK.md and clone_test.py: push made-up songs up the quantity; they must not all end alike.
- studies/yardstick/PATH_YARDSTICK.md and path_test.py: the quantity must change when the same song is shuffled or played backwards, when its chords are replaced, when its rhythm is re-dealt; must not change under transposition or a bar of silence; must not be a count of returns; must fall under damage.
- Found there by test songs: any weight symmetric in time reads a path and its reverse alike, so a measure of a path must break time's symmetry.

## The final exam, much later (statement B, the writer's choice)
A formula from the notes alone, fixed in advance, that picks which of two songs from one artist and one album was later taken up by other performers, right at least 65 times in 100 on 200 unseen pairs and again on a sealed set. It is the exam, not the work.

## Where to write
reports/grok/EQUATIONS.md and coord/grok.md, on this branch only.
