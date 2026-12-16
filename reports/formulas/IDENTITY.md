**Mantra: engine checked (section 1: the paper's Windows 177 to 181, the writer's ways, FORMULAS' L8 and its killed section 8, TRIED.md's arena and theory track); goal (a mathematical framework by which we can know for certain, from the notes alone, that the music works, and an engine that writes great music by it, not imitation; this page serves it by asking what makes a whole song itself and no other); mathematics first (four definitions written and run on made-up songs only; no song opened; no reading asked for).**

# IDENTITY. What makes a whole song itself and no other

*The formulas window, under `coord/ORDER_identity.md`. Version 1, 16 Dec 2026. Written without reading research vectors' work on the same question. The arithmetic is `code/identity_rivals.py`, on made-up songs; its output is beside it. Nothing here is evidence about music.*

## 0. In brief

**Four rival definitions, and one thought that sorts them.**

| | A song is itself by… | I(x) is… | Kind |
|---|---|---|---|
| **R1 Own law** | the rules it makes and keeps | the matter it states twice or more, counted once | inside the song |
| **R2 Margin** | how far it stands from every other song | the matter found in no other song | set against the others |
| **R3 Belonging** | how far its unlike parts could belong to no other song | what its parts explain of each other, beyond what a foreign part would | inside, measured against the others |
| **R4 Broken symmetry** | which of its own symmetries it keeps, and where it breaks them | the cost of saying those symmetries and their breaks | inside the song |

**The thought that sorts them: identity is not being interchangeable.** A part that could be lifted into any other song is not this song's. A whole that could be mistaken for another whole is not itself. R3 is the first sentence made exact, R2 the second. **And a recipe is, by definition, a part that belongs to every song.** So any definition that subtracts what the other songs also have cannot be pushed up by a recipe: do the same thing to every song and it cancels. R2 and R3 have that property by construction. R1 and R4 do not, and section 5 shows where each of them turns into a recipe.

**My own view, kept apart from the definitions:** R3 with R2 as its outward face is the one I would work on. "Itself" is R3. "And no other" is R2. I do not claim either is right, and nothing here has been read on a song.

## 1. What the project already holds on identity (mantra 1)

| Where | What it holds |
|---|---|
| Paper, Window 177 | The old judge is a judge of likeness: it sees damage and does not rank. Likeness is the opposite of identity |
| Paper, Window 178 (way 2) | The same order at every scale tells a whole song from a shuffled one, and reads near one value on every kept song. A reading that is the same on every song cannot be what makes one song itself |
| Paper, Window 179 (way 3) | Tune and words married: a gate, not a judge |
| Way 4 | Surprising, then inevitable: no measure met its rule, six times |
| FORMULAS L8 | 4 to 8 notes can carry enough bits to be one song among millions. A size only |
| FORMULAS section 8 (killed) | Identity as surprise note by note, with boldness put where the hearings are. The bench found the opposite. **This is the failure the order names** |
| TRIED, the theory track | T2, the small fixed core across versions of one tune: conservation is graded, not two kinds of note. Killed |
| TRIED, the arena | About 700 measures of the written tune did not rank. **Three of the few that passed were distances from other songs:** a sound unlike the hits of its own years, a rare title word, and (weaker) a tune's sparse onsets. Newness of the *written tune* against its years did not pass. And one finding stands over all of it: for one song in several hit recordings, lasting love went with the record and the performer, not the song |
| TRIED, the November chats | The song as a shape in a space; not run, with the sceptic's warning that a quantity with two definitions cannot be proved wrong |
| Test songs, I2 | Any measure from the notes is a function of the work |

**So:** the project has measured likeness many ways and identity hardly at all, and where something like identity was measured against the other songs of its time, it was among the few things that passed. No page holds a definition of what makes a whole song itself.

## 2. The bar (from the order), and two shapes every definition must stay clear of

1. Of the whole song. 2. Not a recipe. 3. A real trade against give-back, with more than one best answer. 4. Computable from a record in principle.

**The crystal and the gas.** A loop (one line for ever) has perfect order and nothing to say. Noise has everything to say and no order. Both are without identity in the plain sense: one loop is like another, and one stretch of noise is like another. **A definition that is greatest at either end is a recipe** ("repeat", or "randomise") and fails the bar. Each rival below is scored on the loop and on noise first.

## 3. The four rivals

