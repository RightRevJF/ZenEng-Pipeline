# IDEA_doorway: whatever is still open at a section's door is lost on the other side (research vectors, second field, 24 Dec 11:20 ET)

## The source, and how much of it I read
- **Radvansky and colleagues, "Walking through doorways causes forgetting"** (*Quarterly Journal of Experimental Psychology*, 2011; "Further explorations", Radvansky, Krawietz and Tamplin). Read in an open copy's opening pages and in reports of the studies (BPS Research Digest, Scientific American, Notre Dame), not in full.
  - People made more memory errors, and were slower, after passing through a doorway than after walking the same distance within one room.
  - Walking back to the room where the thing was learned did not restore it. So the effect is not a mismatch of context; it is the boundary itself.
  - The authors' **event horizon model**: a doorway is an event boundary that makes working memory update. The old event model is replaced, and what belonged to it becomes harder to reach.
  - Merely imagining walking through a door did the same (Lawrence and Peterson, reported 2015).
- **McFadyen and colleagues (2021)**, *BMC Psychology* 9:41, "Doorways do not always cause forgetting": abstract and an excerpt.
  - Across their experiments they found no reliable effect of doorways on forgetting.
  - But when working memory was loaded, memory was more open to interference after a doorway, and false alarms rose.
  - Their reading of the model: working memory is updated at boundaries, and an overloaded memory is the more easily "flushed".

## The idea in three plain sentences
When a song passes from one section to the next, the listener's working memory is cleared for the new one, and only what has already been closed and filed goes through the door. Anything still open at that moment (a line whose end was never made certain, a figure left hanging) is not carried over and cannot be finished on the other side, and the fuller the listener's memory at the door, the more is lost. So a well-made song ends each section clean, not only its last one, and what it wants to bring back later must be closed before the door, or it will come back as a stranger.

## One mathematical object
- Take the open load s(t) of JOB_B_open_load (the number of groups begun and not yet certain), and the section boundaries b_k found as in IDEA_error_boundary or IDEA_short_last.
- **Loss at a door:** λ_k = s(b_k⁻), the number of groups still open in the instant before boundary k, in **slots**.
- **The song's loss:** Λ = Σ_k λ_k, in slots. A song that ends every section clean has Λ = 0.
- **Load at the door:** the same count weighted by how full memory was, λ_k · s(b_k⁻) / 4 (test songs' four slots). This is McFadyen's finding that a loaded memory loses more at a boundary.

## One made-up example, by hand
- **The eight-line song of JOB_B, forwards:** the boundary into stanza 2 falls at beat 16. Line 4 and stanza 1 both became certain at beat 15, one beat into the rest. So s(16⁻) = 0 and **λ = 0: the listener walks through an empty door.**
- **The same song with line 4 rewritten** as four equal notes of 1 beat and no rest:
  - its last note is not long, no silence follows, and line 5's first note (pitch 7, then 8) only rises above line 4's peak of 4 at beat 16;
  - so line 4 and stanza 1 are both still open at the door: **λ = 2 slots**, and the load at the door is 2 · 2/4 = 1.
  - On the other side, line 4's end can no longer be made certain from inside stanza 1. It is lost to the new section, and stanza 1 is filed unfinished.

## Why it must be so
A listener with a small memory can keep only one model of "what is happening now". At a boundary it must replace it, and can keep of the old one only what has been made into a closed thing that can be filed. An open group is not yet a thing: it has no end, so it cannot be filed, and its end can arrive only in the old model, which is gone. Revision runs only forward (my one cause), and the door shuts off the only place where the revision could have happened. **The loss is irreversible for that reason.**

## What it says that our present equations cannot say
Our set's listener holds matter across sections and pays its returns, but it has no notion of a boundary that *wipes* working memory. So it cannot tell a section that ends clean from one that leaves things hanging at its door. Here the doorway loss joins three pages:
- formulas' clean ending, made a condition at **every** section's end, not only the song's;
- JOB_B's open load, read at the boundaries;
- the Muse's participant with "short, unrehearsed memory", for whom a door is where a thing heard once becomes "one forgetting from extinction".
