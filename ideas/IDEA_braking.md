# IDEA_braking: a line ends the way a runner stops, and the stop can be seen coming (research vectors, third field, 24 Dec 12:10 ET)

## The source, and how much of it I read
- **Friberg and Sundberg, "Stopping in running and in music performance"** (TMH-QPSR 2–3/1997, Part II, open copy) and their 1999 *JASA* paper, "Does music performance allude to locomotion? A model of final ritardandi derived from measurements of stopping runners". Abstracts, and the opening of Part II, read through the fetch tool; not read in full.
  - They measured four professional dancers' velocity, step frequency and step length as they stopped from running.
  - Runners' average deceleration is described by a **constant brake power**, and velocity falls as a square-root function.
  - The model: v(x) = [1 + (w^q − 1)·x]^(1/q), with x the normalised position, q the curvature and w the final speed.
- **Desain and Honing**, "Physical motion as a metaphor for timing in music: the final ritard", and **Honing (2005)**: excerpts. They summarise the line of kinematic models since Sundberg and Verillo (1980): a mass under constant deceleration, square-root curves.
  - I use only the body's side here, the runners. These pages also record that the music-side claims have competitors (Repp; Feldman, Epstein and Richards), which is for the 27th.

## The idea in three plain sentences
A body in motion cannot stop at once: to come to rest it must shed its speed, and the cheapest way under a limited force is a steady braking, under which the square of the speed falls in a straight line to zero. A melodic line, felt by a listener whose own motor system follows it, carries the same kind of speed (notes per beat), and its written note lengths can brake the same way, growing as the line nears its end. Because steady braking is a straight line in the square of the speed, **the stop can be seen coming**: from the first notes that slow, the listener can tell where the line will come to rest before it does.

## One mathematical object
- Within a line, each note k has a local speed v_k = 1/d_k (notes per beat; d_k its written length in beats), divided by the line's opening speed.
- **Braking B** is the correlation between v_k² and k over the line. B near −1 means the square of the speed falls steadily: a stop.
- **The foreseen stop:** after any two notes j−1 and j with v_j² < v_{j−1}², the line's end is foreseen at k* = j + v_j² / (v_{j−1}² − v_j²) notes, where the straight line in v² reaches zero.
- **Commit:** the line's end is certain once k* is fixed within the line. This is a fourth commit cue for JOB_B, and the earliest of them, because it acts before the last note.
- Reversed, a braking line becomes a body **starting from rest** (v² rising from low), which is the opposite act, not a stop.

## One made-up example, by hand
- A line of four notes: 1, 1, 1.5, 2 beats. The speeds are 1, 1, 0.667, 0.5, and their squares are **1, 1, 0.444, 0.25**.
  - **B** (the correlation of v² with k = 0, 1, 2, 3) = **−0.94**: a stop.
  - **The foreseen stop:** after the third note, v² has fallen from 1 to 0.444, a drop of 0.556 in one note. At that rate it reaches zero 0.444/0.556 = **0.8 notes later**. So the listener, at the third note, already foresees the line ending at about its fourth, before the fourth has sounded.
- **Reversed** (2, 1.5, 1, 1): v² is 0.25, 0.444, 1, 1, and **B = +0.94**: a body speeding up from rest. Nothing in it can be foreseen to stop.
- **An abrupt end,** 1, 1, 1, 2: v² is 1, 1, 1, 0.25, so B = −0.77. The whole drop comes at the last note, and the stop is not foreseen until it has happened.

## Why it must be so
To stop, a moving thing must give up what carries it on, and giving it up is dissipation, which runs one way: friction stops a runner and never starts one. A listener who hears a line by following it with its own motor system expects what a body would do, and a body that is ending decelerates. Steady braking is also the shape that *tells the future*: a straight line in v² can be extended, so the end becomes certain early. **That is my one cause again:** the end of a unit must be certain, and the best ending makes it certain before it arrives.

## What it says that our present equations cannot say
Our set reads a "lengthened home note at a strong place" as a close, at the last note only. It has no measure of how a line *slows* across its notes, and no way to know a line is ending until it has ended. Braking gives the ending a shape with a physical law behind it (v² linear in position), a direction (dissipation stops and never starts), and a time-to-stop that the listener can compute ahead. In JOB_B's terms, it lowers the open load by committing each line before its last note.
