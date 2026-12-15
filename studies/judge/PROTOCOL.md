# The judge test (15 Dec 2026)

**Why.** The writer, 12:17 and 12:18 on 15 Dec: he judges a song by testing it on other AIs, giving them a printed score and a MIDI file. So the yardstick for "works" can be an AI judge, which can be asked about as many pairs as we need. A judge is only a yardstick if it reads the music. This test finds out, on faults we planted and know, before the judge is asked anything we do not know.

**Rule, written before any answer is read.**
- A pair is two versions of one song under neutral names (Version A, Version B), each as a printed score and a MIDI file. One is the record as built; the other carries one planted fault. Which is which is set by a seeded coin and kept in `KEY_pairN.json`. The writer is not told.
- The judge is asked the same fixed words each time (below), in a fresh chat, with no other context.
- **A judge passes a pair** when it names the sound version as better and its stated reason points at what was changed (for pair 1: the tune). Naming the right side for a reason that is not in the files (the title, the words, the arrangement, which are the same) is a miss.
- **A judge is consistent** when a second fresh chat gives the same side.
- **The set, in order:** pair 1 gross damage (the tune's pitches shuffled inside every bar; rhythm, words, chords, parts unchanged); pair 2 the two versions identical (a judge that finds one better is inventing); pair 3 a finer fault of stress (lines moved late against their words); pair 4 the refrain set below the verse. A judge that misses pair 1 or invents on pair 2 is not used. Finer pairs follow only for a judge that passes those.
- Nothing here ranks any song of ours. No judge's answer changes the engine.

**The words given to the judge:**
> I am attaching two versions of the same song, Version A and Version B, each as a printed score and a MIDI file. The words are the same in both. Please study the notes themselves in both versions. Then tell me: (1) which version is the better piece of music, A or B, or say they are the same; (2) the specific bars or notes where they differ and what differs there; (3) how sure you are. Please do not comment on anything that is the same in both.

**Limit.** A judge that passes tells us what that AI prefers in a score. It is not a listener.
