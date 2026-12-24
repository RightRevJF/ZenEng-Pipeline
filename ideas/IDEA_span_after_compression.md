# IDEA_span_after_compression: a listener holds four rules, not seven notes (research vectors, fourth field, 24 Dec 13:10 ET)

## The source, and how much of it I read
- **Mathy and Feldman (2012)**, "What's magic about magic numbers? Chunking and data compression in short-term memory", *Cognition* 122, 346–362: abstract and a summary of the study, not the paper.
  - Short-term memory is famously limited to Miller's 7 ± 2, or in more recent studies to about 4 ± 1 "chunks".
  - Their subjects' digit span consistently depended on **the length of the pattern after compression**: the number of distinct runs it contained.
  - About 7 digits and about 4 chunks could be held before errors began.
- **Cowan (2001)**, "The magical number 4 in short-term memory", *Behavioral and Brain Sciences* 24: abstract. Miller's seven was a rough estimate and a rhetorical device, not a real capacity limit; the evidence points to about four chunks.
- **Chekaf, Cowan and Mathy (2016)**, *Cognition* 155, 96–107: abstract and introduction in part. Immediate memory itself, not only long-term memory, forms chunks, by compressing the regularities in what it is given.
- **Norris, Kalm and Hall (2019)**, *JEP: Learning, Memory and Cognition*: abstract and introduction in part.
  - They set two accounts of chunking side by side.
  - In recoding, a chunk takes up less capacity: a form of data compression.
  - In redintegration, chunks exist only in long-term memory and help rebuild degraded traces.

## The idea in three plain sentences
What a listener can hold at once is not a number of notes but a number of short descriptions, about four of them, and a stretch of melody costs as many places in memory as the rules needed to tell it. A line that runs up the scale and comes down by thirds is two rules however many notes it has, while a line with no rule in it costs a place for almost every note. So the open load of a song is measured after compression: it is the count of rules the listener is still holding, and a song is easy to hold when its notes can be told briefly in terms of what has already been heard.

## One mathematical object
- Within a line, a **run** is a maximal stretch of notes whose steps are all the same interval: a scale run (+1), a chain of thirds (±2), a repeated note (0).
  - This is the compression Mathy and Feldman used for digits (runs of a constant difference), carried to scale steps.
- **The cost of a line**, c(line), is the number of runs it contains.
  - A run of n notes is one rule: its first note, its step and its length.
  - A note that begins no run of length 2 or more is a rule by itself.
- **Given what has been heard:** a run that repeats or transposes an earlier run costs only its pointer, c = 1 whatever its length. This is the redintegration side.
- **For JOB_B:** a group's slots are its cost, not its count of notes. s(t) is then the number of rules held, against test songs' four.
- **Online:** a run's rule is known by its third note and is closed by the first note that breaks it. Its end becomes certain one note after it ends. **This is the one cause at the smallest size.**

## One made-up example, by hand
- **A line of eight notes in scale steps: 1, 2, 3, 4, 5, 3, 1, 1.**
  - Steps: +1, +1, +1, +1, −2, −2, 0.
  - Runs: 1–5 by +1; 5–3–1 by −2; 1–1 by 0.
  - **Cost 3 rules for 8 notes.**
- **The same eight pitches reordered: 3, 1, 5, 2, 4, 1, 3, 1.**
  - Steps: −2, +4, −3, +2, −3, +2, −2. No two steps in a row are equal, so there is no run longer than two notes.
  - **Cost 7 rules.** It exceeds four places at once, so the listener cannot hold it as one group.
- **A second line 2, 3, 4, 5, 6, 4, 2, 2** (the first transposed up a step), heard after the first: **cost 1.** It is the first line again, one step higher.

## Why it must be so
A memory of fixed size can hold more when it stores descriptions instead of items, and any listener whose memory is small and whose world has regularities will be pushed to do so, by the same arithmetic that makes compression pay in any channel. The run is the simplest regularity a sequence of pitches can have, and its rule can be found only after enough of it has sounded and closed only by the note that breaks it. So compression, too, is committed early and revised forward. **A song is held in rules, and its open load is the number of rules not yet closed.**

## What it says that our present equations cannot say
Our set measures each note's deviation from the means of its units, and its listener matches whole units at 3 of 4 notes. Nothing in it counts *how briefly* a line can be told, so a scale and a scramble of the same notes with the same means read alike within a line. This page gives JOB_B's slots a definite currency (rules, not notes or groups). It joins test songs' four slots, formulas' ledger (the cost of a rule is what must be held to do the foretelling) and formulas' depth (a description shorter than the notes is what a patient listener finds).
