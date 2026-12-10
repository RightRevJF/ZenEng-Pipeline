# What the nines' parts do that the engine's don't, as events a writer can follow (songwriting session, 9 Dec 2026)

**Asked by:** the maintainer, 19:32. "Where does a part change its cell, at which boundaries, by how much? List it from the three nines' records, as rules a writer could follow, so the next song's arrangement is designed and not drawn."

**Read from:** the three rated records (`studies/production/rated_records/`), and for contrast 70, 76, V3 and the Gardener original (T1's paths). Each cell is a part's attacks per bar in that sung section, then the median MIDI pitch it plays at. A dot means silent. The counts come from `oh_measures.Rec` and use every attack of the part, chords counted once.

## The tables

**Song 54, "The Man Mama Prayed I'd Be"**

| part | V1 | C1 | V2 | C2 | V3 | C3 | V4 | C4 | Tag |
|---|---|---|---|---|---|---|---|---|---|
| acoustic | 5.7@62 | **7.7**@62 | 5.6@62 | **7.3**@62 | 5.7@62 | **7.0**@62 | 5.5@60 | **7.2**@59 | 6.3@59 |
| drums | 7.6@42 | 7.8@42 | 7.5@42 | 7.5@42 | 7.6@42 | 7.8@42 | 7.3@42 | 7.2@**51** | 6.7@42 |
| bass | 4.6@36 | **7.2**@38 | 4.7@36 | **6.5**@38 | 5.1@36 | **5.5**@38 | 4.9@35 | **6.1**@36 | 3.8@**31** |
| steel | 0.9@71 | 0.9@66 | 0.1@65 | 0.9@66 | 1.3@67 | 0.9@66 | 1.2@67 | 0.9@59 | 0.7@62 |
| tele | . | 1.0@70 | 1.6@69 | 0.9@69 | 0.9@71 | 0.9@69 | **.** | 0.9@71 | . |
| piano | . | . | 0.1@64 | **1.8**@66 | 0.1@64 | **1.4**@66 | 0.1@64 | **1.8**@66 | 0.2@60 |
| fiddle | . | . | . | . | **0.1@72** | 1.1@72 | 0.1@64 | 0.9@62 | **1.7**@67 |

**Song 55, "Your Yard Man"**

| part | V1 | C1 | V2 | C2 | V3 | C3 | Tag |
|---|---|---|---|---|---|---|---|
| acoustic | 5.8@64 | **7.4**@61 | 5.7@64 | **7.2**@62 | 5.8@64 | **7.3**@61 | **3.8**@61 |
| drums | 7.8@42 | 7.5@42 | 7.7@42 | 7.6@42 | 7.8@42 | 7.5@**51** | **4.2**@42 |
| bass | 5.4@38 | 5.9@40 | 4.6@38 | 5.7@37 | 5.3@38 | 5.7@38 | **2.0@33** |
| steel | 0.5@70 | 0.9@66 | 0.9@67 | 0.9@67 | 0.1@66 | 0.9@66 | 0.5@64 |
| tele | . | 0.4@68 | . | 0.5@69 | 0.7@69 | 0.6@69 | . |
| piano | . | . | . | **1.6**@66 | 0.9@64 | **1.9**@66 | 0.8@64 |
| fiddle | . | . | . | **0.5**@73 | 0.1@64 | 0.9@64 | **1.5**@72 |

**Song 52, "The Room Next Door"**

| part | V1 | C1 | V2 | C2 | V3 | Bridge | V4 | Last C |
|---|---|---|---|---|---|---|---|---|
| guitar | 5.9@57 | 5.5@57 | 5.9@57 | 5.7@57 | 5.9@57 | **0.1**@62 | 5.9@57 | 5.4@57 |
| piano | . | **1.8**@59 | 0.5@71 | 1.3@59 | . | 0.9@54 | 1.0@65 | 1.5@59 |
| bass | . | **1.8**@40 | 2.0@40 | 1.9@40 | 2.0@40 | **.** | 2.0@40 | 1.5@40 |
| cello | . | . | . | **1.1**@57 | 0.5@53 | 0.9@56 | . | 0.9@55 |

**For contrast, the engine's two low songs:**
- **Song 76:** chords 2.0, drums 8.0 and bass 2.0 in every one of its six verses, at the same pitch. Nothing enters, leaves or changes once.
- **Song 70:** drums 8.0 to 8.8 and bass 2.7 to 2.9 in every section. Only the chord part's density moves (1.9 to 4.4). One "break" part plays in one chorus.

## The rules, as events a writer can follow

1. **A bed and colours.** Two to three parts are the bed: the strummed guitar, drums and bass, at 4 to 8 attacks a bar. The rest are colours: steel, telecaster, piano, fiddle, cello, at about 1 attack a bar (0.5 to 1.9), sparse and answering. The engine's songs have only a bed.
2. **The entry ladder.** The song opens on the bed and at most one colour (54: bed and steel; 55: bed and steel; 52: the guitar alone). A new part enters at each of the first two or three boundaries: 52's piano and bass at C1, its cello at C2; 55's tele at C1, its piano and fiddle at C2; 54's tele at C1, its piano at V2. **The last new part enters between 40% and 55% of the way through:** 54's fiddle at V3, 55's fiddle and piano at C2, 52's cello at C2. Nothing new enters in the last third, so the ear has the whole band by the final choruses.
3. **The chorus lifts by density or by entry, every time.**
   - Where the bed carries it (54, 55), the strum's attacks a bar rise 25% to 35% from verse to chorus (54: 5.7 to 7.7; 55: 5.8 to 7.4), and 54's bass rises 25% to 55% (4.6 to 7.2).
   - Where the bed is constant (52), the lift is a part entering: piano and bass at C1, cello at C2.
   - Every chorus of the three nines is denser or fuller than the verse before it.
4. **At least one colour comes in for the choruses and drops for the verses.** 54's piano plays 0.1 a bar in every verse and 1.4 to 1.8 in every chorus. 55's piano and 52's piano follow the same pattern after their entry. This is the part that changes its cell at every verse-chorus boundary. It is not a bed part.
5. **One change at the turn, of a kind not heard before.**
   - In 52, the bridge strips the bed: the guitar falls to 0.1 a bar and the bass stops, leaving piano and cello.
   - In 54 and 55, the last chorus changes the drum voice: median pitch 42 to 51, a new kit sound, while the density holds. In 54, verse 4 also drops the tele.
   - The change is a different kind from the verse-to-chorus lifts, so it is heard as a new event, not another lift.
6. **The end thins and drops low.** 55's tag halves the bed (drums 7.5 to 4.2, bass 5.7 to 2.0) and drops the bass to 33. 54's tag drops the bass to 31. The fiddle, the last colour in, plays most in the tag (54: 1.7; 55: 1.5), so the last thing heard is the newest voice, over a thinned bed.
7. **The colours stay out of the voice's way.** They play at about 1 attack a bar, mostly where the voice is held or silent (vector 65's ANSWER would read this exactly). Their median pitch sits at 59 to 73. The bed's strum sits at 57 to 64, and the bass at 31 to 40.

