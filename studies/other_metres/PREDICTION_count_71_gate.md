# Why song 71's builds sit far from the kept 6/8 songs on the joint gate: a count, the rule

28 November 2026, 16:16 ET. Asked by the songwriting session (16:15 ET). Song 71 (6/8 folk) was run once and missed: no build passed the joint gate (pool 0); song 69 passed with a pool of 10, at the floor. Both are spent; I read their run records (`songs/p81/lyric71.run.song.json`, `songs/p79/lyric69.run.song.json`) at the songwriting session's word and run neither.

**Said first, a fault of order:** while writing the reader I ran it on the two records to see whether it reproduces the recorded pick distances (it does, exactly: 3.716 and 3.563), and it printed the split by reading. So I have seen part (1) below before this file was committed. No mark below is set on it; parts (2) and (3) I have not seen.

**What is counted (no run of either song):**
1. **The split.** Each pick's squared distance from the kept 6/8 folk songs, by reading (the reading's z times its weighted z, over the whole), with each reading's value and the kept mean. Only the picks are in the records (the builds are not), so this is the pick, and the builds' quartiles are quoted from the record.
2. **Is it the whole song against one stanza?** The kept rows are tunes; a run song is three verses and choruses, and "bars on a figure (or rhythm) already sung" count every bar of verse 2 as already sung. So: the same distance with the pick read **one section at a time** (each verse, chorus and bridge by itself), and on verse 1 with chorus 1 only. And the kept tunes' own lengths in bars (from the table's rows or its source counts), against the songs' sung bars.
3. **The form of the lyric against the package:** the same split on the seen 6/8 lyrics' picks I hold under the same package (songs 52, 61, 50, 49, 58 from RESULT_261's engine checks), whole and by section.

**Marks (a description that decides what is proposed, no form here):**
- **If two readings or fewer carry 70 in 100 or more of song 71's pick's squared distance, and read one section at a time the pick's median distance is inside the gate (3.574), the cause is the measure:** a strophic song read whole against single tunes. Then the proposal is that the 6/8 folk judge reads a build by section, as the pop 3/4 marks already read K6, with its own rule and fresh lyrics.
- If by section the pick is still outside, the cause is in the notes (the package or the lyric's form), and part 3 says which: the seen lyrics inside and song 71 outside points at its form (common metre, a chorus of the same lines).

## What I expect
Having seen part 1: the repeat readings carry it. Not seen: I expect the by-section distances to come inside the gate for both songs, and the kept tunes to be much shorter than a run song.
