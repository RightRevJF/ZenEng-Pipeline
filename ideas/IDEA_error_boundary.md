# IDEA_error_boundary: a new event begins where the listener is suddenly more wrong than it has been all along (research vectors, second field, 24 Dec 11:00 ET)

## The source, and how much of it I read
- **Zacks, Speer, Swallow, Braver and Reynolds (2007)**, "Event perception: a mind/brain perspective", *Psychological Bulletin* 133, 273–293. Read in its abstract and in excerpts from the open manuscript (PMC), not in full.
  - People perceive activity as discrete events.
  - The boundaries between events arise from ongoing perceptual processing, and they regulate attention and memory.
  - Perception runs on *predictions*. A **perceptual prediction error** is computed continually, and its sudden rise is what marks a boundary.
- **Kurby and Zacks (2008)**, "Segmentation in the perception and memory of events", *Trends in Cognitive Sciences* (open copy), read in excerpts.
  - Event Segmentation Theory holds that perceptual systems segment activity into events as a side effect of trying to anticipate what comes next.
  - Most of the time an **event model** of "what is happening now" is held stable and robust to momentary changes.
  - A **transient increase in error** makes the model update, and that cascade is felt as the experience that a new event has begun.
  - Events are segmented at several timescales at once and grouped in a hierarchy.
- **Zacks, Kurby, Eisenberg and Haroutunian (2011)**, prediction error at segmentation in naturalistic events: abstract and an excerpt only.

## The idea in three plain sentences
A listener carries a model of what the music is doing now (where it sits, how fast it moves, what it is made of) and holds that model still through small surprises. It throws the model away and starts a new one only when a single moment is more wrong than everything the model got wrong before, and that moment is where a new section of the song begins. So a song's sections can be found from its notes as the places where the listener is forced to start again: change, not repetition, is what cuts the stream.

## One mathematical object
- At note t, a feature vector x_t from the notes, say (pitch in scale steps, note length in beats), each in its own units.
- The **event model** m is the mean of x over the notes since the last boundary. The **error** at note t is e_t = |x_t − m_{t−1}|, measured in each feature's own scale.
- **A boundary falls at note t** when, from the event's third note on, e_t is greater than the *sum* of every error the current model has made so far.
  - The moment is wronger than the whole event before it. There is no threshold and no constant: the event is its own yardstick.
  - At a boundary the model restarts from x_t. The old model is put away as a finished episode.
- **Hierarchy:** run the same rule on the line means instead of the notes to find larger events.

## One made-up example, by hand
- Eight notes, pitches 2, 3, 2, 3 | 7, 8, 7, 8, all one beat; one feature, pitch.
  - Note 2: e = |3 − 2| = 1. This is the model's first error; the sum is 1, and m becomes 2.5.
  - Note 3: e = |2 − 2.5| = 0.5, not over 1. Sum 1.5; m = 2.33.
  - Note 4: e = |3 − 2.33| = 0.67, not over 1.5. Sum 2.17; m = 2.5.
  - Note 5: e = |7 − 2.5| = **4.5, over 2.17: a boundary.** A new model starts at 7.
  - Notes 6 to 8: errors 1, 0.5 and 0.67. The sum grows and no boundary falls.
- **The section is found at note 5,** with nothing told.
- Change the second half to 3, 2, 3, 2 and no boundary ever falls: the same model holds the whole stretch, and the song has one event.

## Why it must be so
A listener with a small memory cannot keep a model of everything heard. It must hold one model and decide when that model has stopped being worth holding. It cannot know a model has failed until the evidence against it outweighs the evidence it has been right, and the evidence against it can arrive only *after* the change. So the decision falls at the first moment the new matter has outweighed the old: a revision by what comes after, as my one cause says.

**Joining:** a boundary of this kind is the moment of *commit* in JOB_B_open_load. It is when the open group of "what is happening now" is closed and its slot freed. The paragraph reset (IDEA_reset) is the one feature, pitch peaks, in which this rule is easiest to hear.

## What it says that our present equations cannot say
Form in our set is told, not found. The reader of sections from repetition failed its coding check (19 Dec), because made-up verses repeat their own lines. This reader cuts by **change**, online, with the event as its own yardstick, so it does not need a line to come back in order to find where a section starts. It gives the commit rule of JOB_B a second source besides lengthened notes and silences: the note that the current model could least have expected.
