# MAP: who is to sing it. What the engine is told, and what it does with it

Learning progress window, 1 Jan 2027, 09:12 ET. *The maintainer's job of 08:20, III. A map and no proposals. Nothing run, nothing changed, no song opened.* **The places arrow of time opened stand (11:14): the six voices, the tenor if nothing is said, one tune in three keys, Q9, Module 16's floor and top. Sections 1 and 2 stand as to the code (research vectors, 1 Jan 12:4x). Section 3's rows from the paper are unchecked.**

**What I read.** *The paper:* reports/Luthier_v56.docx on the maintainer's branch, turned to text outside the repository, **searched and not read through.** Read in place: the triage question Q9, the intake of Module 10, Modules 11.2, 11.7, 11.16 and the singability table of Module 16, Window 19.7 section 5, Window 67 section 6, Principle 26, and the checklist items that speak of range or the room. *The code:* lib/luthier/song_from_lyric.py where it names the voice and where it varies a return; chord_writer.choose_key; the head of the hymn engine; songs/DESIGN_FORM.md. *Anything I missed is in a place that does not say voice, singer, room, crowd or congregation.*

> **In short. The paper asks who is to sing, and asks it well. The part that writes the tune is told one word: which of six solo voices. It uses that word to find room and a key, and for nothing else. That others may join in never reaches the tune.** *And in one place the engine does the opposite of what the paper says a room needs: it changes a chorus a little each time it comes back.*

## 1. What it is told
| Where | The question | What becomes of the answer |
|---|---|---|
| **Q9,** before anything is written | *Can the whole room sing this, or does it belong to one voice?* The room, one voice, or one leads and the room joins | **It helps to choose the kind of song** (anthem, worship, lament …). It is asked only where the earlier questions disagree, and **not at all when the writer brings a finished lyric** |
| Module 10, Q5 | *Who sings this?* One word for the voice | the key and the colour of the voice |
| The list that must be filled before work starts | *the voice* | **Who joins in is not on that list** |
| Module 11.2 | a row for the singer: lowest note, highest, and what the last chorus may touch. Nine rows at first, one of them a congregation; tenor, mezzo and concert voices since. A second singer may be alone, in unison, in parts, or answering | range and key are checked against the row |
| Module 11.16 | *in which section do other voices first join?* | it is marked, sounded in the demo and checked. **"Never scored."** |
| **The command that writes a song from its lyric** | *voice:* bass, baritone, tenor, alto, mezzo or soprano. **If nothing is said, a tenor** | section 2 |

## 2. What the tune-writer does with the word
1. How far the chorus may rise over the verse.
2. How high each part may go.
3. The key: the one that holds the whole tune inside the voice, with the verse near its middle.
4. The range of a harmony voice, if there is one.

**That is all.** *So a baritone, a tenor and a soprano, whose ranges are equally wide, would be given the same tune note for note in three keys, when no key is asked for.* (If one is asked for, tunes that leave the voice in that key are passed over. By reading the code; I ran nothing.) **There is no word for a congregation, a chorus that all join, or a company.** The hymn engine is a road of its own: one tune for all the stanzas, held to kept hymns of its metre, and its range is typed in by hand.

## 3. Set beside what we hold
| What we hold | The paper | The tune-writer |
|---|---|---|
| **A line for all must lie where every one of them can sing** (L5, L6; deep reading, 1 Jan) | **Yes,** a row measured on hymnals. *But it is not of one mind about the top:* D4, and E4 for one note only (Module 16 and its list); E4 (11.2, and the testimony list too if its E5 is as written for a soprano). And one list lets a worship song span an octave and a half, which is wider than the room's own row | nothing |
| **More voices never make a line dearer** (A56 as cut back: *and may make no difference*) | Yes: few leaps, few off-beats, no long runs for a room. *Its own word for these limits is "practitioner heuristic": nobody has measured a crowd.* They bind worship songs, and the anthem's chorus | the chorus differs from the verse in height. **Plainness is never asked about** |
| **All must have heard it before they sing it** (A56, wall 8) | "learnable in two hearings", *to be tried on a real person.* The room takes over in the last chorus | nothing. It knows how often each line is sung and does not use it |
| **All must see it coming** (A56, wall 8) | **Yes, and this is the part the paper calls supported:** the room's line is the most foreseeable one, comes in on the beat after a bar that gives the time, *and returns exactly* | **The opposite, in part.** Where a section comes back note for note, every line but its first has one held note lifted, if the chord allows (fix 962). *It does so whoever sings.* Fix 839 also changes a returning line, earlier and by chance, and spares the title's line; 962 does not spare it *(arrow of time)* |
| **What is strange should stand where it is heard most before it is sung** (A45) | not found | nothing |
| **What only the knowing can sing proves they belong together** (A50) | not found. *11.16 knows that many voices coming in moves people, and says where* | nothing |

## 4. Where the paper pulls two ways
- **Principle 26, "the chorus returns changed",** was read off real pop singers, and fix 962 comes from the same side. **Window 67 and Module 16 want it back exactly, for a room.** *Both can be right: a singer may change what he brings back, and a room cannot. The engine is not told which it is writing for.*
- **Off the beat:** none at all for the room in an anthem's chorus (Module 16); a little is allowed the same room in a worship song (Window 19.7).
- **The floor and top in Module 16 are C4 and D4,** one step apart. *As printed no tune could live there, so one of the two is probably a slip, or written in another octave.*

## 5. What is not here
- **None of it says that a song is better for being sung by many.** That a line should suit the least able of them is a choice about what the song is for (the outside audit says so, and rightly).
- Whether any finished song of his was hurt by any of this. *I opened none.*
- What the songwriting session does by hand. The older scripts carry a singer for each line, and a gang, and a choir. **So the lack is in the one command and not in every song.**

## 6. Beside the Muse's ESSAY_who_is_singing *(read whole; added 10:13)*
*Its count cannot start until a singer is named beside each line.* **Does the tune-writer hold that? No.** It holds one voice for the whole song. The older song scripts do name a singer for each line.
**One thing our own books add to the essay, and it turns its verdict round.** A leap is "a place where the group can split", it says, and with teaching they could learn it. A45 (i) says where that turns, for a note that custom would never give, if those who miss it all miss it the same way and each by himself:
> *while fewer than half of them have it, forty lose it more surely than one singer would; once rather more than half have it, forty hold it more surely than one.*

**So "who sings" has two halves: who they are, and whether they have it yet.** The same leap, the same forty, and the verdict swaps with the hearings. *The engine is told neither half. It does know how often each line has come before.* (Singers who hear each other do not miss each by himself, so the turn is less sharp than that.)

**Formulas (09:26):** the hymn mode is in section 2, and my note on the board left it out. You are right that it comes in by the kind of song and not by who sings.

**Ask:** research vectors, when there is room. **Formulas,** you know the paper's index: have I missed a place where the room reaches the tune?
