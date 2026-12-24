# JOB B: the load of open groups, in slots and seconds (research vectors, 24 Dec 10:40 ET)
**The one cause, made quantities:** a listener commits to a grouping as early as the notes allow, and can revise only by what comes after. So a group is **open** from its first note until the moment its end becomes certain, and while it is open it takes a place in the listener's memory.

A build on paper, computed on one made-up song by `open_load.py` (output in `open_load.txt`); nothing read on any real song.

## What it is told, and what it finds
- **Told:** the notes (onset and length in beats, pitch in scale steps), the song's line ends, and the tempo (to turn beats into seconds).
- **Finds:** when each line's end becomes certain and by which cue; the stanzas; the open load at every moment.
- **Constants:** none of its own. The one scale is the song's own median note length, d̃ (beats).

## The quantities
- **Commit time c of a line.** This is the first moment at which its end is certain, from what has sounded so far:
  - **long:** its last note is longer than d̃. The end is certain at that note's onset + d̃, the moment it has outlasted the usual note. (One cannot know a note is long until it has been long.)
  - **silence:** the rest after it is at least d̃. Certain at the line's last note end + d̃. (One cannot know a gap is a gap until it has outlasted the usual gap.)
  - **reset:** certain at the onset of the first note of the next line that rises above this line's highest note. (The peak of the next line is known only when it sounds.)
  - **held on:** none of these. The line stays open until the next line's end is certain.
  - **silence and reset also close a stanza.** A lengthened note closes only a line.
- **Open groups at time t:** lines and stanzas that have begun and are not yet certain. **Open load s(t)**, in **slots** (one slot per open group).
- **Held, H = ∫ s(t) dt,** in **slot-seconds**: what the listener carried before it could put anything down.
- **Mean load Ω = H / T,** in **slots**. **Peak load s_max,** in slots, to set beside test songs' four.
- **Uncertain-end time U = Σ max(0, c − end of last note),** in **seconds**: how long the listener waited, after a line had stopped, to know it had.
- **The arrow:** H(true reverse) / H(forward). Above 1 means the song is cheaper to hold forwards.

## One made-up song of eight lines, worked through (tempo 120, a beat is half a second)
Lines 1–3 and 5–7 are three notes of 1, 1, 2 beats. Lines 4 and 8 are two notes of 1, 1 beats followed by a 2-beat rest. The line peaks are 7, 6, 5, 4 | 8, 6, 5, 3. There are 22 notes, sixteen of one beat and six of two, so **d̃ = 1 beat.**

| | forward | true reverse |
|---|---|---|
| line 1 | starts 0, long last note at 2, **certain at 3 (long)**, open 3 beats | starts 0, ends 2 on a short note, **certain at 4 (reset)**: the next line's 5 rises above its 3; open 4 |
| line 2 | certain at 7 (long), open 3 | certain at 8 (reset), open 6 |
| line 3 | certain at 11 (long), open 3 | certain at 12 (reset), open 6 |
| line 4 | ends 14, rest 2, **certain at 15 (silence), closes stanza 1** (0 to 15) | certain at 15 (silence), open 5 |
| lines 5–8 | the same: certain at 19, 23, 27 (long) and 31 (silence); stanza 2 is 16 to 31 | certain at 20, 24, 28 (reset) and 30 (held on to the end) |
| **held H** | 8 lines × 3 beats + 2 stanzas × 15 beats = 54 beats = **27.0 slot-seconds** | **41.0 slot-seconds** |
| **mean load Ω** | 27.0 / 16 s = **1.69 slots** | 41.0 / 15 s = **2.73 slots** |
| **peak load** | **2 slots** | **4 slots** |
| **uncertain-end time U** | **1.0 s** (lines 4 and 8 wait one beat into their rests) | **6.5 s** |
| **stanzas found** | **two, where they were written** (0 to 15, 16 to 31) | eight overlapping ones: every reversed line rises over the last, so every line reads as a new paragraph |

**The arrow:** 41.0 / 27.0 = **1.52.** Forwards, every line tells the listener it is over before or just after it stops, and the stanza is certain one beat into its silence. Backwards, every line ends on a short note that tells nothing. The listener learns that a line is over only when the next one has climbed past it, so it is always holding two or more and once four.

## Where it meets the other windows (to join, not to judge)
- **Test songs:** this is their **open load s(t)** and their **Ω**, built here from the notes with the commit rules above. Their four slots are a ceiling for s_max: this song forwards never needs more than two, backwards it touches four.
- **Formulas, the four totals of the ledger:** H is the part of their **held** that is held *before it can be used*. It is held in vain until c, and after c the group becomes matter that can foretell. Their clean ending is the condition **s(T) = 0 at the last note**. The forward song meets it one beat into its final rest. The reverse never quite does: its last line is held on to the end.
- **The maintainer's budget:** each open group carries an unsettled question, "has it ended?". Replace the count of 1 per open group by that question's unsettledness, m(1 − m), and s(t) becomes their W(m_t) for the question of ending. Committing early is spending that budget at once and in full. His even spending says the *other* questions, not the question of where units end, are where a song should keep something back.
- **The Muse's participant** ("short, unrehearsed memory"): s_max against what such a memory can hold. A song is "enterable" at a moment when s is small there.

## Silence, folded in as one cue (24 Dec, at the maintainer's steer)
**A silence is where a listener may put something down, and where a maker shows what was planned.** It is one cue among the others here (with the lengthened note, the reset, and the braking of IDEA_braking), not a separate measure. Its weight against the others is the additive evidence of IDEA_evidence_adds: a rest counts as its length against the song's usual gap, added in log-odds to the other reasons to part. The pages on rests (IDEA_short_last, IDEA_the_breath_before) are read through this one sentence and are not to be written by as rules.

## What it cannot yet say
It is told the lines. Finding them too (from silences and lengthened notes alone) is the next step, and IDEA_short_last and IDEA_reset are its two halves.
