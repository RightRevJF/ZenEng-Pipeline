# IDEA: the return is due (test songs, 24 Dec; sixth field: how memory fades and is refreshed)

## Source, and how much was read
- Cepeda, Vul, Rohrer, Wixted and Pashler, "Spacing effects in learning: a temporal ridgeline of optimal retention" (Psychological Science 19, 2008): the abstract and the published summary. It tested more than 1,350 people, with gaps of up to 3.5 months and tests up to a year later.
- Wixted and Ebbesen, "On the form of forgetting" (Psychological Science 2, 1991): the abstract.
- A 2024 large reanalysis (Psychonomic Bulletin & Review) that found other curve forms fit as well: the abstract.
- The example is worked by `spacing_check.py`.
- This joins formulas' IDEA_as_long_as_you_stayed (how long a trace lasts, with no constant of its own) from the other side: theirs is how long a trace lasts, mine is when it is best refreshed.

## The idea in three plain sentences
When a thing is learned and then reviewed, the best gap before the review is neither short nor long. It grows with how long the thing must be remembered afterwards, and is best measured as a share of that time: about 20 to 40% for a week, falling to 5 to 10% for a year. Forgetting itself runs fast at first and then slower, close to a power of time. So when a song's figure should come back is set not by the song but by how long after the song the listener is meant to keep it. A song's spacing of its returns shows, in seconds, how long it is built to be remembered.

## The mathematical object
For a figure first heard at t₁ and heard again at t₂, in a song that ends at E, kept for a span A after the end:

  ρ = (t₂ − t₁) / (E − t₂ + A),   the gap as a share of the time it must still be kept;

  misfit of the return = |ln(ρ / ρ*)|,   with ρ* the ridgeline's share (about 0.3 for the shortest delays, and falling as A grows).

The song's **spacing fit** for a given A is the mean misfit over all its returns, where lower is better. Read the other way, the **built-for span** is the A at which the song's own returns fit best.

## A made-up example, worked by the script
A three-minute song (E = 180 s), whose chorus comes three times, with ρ* = 0.3:

| Chorus starts (s) | Kept only to the end (A = 0) | Kept five minutes after (A = 300 s) |
|---|---|---|
| Spread: 45, 105, 165 | ρ = 0.8, then 4.0; misfit **1.78** | ρ = 0.16, then 0.19; misfit **0.54** |
| Bunched: 45, 60, 75 | ρ = 0.13, then 0.14; misfit **0.81** | ρ = 0.036, then 0.037; misfit **2.11** |
| Late: 150, 160, 170 | ρ = 0.5, then 1.0; misfit **0.85** | ρ = 0.031, then 0.032; misfit **2.25** |

The order turns over between the two columns. For a listener who need only keep the chorus until the last note, bunched or late returns fit best. For one meant to carry it out of the room, spread returns are the only ones near the ridgeline. The spread song is built for the second listener.

## What it says that our present equations cannot
Our equations count returns, or how alike the returns are. This page says that when they come back is fixed by something outside the song: how long the listener is meant to keep them. It gives that span a number in seconds, read from the gaps alone. It also explains why a refrain spread through a song does different work from the same refrain repeated at once, though the count is the same.

## Why it must be so
A memory that fades fast at first and slower later gains most from being refreshed when it has faded somewhat, but not too far. How far is too far depends on how long it must last after. These are properties of a finite memory that loses what it holds over time and is strengthened by retrieval, found with facts and words, not music. So they hold for music not yet written.

## The one cause (rule 11)
The same listener: a learner with finite memory whose knowledge only grows. What it has learned is not undone within a hearing, but its hold on what it has learned weakens with time. That hold is best refreshed on a schedule set by how long the learner must keep it. This is the first page to give the learner a fading hold alongside its growing knowledge, and the two are meant to sit together.
