# IDEA_the_template: a phrase that comes back changed teaches the listener where it may change (research vectors, fourth field, 24 Dec 13:35 ET)

## The source, and how much of it I read
- **Gobet and Simon (1996)**, "Templates in chess memory: a mechanism for recalling several boards", *Cognitive Psychology* 31, 1–40: abstract and keywords, and the opening pages of an open copy.
  - The question: to what extent is skilled memory limited by short-term memory's few chunks?
  - Their results called for a revision of the Chase–Simon chunking theory.
- **Gobet and Simon's reply to Holding** (Brunel open copy), and **Gobet and colleagues on imagery and chunks** (*Memory & Cognition* 36; open copy): excerpts.
  - Chunks that recur often evolve into more complex structures, called **templates**. A template has a **core** like a chunk, and **slots**: places where variables can be filled in rapidly, at about 250 ms a slot.
  - The template theory places no limit on the size of chunks.
- **Jackson, Gobet and colleagues (ICCM 2001)**: an excerpt. The relation of performance to chunk size followed power functions, as the template theory predicts, and was simulated in CHREST (Chunk Hierarchy and REtrieval STructures).
- **The CHREST entry** (Wikipedia): templates, or schemas, form when chunks adapt to recurring patterns, and each has slots where values can be slotted in.

## The idea in three plain sentences
When a phrase the listener knows comes back with one place changed, the listener does not store a second phrase: it turns the first into a frame with an open place, a template, which the change itself has taught it. From then on, any return that keeps the frame and changes only that place costs the listener almost nothing, the frame as one rule and the new value as one quick fill. A change that breaks the frame in several places teaches no template, and costs as much as a new phrase.

## One mathematical object
- Let A be a phrase held as a chunk: a sequence of runs, as in IDEA_span_after_compression.
- **A return B is compared with A place by place.** k(B, A) is the number of places in which B differs from A: runs whose step, length or starting note changes.
- **The template rule, online:**
  - If k = 0, B costs **1** (a pointer to A).
  - If k = 1 and no template exists yet, B costs **2** (A's pointer and the one new value), and the place that changed becomes a slot. **A becomes a template, A[·].**
  - Once A[·] exists, any B that differs from A only at that slot costs **1 + ε**: the template, plus a fill of about a quarter of a second (Gobet's figure), with ε ≪ 1 rule.
  - If k ≥ 2 (or the change falls outside the slot), B costs **1 + k** at least, and no template is learned from it.
- **For JOB_B:** the slots held by a varied return are its cost by this rule, not its notes.

## One made-up example, by hand
- **A = 1 2 3 4 5 3 1 1:** three runs, (1→5 by +1), (5→1 by −2), (1→1 by 0).
- **A′ = 1 2 3 4 5 4 3 3:** the second run's step is now −1, not −2. So k = 1: **cost 2.** A becomes the template A[·], its slot the step of the second run.
- **A″ = 1 2 3 4 5 2 −1 −1:** the slot filled with −3. **Cost 1 + ε.**
- **A slipped instead = 1 2 4 4 5 3 2 1:** the first run is broken (+1, +2, 0, +1) and the second run's step changes. Here k ≥ 3, so it **costs at least 4** and leaves no template.
- The order the listener met them in counts: A, A′, A″ costs 1 + 2 + (1 + ε). Hearing A″ before A′ costs 1 + 2 + 2, because the slot is learned only once a change has shown where it is.

## Why it must be so
A small memory grows by storing what recurs, and the cheapest store for things that recur with one difference is a frame with that difference left open. A frame can be learned only after the difference has been *seen* once: the first variation teaches the slot, and only later ones are cheap. That is learning that runs one way. **It is also my one cause at the size of a phrase:** the listener commits to the phrase as a template only when a return has shown it which place is free, and revises the frame only by what comes after.

## What it says that our present equations cannot say
The record holds a gap: a varied return is paid only as shape (19 Dec), and "heard before, and changed" has no term. Two candidates were debated, my V (paid only if taken up) and the formulas window's distance stream (paid for coming back to course). This page gives a third, in memory's own terms: **a variation is cheap when it fills a slot that an earlier variation opened, and dear when it breaks the frame.** So A A′ A″ (one place changing) is cheaper than A B C, and cheaper than A with slips, without any weight set by hand. The cost is in rules, so it joins test songs' slots and formulas' "held".