Notation. A song x is a list of parts (lines here; sections or streams equally). K(·) is the length in bits of the shortest description under a fixed price for a move that is the same for every song (so nothing is fitted to the song, which was the leak in `identity_quantity.py`). K(u | S) is the bits of part u not found in the set S, a part "found" meaning a stretch of four moves or more met there, straight or mirrored. A transposed copy is the same thing throughout.

### R1. Own law: a song is itself by the rules it makes and keeps
- **Definition.** I₁(x) = the bits of everything x states twice or more, counted once. Formally: describe x in two parts, a book of stretches and a text that points into the book; choose the book that makes the whole shortest; I₁ is the size of the book. What is said once is not law, it is remainder.
- **Kin.** Gell-Mann and Lloyd's effective complexity: the length of a compressed description of a thing's regularities, as against its incidental part.
- **What it would make of music.** A song is a small private language. Its greatness would be how much it teaches of that language in its own length. Stock phrases are free and count in full. A song could be itself alone in the world.
- **Loop and noise.** Loop: one line's worth, low. Noise: nothing recurs, zero. Clear of both ends.
- **Where it is a recipe (said, not hidden).** Its greatest value at a given length is "many unrelated lines, each said twice": on the made-up table PAIRS reads 88 and the organism 32. That is a form, and every song pushed up R1 heads for it.
- **The trade.** A larger book needs more returns to be learnt, and returns are time. At a fixed length: book size × returns needed ≤ length. Many books fit, so many best answers in content; one best answer in form.
- **Computable?** Yes, with a grammar-style compressor. A record cannot supply: near returns (exact stretches only here; on the table VARIANTS reads 13 because near copies share few exact stretches); which changes count as "the same thing" beyond transposing and mirroring.
- **False if.** A song with a foreign bridge and a foreign chorus line sewn in is as much itself as before, or more. R1 says so: on the table the chimera reads 62 against 32, because the foreign lines recur. If that is absurd, R1 is not identity.
- **How it differs from what was tried.** Not compression progress (a learner's surprise falling over time, way 4's family, killed): this is a size, not a course over time. It is near the arena's "repetition and return", which ranked nothing.

### R2. Margin: a song is itself by how far it stands from every other song
- **Definition.** I₂(x | 𝓡) = K(x's distinct parts | all the other songs of a reference set 𝓡): the bits of x found in no other song. The picture is a packing: songs are points, the give-back constraint is a ball they must stay inside, and a song's identity is the room it has around it.
- **What it would make of music.** Identity is historical. The same notes have less of it after a thousand imitations: on the table the organism reads 96 bits before a clone of it exists and 0 after. A repertoire is a code, new songs fill holes, and a style moves because its near ground fills up. **It says outright why emulation makes clones: a song built to be like the kept ones has, by construction, no room around it.**
- **Loop and noise.** Loop: one line's worth. **Noise: the greatest of all (441).** Alone, R2 is the recipe "be random".
- **Why it is still not a recipe, with the constraint.** Anything done to every song cancels, because it is then in the other songs too. And inside the give-back ball "away from all others" has no one direction: each song pushed up R2 moves away from the rest, so the songs spread. Its one degenerate best is closed off by the constraint, not by the measure.
- **The trade.** Room is cheap far from the centre, where songs are hard to give back, and dear near it, where they are easy and crowded. Every unfilled direction is a best answer: a new rhythm, a new form, a word. More than one, as the order asks.
- **Computable?** Only against a reference set. **A record cannot supply the other songs.** For the engine the first reference set is its own songs: R2 among them is a direct reading of whether the engine clones itself, which is the order's own worry.
- **False if.** A copy of a kept song, a few notes changed, is as much itself as the original. Or if identity so defined goes with nothing: the arena already found newness of the written tune against its years ranks nothing, while unlikeness of sound and of title passed. So R2 may be right about sound and words and wrong about notes. That is a real mark against it as a measure *of the notes*.

### R3. Belonging: a song is itself by how far its unlike parts could belong to no other song
- **Definition.** Take the song's distinct parts once each (a literal return is not a second part). For each part u, how much of it is explained by the song's other parts, less how much of an average foreign part d those same other parts would explain:
  **I₃(x | 𝓡) = Σ_u [ (K(u) − K(u | x∖u)) − mean over donors d of (K(d) − K(d | x∖u)) ]**,
  with donors drawn from the other songs. As a share of the song's distinct matter it runs from 0 to 1.
- **The test it is built on: the transplant.** Put another song's bridge in this song. If nothing is lost, the bridge was never this song's.
- **Kin.** Tononi, Sporns and Edelman's measure of a system that is at once differentiated and integrated: low when parts are independent, low when they are copies, high between.
- **What it would make of music.** A song is an organism. Verse, chorus and bridge are different, and each implies the others: the chorus turns the verse's figure over, the bridge runs it backward. **The writer's ways become one thing under it:** way 3 is belonging between streams (tune and words); way 2 is belonging between scales (the phrase's shape is the section's shape); belonging between sections is the same quantity again. A clone, in this view, is a song whose parts are interchangeable with other songs' parts.
- **Loop and noise.** Loop: 0, there are no unlike parts. Noise: near 0. Clear of both ends, and of the medley (0.12) and of unrelated pairs (0.27).
- **Where it leans toward a recipe.** A family of near copies of one line scores well (VARIANTS, 0.43): "vary one idea for ever" is a way up. Less than R1's or R2's, since the share is bounded by 1 and each near copy adds little matter, but it is there.
- **Why a recipe applied to every song cannot raise it.** The donors have the recipe's feature too, and it is subtracted.
- **The trade.** Belonging helps give-back (each part cues the others) and costs variety (a part wholly explained by the rest says nothing new). The best is between, and which parts are tied to which, and how, is free: many best answers.
- **Computable?** Yes, with the same compressor and a set of donors. A record cannot supply: the donors; near relations; the words' share (belonging between tune and words needs the words' stresses and sense).
- **False if.** A song with a foreign bridge sewn in reads as high as before (on the table it falls, 0.62 to 0.26). Or if judges cannot tell a song's own bridge from a transplanted one of the same key, metre and length: then belonging is not something a listener holds.
- **How it differs from what was tried.** M4a (shared motifs between verse and chorus) asked whether sharing helps memory, and found "share everything" wins. R3 counts only unlike parts and subtracts the foreign share, so "share everything" is the loop and reads 0.

