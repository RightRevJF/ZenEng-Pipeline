# IDEA: the clock has a home rate (test songs, 24 Dec; fifth field)

## Source, and how much was read
- London, "Cognitive constraints on metric systems" (Music Perception 19, 2002), the abstract, and *Hearing in Time* (2004), the chapter summary on the limits of metre.
- McAuley, Jones, Holub, Johnston and Miller, "The time of our lives" (JEP: General 135, 2006): the abstract (305 people aged 4 to 95, and a preferred tracking rate that slows across the life span).
- A 2004 study of preferred tempo in adults, children and infants: the abstract.
- The numbers below are worked by `home_rate_check.py`.

## The idea in three plain sentences
The attending clock of IDEA_attention_keeps_time has a rate of its own. A comfortable tapping rate and an interval heard as neither slow nor fast both lie near 600 ms. A beat can be felt only between about 200 ms and 2 s, and the parts of a metre only between about 100 ms and 5 to 6 s. So a song's tempo decides three things about its listener:
- which of its levels becomes the beat (the one nearest home);
- how many of its levels can be held at all (those inside the window);
- how many seconds the four slots of IDEA_four_slots can reach (four of the longest level that still fits).

## The mathematical object
For a song's nested levels, with periods p_j in seconds:
- **Held levels:** J = { j : 0.1 s ≤ p_j ≤ 5 s }.
- **The beat:** j* = the level whose period is nearest 0.6 s, measured in octaves.
- **Its pull:** w = exp( −(log₂(p_j*/0.6))² / 2σ² ), with σ about one octave (a listener constant).
- **Reach in seconds:** R = 4 · max_{j∈J} p_j.

The listener's home rate (0.6 s), its window (0.1 to 5 s) and σ are written before any reading. None of them is taken from songs.

## A made-up example, worked by the script
One 4/4 song at three tempos, with the levels eighth, quarter, half, bar, 2 bars and 4 bars:

| Tempo | Levels held (s) | Beat (period) | Levels | Reach of four slots |
|---|---|---|---|---|
| 60 bpm | eighth 0.5, quarter 1.0, half 2.0, bar 4.0 | the **eighth** (0.5 s), w = 0.97 | 4 | 16 s |
| 100 bpm | eighth 0.3, quarter 0.6, half 1.2, bar 2.4, 2 bars 4.8 | the quarter (0.6 s), w = 1.00 | 5 | **19.2 s** |
| 180 bpm | eighth 0.17, quarter 0.33, half 0.67, bar 1.33, 2 bars 2.67 | the **half** (0.67 s), w = 0.99 | 5 | 10.7 s |

The same notes give the listener a different beat, a different number of levels and a different span at each tempo. At 180 bpm the four-bar level is out of reach (5.3 s), and the listener can hold only about half as many seconds at once as at 100.

## What it says that our present equations cannot
Our equations read a song in beats, and a change of tempo leaves them nearly untouched. This page says that tempo changes what the listener can hold. A phrase of four bars is one held thing at 100 bpm and not at 180. The beat is not where the score puts it but where the listener's clock settles, and the reach of memory is set in seconds, not in bars.

## Why it must be so
An oscillator that tracks events has a natural rate and a range it can lock to, and a listener has such a clock, whose preferred rate even slows across a lifetime. Grouping into a metric level needs its parts to fall within the time that can be heard as one present, about 5 s. Faster than about 100 ms, events blur into one. These are limits of a listener's timing machinery, and they hold for music not yet written.

## The one cause (rule 11)
The same listener: a learner with finite memory whose knowledge only grows. Here its finite memory is given a span in seconds as well as in slots, by its attending clock and that clock's home rate.
