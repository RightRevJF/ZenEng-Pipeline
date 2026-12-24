# IDEA_short_last: the stanza ends on a short line and a held silence (research vectors, reading day, 23 Dec 18:05 ET)

**Caution (the maintainer, 24 Dec 12:14, at the writer's ask):** kept as *how a listener finds a boundary*, this is understanding. Turned into *end each stanza on a short line*, it is a rule, and rules are what the writer means by an emulation machine. Its evidence is what folk verse does, and σ is a sum of two terms chosen by hand; IDEA_evidence_adds gives the principled way to combine such cues.

## The source, and how much of it I read
- **Blumenfeld, "Long-last in language, short-last in verse"** (AMP 2015 abstract, UBC, open): read in a fetched summary of the abstract.
  - **The paradox:** in language the heavy part goes last ("the good, the bad, and the ugly"). In verse the order flips, and shorter lines come last in couplets and stanzas, as in "Amazing grace!".
  - **The folk quatrain:** Hayes and MacEachern (1996) and Kiparsky (2006) found folk verse strongly prefers couplets whose second line is equal or shorter, and quatrains whose last line is shortest. They call the preference *Saliency*.
  - **The experiment:** listeners rated lines for smoothness. Rhythmic lines scored higher (F(1,1918) = 112.3), and lines ending in shorter words scored higher (F = 60.9). The two interact (F = 10.2): when rhythm sets up a template, listeners prefer a final empty beat or a final short word.
  - **His account:** verse has a layer that language lacks (lines and stanzas), and the layer must be signalled. A short last line puts more distance between line ends across a stanza boundary than within a stanza. Together with the pull for lines to share one shape (*Parallelism*), short-last is the only structure that does both.
  - **A check he reports:** in verse with metre but no fixed line length, and in unmetred texts, the effect is absent.
- Hayes and MacEachern (1996) and Kiparsky (2006) themselves: not read.

## The idea in three plain sentences
Sentences save the heavy part for last, but stanzas do the opposite: in folk verse across traditions the last line of a quatrain is the shortest, and the beats it leaves empty are a held silence that tells the ear that a stanza has ended. In a song the same silence can be read from the notes, as the shortest line in sounding beats with the most empty beats before the next line begins, and **the stanza's end is found there**, not told. So a song has two arrows at two sizes that point opposite ways: weight grows within the sentence (IDEA_end_weight), and the stanza shrinks at its close; played backwards, each stanza would open with a gap and a stub of a line, which no folk singer does.

## One mathematical object
- For each line i: its sounding length s_i in beats, and its empty tail e_i, the beats from its last note's end to the next line's first onset.
- **Stanza ends found:** a line i closes a stanza when its *saliency* is the largest in its neighbourhood,
  - σ_i = (e_i − ē) / ē + (s̄ − s_i) / s̄;
  - this counts how much shorter than the mean the line is, plus how much longer than the mean its silence is;
  - "the largest in its neighbourhood" means against the lines on each side, so no section is given.
- **The stanza's arrow:** over the stanzas so found, the mean of (s_first − s_last) / s̄.
  - Positive when stanzas shrink at their close.
  - Turning the line order round makes the first line the last, and the sign turns.

## One made-up example, by hand
- Eight lines of 4, 4, 4, 3 | 4, 4, 4, 3 sounding beats, each followed by an empty tail of 0, 0, 0, 1 | 0, 0, 0, 1 beats, in a bar of four.
  - The means are s̄ = 3.75 and ē = 0.25.
  - **For lines 4 and 8:** σ = (1 − 0.25)/0.25 + (3.75 − 3)/3.75 = 3.0 + 0.2 = **3.2**.
  - **For the full lines:** σ = (0 − 0.25)/0.25 + (3.75 − 4)/3.75 = −1.0 − 0.07 = **−1.07**.
- So the stanza ends are found at lines 4 and 8, where the hymn-maker put them.
- **The stanza's arrow** is (4 − 3)/3.75 = **+0.27** for each stanza.
- Backwards the lines run 3, 4, 4, 4 | 3, 4, 4, 4. The silences still mark the ends: they fall before lines 1 and 5 (the tails are now heads), so in line order they close the stanzas 3 4 4 4 and 3 4 4 4. The arrow is (3 − 4)/3.75 = **−0.27**: every stanza opens with its stub.

## Why it must be so
A listener must decide where a unit ends, and a decision made at the end cannot be repaired from inside the unit, because nothing in it comes after. When lines share one shape (and a listener learns that shape and expects it again), the surest sign of an end is a gap the expected shape would have filled. **Silence where a beat was due is a signal that no continuation of the line can produce.** So a stanza ends short and silent, whatever the language or the music, by the same cause as IDEA_strict_end: commit early, revise only forward, and make the boundary certain. Inside a sentence, where no stanza boundary is being signalled, the other half of the cause (commit the frame early) wins, and the heavy member goes last. **The paradox is one cause acting at two sizes.**

## What it says that our present equations cannot say
The set reads a rest as nothing (rests make no units, and T7 holds the reading of silence exact). It is told where sections are, and cannot find them without being told (19 Dec). Here the silence at a line's end is the strongest single mark of form, and the sections are found from it. The page also shows what the 23 Dec theorems leave open: an arrow can be a property of the *sizes* of lines and of the gaps between them, at two levels with opposite signs, chosen by the maker to signal where one stanza ends and the next begins.