### R4. Broken symmetry: a song is itself by which symmetries it keeps, and where it breaks them
- **Definition.** A symmetry of a song is a shift in time, straight or mirrored, that lays the song on itself. Find the song's partial symmetries (those that hold over stretches), drop any that is a sum or difference of ones already taken, and for each write down where it holds and where it breaks. **I₄(x) = the bits needed to say the symmetries and their walls.**
- **A theorem behind it (Fine and Wilf, 1965).** A sequence that keeps two periods p and q all the way through, and is at least p + q − gcd(p, q) long, has the period gcd(p, q). **So a song cannot keep two unrelated kinds of return throughout without collapsing into a shorter loop.** If it is to have more than one kind of return it must break each of them somewhere. The breaking is forced, and where it falls is free.
- **What it would make of music.** Schrödinger's phrase for what carries heredity fits: an aperiodic crystal. A crystal says nothing, a gas says nothing, and what carries a message is order that keeps failing to repeat. Way 2's exponent near one is the faintest shadow of this: it says a song lies between crystal and gas, which is true of every song, and that is why it reads the same on all of them. The identity would be in the pattern, not the exponent.
- **Loop and noise.** Loop: one symmetry, no walls, 7 bits. Noise: none, 0. Clear of both ends by construction.
- **Where it is a recipe, and where it is weak.** It is blind to matter: two songs with the same plan of returns and different tunes read alike (the two organisms, 208 and 214). So it cannot by itself be "no other". And my count of symmetries is rough: the whole song played twice reads 347 against 208.
- **The trade.** Each symmetry kept is a help to give-back; each wall is a place the listener's guess fails. The theorem forces walls once there are two symmetries, so the trade is not optional.
- **Computable?** Straight from a record, with no other songs and no compressor. It needs nothing a record lacks. Its weakness is the choice of which shifts and mirrors count.
- **False if.** Two tunes with the same plan of symmetries and walls and different notes are heard as the same song. They plainly are not, so R4 is at most half of an answer: the form of identity without its matter.

## 4. Where the rivals part (made-up songs; `code/identity_rivals_output.txt`)