**What this does not settle.** These are three songs, all hand-arranged, two of them by the same template (54 and 55 share their band). They are rules a writer can follow and a check can read, not laws. The test is a song written to them and rated by an outside reader against one that isn't, together with the Lakh k8 pairs for PART_MOTION.

## For the next song

The arrangement will be designed to rules 1 to 7 before any note is drawn, with each part's entries and changes written into the design as events (section, part, attacks a bar, register). The checks will be the five measures, PART_MOTION, and a reading of this table on the build against the design.

## The check (`nines_parts_check.py`)

Rules 1 to 6 are read automatically from a record, with a table per section. Rule 7 needs vector 65's ANSWER and is not read. The check is for holding the next song's build to its designed arrangement. **It is not evidence:** the rules were read off the nines, so they pass by construction.

| song | rules met (1 to 6) |
|---|---|
| song 54 | 6 of 6 |
| song 52 | 5 of 6 (its last chorus doesn't thin) |
| song 55 | 5 of 6 (its piano comes in for only one verse-chorus pair) |
| Gardener original, V3, V4 | 3 of 6 each |
| song 70 | 2 of 6 |
| song 76 | 1 of 6 |

## Against outside evidence (research vectors, vector 69, 10 Dec 06:20)

- **Rules 2, 3 and 5 have the best outside support:** staggered entrances build (Hurley 2014); section boundaries are heard through instrumentation and loudness (Bruderer 2006); a change of texture causes shivers, and repeated kinds of change habituate (Sloboda). **Rules 4 and 7** have some support. **Rules 1 and 6** are mostly theory and our own observation. **Every number is ours.**
- **Rule 2's last clause, "nothing new in the last third", leans against the corpus:** POP909 brings in new material late (Dai 2022), and Carter puts a rebuild near 62% of the song. So the next song's design may bring in a new part or material in the last third, but must mark it in the ledger as a departure with its reason. The entry ladder itself stands.
- **Rule 7 rests on timing, not register.** The colours' median pitch, 59 to 73, sits inside a typical sung range, so what keeps them out of the voice's way is that they play in the voice's gaps (ANSWER), not that they sit apart from it (MASK). The design will place colour attacks in the voice's rests and held notes.
