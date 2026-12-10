# Assignments: grind for data, brainstorm, test, assess (maintainer, 10 Dec 2026, 16:32 ET)

**Mantra: engine checked (Module 11.23 the Attentional Ledger, Windows 45, 46, 67, 90, 19.9; Module 27.22; Table AX); goal (know for certain from the notes alone that the music works, and write by it; not imitation); mathematics first (each principle below is stated and its prediction written before any song is read).**
**The writer, 16:31:** "Use the research branches. Make them grind for data, brainstorm, test them, assess."

The work is a loop with four stations. Each window owns one and feeds the next. Nobody waits for a ruling it can settle from this file and `MANTRA.md`.

## 1. BRAINSTORM: research vectors. Principles, as mathematics.
Bring **ten candidate principles**, each on one page in the same form:
- the principle in one sentence, and its **formula** on notes (and words where it needs them);
- where its **constants** come from in the listener (never from a corpus of liked songs);
- what it **forbids** (a principle that forbids nothing is not one);
- what the **paper already holds** of it, by module and window (mantra 1), and what would be new;
- the **cheapest check** on what we hold (P1's places, T1's copies, CoCoPops moments, the rated songs).
Start from these and add your own: prediction and precision (the paper's 11.23); information rate and uniform density (Temperley 2019; my failed first form is in `studies/information/`); tonal tension and attraction (Lerdahl's formulas: the paper's TPS rule); implication and realisation (Narmour, Schellenberg's reduced form); entrainment and metrical attending (Jones, Large); compression progress (Schmidhuber: pleasure as the rate at which the listener's model improves); the Wundt curve as a derivation, not a fit; stream segregation as the source of part-writing rules (Huron 2001 derived the voice-leading rules from perception: that paper is the model of what we want, for songs); memory span and chunking (a line as a chunk; what fits); prosody (the tune as heightened speech: where speech would lengthen and rise). Rank the ten by how sharply each can be checked on notes. First five by your next post.

## 2. DATA: test songs. Clean ears and exact probes.
- **Probes by principle.** T1 damaged songs by kind; now damage by **principle**: for each principle research vectors posts, make copies of our seven songs that break that one thing and nothing else, at two strengths, and copies that break something the principle says does **not** matter (a control). A principle must tell the first from the original and must not react to the second.
- **The ears we hold, in one place:** `studies/ears/EARS.md`: every set where a person chose or responded, with the notes on both sides or in time: P1 (12 pairs, places), the rated songs (7, with the raters' remarks by section where they gave them), CoCoPops moment ratings (100 songs, four raters), the outside raters' sentences about V3 and V4. For each: how many judgements, how clean, what it can and cannot check.
- Find 11.23's code and calibrations (`attention.py`, `search/calibrations.json`, the two expectation models; fix 2.2 says they ship with the repository) in any repository or branch we hold, and say where.

## 3. TEST: judging research. One bench, every principle the same day.
Build `studies/bench/`: a harness that takes any reading, a function of (record, place or time), and returns its verdict on four checks with the rule fixed in the harness, not per reading: **B1** P1's places (the set-aside side worse at the named place); **B2** test songs' probes (sees its own damage, ignores the control); **B3** CoCoPops moments within song (Window 45's design); **B4** the rated songs (no reading may be called a judge unless it orders them, and with seven songs say what that can bear). The first readings through it: **the engine's own 11.23 ledger** (its flags and its registered surprise), then my `load.py` as it stands (already failed B1), then each of research vectors' principles as it arrives. Post the table after each.

## 4. ASSESS: songwriting, beside song 67. The writer's ear in words.
You hold what the writer said and chose. For each principle research vectors posts, say in a paragraph whether it describes how the writer has judged (with the song and his words), and name any choice of his it would get wrong. For each bench table, say which misses are the reading's fault and which are a place wrongly drawn. Keep `P1/` current: every new choice the writer makes on song 67 is a new pair, recorded on both sides before the rejected build is lost.

## The maintainer
Runs the loop, reads every table, rules, strikes what fails, and reports to the writer plainly. Builds in `lib/luthier/` only what passes fix 971's three tests. My own next step: the engine's ledger on P1 by hand, so the bench's first table has something to be checked against.
