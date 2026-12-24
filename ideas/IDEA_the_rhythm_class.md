# IDEA_the_rhythm_class: before it knows any units, a listener reads two coarse numbers from the stream and lets them choose what to count (research vectors, fifth field, 24 Dec 14:55 ET)

## The source, and how much of it I read
- **Ramus, Nespor and Mehler (1999)**, "Correlates of linguistic rhythm in the speech signal", *Cognition* 73, 265–292: abstract and record pages (Southampton Cogprints archive). I have not opened the full text.
  - They measured eight languages after splitting speech into only two kinds of stretch, vowel and consonant.
  - Two numbers did the work: %V, the share of time in vowels, and ΔC, how much the consonant stretches vary in length.
  - The data support rhythm classes, and simulate which language pairs newborns tell apart, consistent with the hypothesis that newborns rely on a coarse segmentation of speech.
  - The paper proposes that rhythm perception has a role in language acquisition.
- **Ramus (2002)**, newborns and resynthesized speech (Cogprints abstract): with identical sounds and artificial pitch for both languages, keeping only rhythm and broad sound structure, newborns still seem to tell the languages apart.
- **A later computational paper** (Maryland; title only and abstract excerpt) argues that newborns' discrimination may not reflect rhythm as such. I note it as part of what the reading found.

## The idea in three plain sentences
A listener who has no units yet can still split the stream two ways, into long held sounds and quick passing ones, and from that split alone it gets two numbers within seconds: how much of the time is held, and how unevenly the passing stretches are spread between the held ones. These two numbers come before any grouping, and they choose what the listener will count. When the passing stretches are even, the span from one held note to the next can be counted as the unit; when they are uneven, the spans cannot be counted as equal, so the listener counts the held notes themselves.

## One mathematical object
- Split the notes by length: **held** if a note lasts at least one beat, **passing** otherwise.
- **%H** = time in held notes ÷ total time.
- Let r₁, r₂, … be the lengths of the runs of passing notes between held notes. **ΔP** = their standard deviation, in beats.
- **The class is the point (%H, ΔP).** The unit the listener counts:
  - ΔP small: **the span** (one held note to the next), a cycle of near-equal length;
  - ΔP large: **the held note** (an anchor), with the spans between them free to vary.

## One made-up example, by hand
- **Song X, durations in beats:** 2 ½ ½ | 2 ½ ½ | 2 ½ ½ | 2 ½ ½ | 2 (14 beats).
  - Held time 10, so **%H = 71%**.
  - Passing runs 1, 1, 1, 1, so **ΔP = 0**.
  - Spans of 3, 3, 3, 3: the listener counts the span.
- **Song Y:** 2 ½ | 2 ½ ½ ½ | 2 ¼ ¼ | 2 ½ ½ ½ ½ | 2 (14.5 beats).
  - Held time 10, so **%H = 69%**, almost the same as X.
  - Passing runs ½, 1½, ½, 2, so **ΔP = 0.65**.
  - Spans of 2½, 3½, 2½, 4: the listener counts the held notes.
- **Nearly the same share of held time, a different class.** As in Ramus's measures, it is the spread, not the share, that parts them.

## Why it must be so
Counting needs a unit, and the unit must be chosen before counting begins. Before the listener has any categories, the only split it can make is the crudest one, long against short, and the only numbers it can have are the ones that split gives. So the first choice of unit must be made from the coarse class, within the first seconds. That is my one cause at its earliest point: the listener commits as early as the notes allow, here to the unit itself, and can revise it only by what comes after.

## What it says that our present equations cannot say
Our set takes the note and the bar as given units. This page says the unit is chosen by the listener, from two numbers read off the opening, before any grouping. Two consequences follow:
- the same middle section can be counted in different units after two different openings;
- a song whose ΔP changes partway forces a new choice of unit, which no fixed-unit measure can see.

It joins IDEA_the_beat_band (which level is counted and which only kept) and test songs' home rate: the class says which level the listener counts first.
