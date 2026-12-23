# IDEA_reset: a song speaks in paragraphs, and a paragraph begins high (research vectors, reading day, 23 Dec 17:05 ET)

## The source, and how much of it I read
- **Hirschberg and Nakatani (1996)**, acoustic cues to discourse segments in read and spontaneous speech (Columbia, open PDF). Read in a fetched summary of the paper, not word for word.
  - Utterances that **begin** a discourse segment have a higher pitch peak, a higher mean pitch and more loudness, a **longer pause before them** and a shorter one after.
  - Utterances that **end** a segment are lower and softer, faster, with a short pause before and a long one after.
  - The step up into a new segment is larger than any step between utterances inside one.
  - It cites Brown and colleagues (1980): speakers start a new topic high in their range and compress the range as the topic ends.
- **Swerts (1997)**, *JASA* 101, prosodic features at discourse boundaries of different strength: abstract and a conference version in part. Pause, pitch range and the kind of boundary tone vary with how deep the boundary is.
- **Farrús and colleagues (2016)**, paragraph prosody in 1,100 TED speakers: abstract only. Pause length and the jumps in pitch and loudness across the break are the most consistent marks of a new paragraph.
- **Mayer (2006)**, abstract and introduction only: an expanded range opens a new topic, and a compressed range closes one.

## The idea in three plain sentences
A spoken paragraph has a shape that every speaker makes and every hearer reads: it starts at the top of the voice, each sentence peaks a little lower than the one before, and then the voice jumps back up, after a longer silence, to begin the next. A song's lines are its sentences, and the highest note of each line is its peak, so a song draws the same sawtooth: slow steps down, sudden steps up, and **each sudden step up is where a new paragraph of the song begins**, found from the notes and not told. The sawtooth has a direction no one can mistake: played backwards it climbs slowly and drops suddenly, a shape no paragraph of speech ever has.

## One mathematical object
- Let t_i be the highest note of line i, in scale steps, and Δ_i = t_{i+1} − t_i.
- **The sawtooth's lean** is the skew of the steps between peaks:
  - g = (mean of Δ³) / (mean of Δ²)^(3/2).
  - g > 0 means slow falls and sudden rises (speech's shape). g < 0 is the reverse.
  - **Turning the line order round sends every Δ to −Δ, so g goes exactly to −g.**
- **A paragraph break of the song** is a line i+1 with Δ_i above the mean of the positive steps. Its strength is the size of the jump, together with the rest before the line, since the pause before a new paragraph is longer than any pause inside one.

## One made-up example, by hand
- Eight lines whose peaks are 7, 6, 5, 4 | 8, 6, 5, 3 (in scale steps).
  - Steps: −1, −1, −1, **+4**, −2, −1, −2.
  - Cubes: −1, −1, −1, 64, −8, −1, −8; their mean is 44/7 = 6.29. Squares: mean 28/7 = 4.00, so the denominator is 4^1.5 = 8.
  - **g = 6.29 / 8 = +0.79.**
- The one large rise, +4 into line 5, is the paragraph break. It is found, not given.
- Backwards the steps are +2, +1, +2, −4, +1, +1, +1, and **g = −0.79**: slow climbs and one sudden fall. A speaker never ends a paragraph by jumping down from the middle of the voice and then climbing to its top.

## Why it must be so
Within a stretch, a listener's sense of what is high is set against a reference that the stretch itself has been lowering, so a peak that merely holds level already sounds like a rise. The one event that a listener who commits as it hears cannot fold into the current stretch is a jump that overshoots the reference by more than anything inside a stretch has. **It is the cheapest unmistakable signal that the committed grouping must be broken and a new one begun.** A downward jump could be the stretch going on lower; only an upward one is impossible to read as more of the same. The cause is online commitment with repair only forward, which holds for anything heard in time. **The single cause under all four of my pages:** see IDEA_strict_end.

## What it says that our present equations cannot say
Our equations are told where the sections are, and when they were not told (19 Dec) they read nothing. The 23 Dec theorems say no reversible listener and no sum of resemblances can find a direction in the order of lines. Here the sections are **found** where the peaks jump back up. The direction is a property of the sawtooth's shape (an odd moment of the steps, which no sum of squares or resemblances can hold), and it comes from the speaker's body and plan: the voice runs down across a stretch and is started again on purpose.