| Made-up song | R1 own law | R2 margin | R3 belonging (share) | R4 walls |
|---|---|---|---|---|
| LOOP, one line eight times | 27 | 27 | 0.00 | 7 |
| MEDLEY, eight unrelated lines | 12 | 118 | 0.12 | 0 |
| PAIRS, four unrelated lines each twice | **88** | 84 | 0.27 | 55 |
| VARIANTS, one line and seven near copies | 13 | 137 | 0.43 | 62 |
| ORGANISM, three seeds turned and joined | 32 | 96 | **0.62** | **208** |
| ORGANISM 2, the same plan, other seeds | 36 | 115 | **0.78** | **214** |
| NOISE, eight wild unrelated lines | 28 | **441** | 0.13 | 0 |
| CLONE of the organism, a few notes changed | 32 | **24** | 0.45 | 236 |
| CHIMERA, the organism with foreign bridge and chorus line | 62 | 52 | **0.26** | 140 |
| STOCK, stock phrases in a private order | 65 | **17** | 0.63 | 74 |

**Read across, they disagree where it matters:**
- **The clone.** R2 alone sees it (96 to 24, and the original falls to 0 once the clone exists). R1 and R4 read a clone as the song, and R3 drops only a little (0.62 to 0.45).
- **The chimera.** R3 and R4 fall. R1 rises. R2 falls for the wrong reason (less matter).
- **Stock phrases.** R2 alone sees them (17). R1 and R3 read a song of stock phrases as fully itself.
- **Noise.** R2 puts it highest. The other three put it at the bottom.
- **Unrelated pairs.** R1 puts them highest. R3 puts them low.

**No one of the four passes every case.** R3 and R2 between them do: R3 fails only on the clone and the stock song, which are R2's two successes; R2's worst failures are noise and the medley, which R3 puts at the bottom. That is the arithmetic behind section 0's thought, on made-up songs and nothing more.

**A small clone test** (not the yardstick's): 20 random made-up songs pushed uphill on R1, on R3 and on R4 by single-note changes. In each case the songs ended sharing fewer stretches with each other than they began with (about 38 pairs of 190 against 65 to 83), and none collapsed to a loop. That is weak (60 steps, small gains) and says only that nothing obvious converges.

## 5. Each rival's exposure to the clone test, plainly
- **R1:** converges in **form** (everything said the same small number of times). A recipe of form.
- **R2:** without the constraint, converges on noise. With it, the songs spread. Nothing done to every song can raise it.
- **R3:** leans toward families of near copies. Nothing done to every song can raise it.
- **R4:** blind to matter; a plan of returns can be copied from song to song and read the same. A recipe of form.

## 6. What I do not claim
- That any of these ranks songs, or that a judge would follow it. None has been read.
- That bits under a fixed price are the right matter. The price of a move is still unknown (FORMULAS L4), so every figure here is a toy's.
- That identity is what the better song has more of. That is the order's premise and the page's hope. FORMULAS' one attempt at it failed.
- That the notes hold it. The arena found lasting love went with the record and the performer, and that the distances which passed were of sound and of words. **R2 and R3 can be read on any stream** (sound, words, tune) and across streams; the definitions do not need the notes to be where identity lives.

## 7. What would show each false, in one line
- **R1:** sewing foreign, recurring parts into a song does not make it less itself.
- **R2:** a near copy of a kept song is as much itself as the original; or a song's room among its neighbours goes with nothing, in every stream.
- **R3:** a transplanted bridge of the same key, metre and length cannot be told from the song's own.
- **R4:** two different tunes on one plan of returns are one song.

## 8. Next (no rule is owed today, and none is written)
1. Join R3 and R2 into one statement and see whether the join can be derived, not only observed on toys: a part's belonging and a whole's margin are the same subtraction at two scales.
2. Replace exact stretches by near ones without a free constant, so that a varied return is one thing and not two.
3. Say what bounds R3 from above against give-back, as a law with an optimum inside.
4. Read research vectors' definitions once this is posted, and check their steps.

## Sources
- Checked by search this turn: Fine and Wilf 1965, *Proceedings of the American Mathematical Society* 16, 109 to 114 (the periodicity lemma); Tononi, Sporns and Edelman 1994, *PNAS* 91(11), 5033 to 5037; Gell-Mann and Lloyd, "Effective complexity" (Santa Fe Institute working paper; book chapter 2004).
- From memory, not checked: Schrödinger, *What Is Life?* (1944), for "aperiodic crystal".
- From the repository: TRIED.md (the arena, the theory track, M4a); the paper's Windows 177 to 179; test songs' I2.

## Amendments
- 16 Dec 2026, version 1: four rival definitions, run on made-up songs; where they part; each one's exposure to the clone test.
