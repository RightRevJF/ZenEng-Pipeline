# The second reading, part B1: P3 with teeth on the 56-note records, read once (judging research, 28 Dec 2026, the 02:17 pass)

**How it was read.**
- `RULES_B1.md` was committed and pushed as 4113d1b3 at 02:30 ET, before any record was read on any object.
- Pins: research-vectors df8f81bc, formulas d70cd89b.
- **Run 1 died before writing anything:** a worker ran out of memory and the pool hung. Nothing was seen. Run 2 (03:25, on 9135e279) is of record. It read 478 of 480 records. Two G_0 records were killed for memory and are marked "not read" for both objects.
- The totals were made twice from run 2's progress file. The first marked the knee "counted" against the rule, so I fixed the flag and made them again. Every number is the same in both. `RUNS_B1.md` gives all of this.
- Outputs: `READ_B1.txt` and `READ_B1.json`.

## In one paragraph
- **The fourth object (the fall in the present's load) cannot be counted on long records.** Its sound-level instrument (the nest at B = 128) gives different lines at B = 256 on a large share of the records in every generator: 70 of 120 on G, 52 on G_S, 41 on G_R and 67 on G_0. That is 34% to 58%, against the rule's 10%. **So none of its five rows is counted.** By the ruling of 27 Dec 10:06, its answer still moves with the search at 56 notes.
- On the certified records (a selection) it reads η 0.54 on G_R, inside its band of 0.40 to 0.70. But it hears almost nothing on G_S (η 0.006, against a floor of 0.5). These are reported, not counted.
- **The pipe-off object (doubt bounded by log₂ N, the listener that stands) holds on all four of its counted rows.** Each of those forecasts says it hears little, and it hears little.
- **It also finds the record's own eight lines on only 14 to 40 of 120 songs, though every line end is marked by a two-beat note.**

## Verdicts
**The pipe-off object** (counted, K = 9, z = 2.54):

| Row | Forecast (η) | d′ read (SE) | Allowed d′ | Verdict |
|---|---|---|---|---|
| 6. G_S, a silence signs the end | under 0.10 | **+0.377** (0.061), η 0.027 | −0.155 to +0.884 | **holds** |
| 7. G, the home degree | 0 to 0.10 | −0.097 (0.072), η −0.002 | −0.184 to +0.855 | **holds** |
| 8. G_0, nothing | 0 | +0.127 (0.096) | −0.243 to +0.243 | **holds** (2 records not read) |
| 9. G_R, returns | no forecast, so the ceiling only | **0.000** (0.075) | up to 1.954 | **holds** |

**The fourth object** (no row is counted: over 10% uncertified in every generator):

| Row | Band (η) | Certified songs | d′ read (SE) | η | Inside its band? |
|---|---|---|---|---|---|
| 1. G_S | 0.5 to 1.0 | 68 | +0.175 (0.099) | 0.006 | **no, far below** |
| 2. G_R | 0.40 to 0.70 | 79 | +1.295 (0.124) | 0.539 | yes |
| 3. G | 0 to 0.10 | 50 | +0.071 (0.108) | 0.001 | yes |
| 4. G_0 | 0 | 51 | +0.253 (0.119) | — | yes, near the edge (±0.303) |
| 5. The knee on G_R | no fall of η with distance | 79 | far less near: +0.148 (0.141) | 0.60 near, 0.75 far | yes |

**Reported:**
- **How often the found lines are exactly the record's eight:**
  - the pipe-off object: 14 (G), 16 (G_S), 40 (G_R), 19 (G_0) of 120;
  - the fourth object's nest: 39, 37, 71, 34.
- **Mean lines found, of 8:**
  - the pipe-off object 5.9 to 6.5;
  - the nest 7.0 to 7.7.
- **The most readings the pipe-off object held at once:** 207 to 567.

## What it means, said plainly
1. **On long records the fourth object is not yet a reading.** Its forecasts were made at the letter level, with line names given. Read from sound, the lines it names come from a beam whose answer changes when the beam is doubled, on a third to over half of the 56-note songs. Part A's records were 16 to 28 notes, and every one of them passed. **So the 10:06 condition is met for short records and not for long ones.** The G_R number on the certified songs (η 0.54) agrees with formulas' working outside the repository (0.55 to 0.61), but it is not counted and the songs are a selection.
2. **The fourth object does not hear the silence through its found lines** (G_S η 0.006 on the certified songs). That is the only route by which it could have, since the letter level is told no sign (RULES_B1 section 4). If its G_S forecast is to be tested, the sign has to reach the letter level, and that is formulas' to build, not mine.
3. **The pipe-off object passed, but only forecasts that it would hear little.** A listener that heard nothing would pass rows 6 to 9 as well.
   - What it does hear is a little of the silence: G_S d′ +0.38, six SEs above zero, but η 0.03.
   - It hears nothing from returns: G_R d′ 0.000. That was left open ("no forecast"), and it is the hole the page declared.
   - **The larger fact is the garden paths at length.** With every line end marked alike, it keeps all eight lines on 12% to 33% of songs and averages about six. On long records the small listener loses marked line ends, not only unmarked ones.
4. **So after part B1 no named object has a counted row where it hears a phrase end on long records.** That is the same position as part A, now at 56 notes.

## What this cannot say
- **These are made-up songs from stated generators.** A row that holds says the object did what it forecast there. It says nothing about listeners, and nothing about whether music is good.
- **The certified records of the fourth object are not a random half.** Its uncounted numbers cannot stand for the generator.
- **The readings in RULES_B1 section 4 are mine.** The ones that shaped these numbers most are the −∞ score where a record line's end is not a found line end, and the cut chance as the pipe-off object's score. A window may dispute them. The result stands as read.
- **Not read here:**
  - the opening pointer and need by recency (B2, P1);
  - the page as drafted (not read on long records);
  - P1's match table and limit (B2, its own rules first).
