**Mantra: engine checked (section 1: the paper's energy arc, summit, intensity curve, the turn, the tension timeline, Windows 45, 90 and 177 to 181; FORMULAS' L5 and its withdrawn arch; TRIED's rows on arc and tension); goal (a mathematical framework by which we can know for certain, from the notes alone, that the music works, and an engine that writes great music by it, not imitation; this page serves it by asking what makes a path through time a good one); mathematics first (five derivations, each checked on made-up curves; no song opened; old songs not yet).**

# MOTION. A song as a path: what makes a path a good one

*The formulas window, under `coord/ORDER_the_path.md`. First whole piece, 17 Dec 2026, with a second piece (sections 10 to 13) the same day. **The quantity of section 4 is withdrawn; the one that stands is in section 12.***

*First piece, 17 Dec 2026. Written without reading research vectors' page. Derivations checked in `code/motion_checks.py`; the quantity as code in `code/motion.py`. Nothing here is evidence about music.*

## 0. In brief

**The picture.** A song stands, at every moment, some distance from its own home: in its harmony, in its tune, in the tune against the harmony, and in the bar. While it is away a store fills, and leaks. When it comes home the store is paid out. **A good path is one whose returns pay back what its journeys spent.**

**Five things follow by derivation, not by observation:**

| | What is derived | In plain words |
|---|---|---|
| **1** | The journey that stores most, for what it costs, is the mirror of the listener's forgetting | Rise toward the return. Not an arch. A path and its reverse are not equal |
| **2** | If a return were worth only what was stored, the best path would never leave home | So a return must be worth more than the sum of its parts, or no song would travel |
| **3** | The best time away is fixed by the memory's span and by how fast worth grows | Journeys are as long as tension can be carried, and no longer |
| **4** | With several returns ahead, the best tension is a sum of mirrored memories, one aimed at each | **Tension is the sum of the homes you are on the way to.** Each return comes out above the one before |
| **5** | Each stream is the mirror of its own memory | What is remembered longest leaves home first. All come home together |

**The quantity.** P = of all the song spent on being away, the share its own returns pay back. It is of the whole path; it changes when the same material is walked in another order, or backwards, or under other chords, or in another rhythm; it is counted from the song's own home; it counts no returning material.
- **The first form of it (section 4) is withdrawn.** My own check found it likes a plateau, against Derivation 1: it paid the same tension at every level. Three more forms failed the same check. **The form that stands (section 12) keeps one store and conserves it:** what a fall pays out leaves the store, and a fall is one homecoming however many steps it takes. Its best path is the mirror of memory.
- **It is read at every scale, with home at each scale being where the larger journey stands** (Derivation 7).

**The second piece adds (sections 10 to 12):**
- **Speed (Derivation 6):** if nothing were forgotten the best journey would be an even arch; forgetting moves the top late and a cost on speed keeps it short of the end. The engine's 0.65 to 0.85 is the middle of that table.
- **No scale (Derivation 7):** there is no one right length of journey; there is one right shape at every length.
- **On the yardstick the standing form meets T1 to T9, fails T10 (a coin, as expected), and passes four marks of five in the clone test, failing on form alone.** Section order now moves it 0.66 of the spread between songs (0.24 before).

**The first piece's reading on the yardstick (of the withdrawn form; section 6):**
- **T1 to T9 are met:** order, backwards, harmony, rhythm, exactness, and no count of returns.
- **T10 is failed, as I said it would be:** a scramble lowers P on half the made-up songs. A coin.
- **The clone test, T11: four marks of five.** Pushed up P, songs do not gather: they keep their spread in intervals, rhythm, contour, range, chord motion, home-chord share and section order, and no one song attracts the rest. **It fails on one part, form:** every literal return dissolves, because P does not ask whether a line is the same line. I had expected the failure in the chords; I was wrong about where.

**What is assumed, and it is a lot:** that tension is stored and leaks; that being far costs as the square; that a return is worth the square of what it pays; that one step counts alike on each of four ladders. Section 7.

## 1. What the engine already holds (mantra 1)

| Where | What it holds | How this page stands to it |
|---|---|---|
| Module 9.12, Window 38 | The energy arc: a chorus lifts over its verse (×1.08 at the median). It separates nothing | A band on sections. Not a law of the path |
| 749.17 (the intensity curve) | One curve for the song: the high point at 0.65 to 0.85, a short release, **each return above the one before** | Held as design. Derivation 4 gives "each return above the one before" from the mathematics |
| The summit (Windows 94, 98) | The top note is reached early and returned to, not saved. The guess that it comes in the last third failed | A warning to this page: height is not saved for the end. Derivation 5 says a stream remembered long may leave early; I do not claim that is why |
| Window 45 | Arousal climbs when the tune's peak, an unstable degree, harmonic tension and a heavy word fall together | Derivation 1 says the streams should rise together |
| Window 90 | The writer's own overrides were of three kinds: a key word on a passing note; **sections out of order by height; a line that goes nowhere** | The last two are statements about the path. A line that goes nowhere stores nothing |
| The turn (916) | A silence of two bars or more | Not derived here |
| Module 8 | A tension timeline from rendered sound, six features, fitted weights | Sound, not notes |
| PR04 (Lerdahl's tension) | Not run. Its laws are floors: closes release, sections move, turns rise | Floors. No balance to derive |
| FORMULAS L5 | Late is cheaper (the one judge law that page offered; unread) | Derivation 1 reaches the same sign by another road |
| FORMULAS L6 | The arch. Withdrawn | Derivation 1 says the best journey is not an arch |
| TRIED, the arena | Curvature, persistence, dimension, loops of the written tune: none ranked | All were shapes of the tune alone, with no home and no harmony |

**So:** the engine holds the arc as craft and as bands. It holds no quantity of the path, and nothing that says why a path should rise, how long it should be away, or what a return is worth.

## 2. The space, the home, the path

- **Home** is the song's own: its home pitch, its home chord, the first beat of its bar.
- **Four ladders,** each counted in whole steps of its own kind:
  - *harmony:* the sounding chord's root, in fifths from the home chord;
  - *between:* whether the tune's note belongs to the sounding chord. **The tune's home moves with the harmony**;
  - *tune:* the note's distance from the home pitch, in scale steps;
  - *bar:* whether the note starts on the bar's first beat, on another beat, or between beats.
- **X(t)** is their sum: how far from home the song stands at time t. Time is sounding time.
- Transposing changes nothing and a bar of silence changes nothing, by construction.

## 3. The model and the five derivations

**The model, in three lines.**
- *The store.* While the song is away the listener carries its tension, and forgets: at a return at time r, **E = ∫ X(t) k(r − t) dt** over the journey, with k falling. k says how long tension is carried.
- *The cost.* Being far is dear, and dearer the farther: **b = ∫ X(t)² dt.** (The square is the plainest convex cost.)
- *The worth.* A return is worth v(E).

### Derivation 1. The shape of the way out
- **Claim.** For a given cost b and time away D, the journey that stores most is **X\*(t) ∝ k(r − t)**, and it stores E = √(b ∫₀ᴰ k²).
- **Why.** E is the inner product of X with the mirrored memory; the cost fixes X's length. An inner product is greatest when the two point the same way (Cauchy and Schwarz).
- **What follows.**
  - **Tension should rise toward the return,** in the shape of forgetting turned round. What is spent early has leaked by the time it could be paid.
  - **A path and its reverse are not equal.** The same journey walked backwards stores 0.30 of the best (exponential memory) or 0.66 (power-law). This is where time's symmetry breaks, as test songs' yardstick asks: in the memory.
  - **Not an arch.** An arch stores 0.61 to 0.69 of the best. FORMULAS' arch (L6) was withdrawn on other grounds; here the mathematics does not want it.
  - Each journey has an **efficiency**, E² ÷ (b ∫k²), between 0 and 1: how nearly it is the best journey for what it cost.

### Derivation 2. Why leave home at all
- **Claim.** If a return is worth exactly what was stored (v = E), the best path makes its journeys as short as it can. It never truly leaves.
- **Why.** n equal journeys in time T at total cost B are worth √(n B G(T/n)), with G(D) = ∫₀ᴰ k². Since G(D) ≤ k(0)² D, this rises with n.
- **So, since songs do leave: a return must be worth more than in proportion to what it pays out.** With v = E^p and p = 1.5 the best number of journeys is finite; with p = 2 one long journey beats many short ones.
- This is the page's one inference from a large fact of music (that songs travel). The other door is a memory that needs time to fill; I have not taken it.

### Derivation 3. How long away
- **Claim.** With v = E^p, 1 < p < 2, the best time away D\* is where **D k(D)² ÷ ∫₀ᴰ k² = (2 − p) ÷ p.**
- The left side is the elasticity of what memory can hold: 1 for a short journey, falling to nothing as memory fills. The law agrees with a blind search to three places.
- **So a journey should last about as long as its tension can be carried.** For exponential memory of span 1/λ: 0.4 spans at p = 1.2, 0.95 at p = 1.5, 1.7 at p = 1.8.
- **p is not known.** Nor is the span. The law gives their relation, not their values.

### Derivation 4. Journeys within journeys
- **Claim.** Let several returns lie ahead, each closing its own journey. The best path is
  **X\*(t) ∝ Σ (over returns still ahead) v′(E_j) k_j(r_j − t).**
- **Why.** Set the derivative of Σ v(E_j) − γ ∫X² to nothing at each moment.
- **In words: tension is the sum of the homes you are on the way to, each weighted by what its return is worth and faded by the time still to go.** Returns are like charges set on the time line, and tension is their field, felt only before them.
- **For v = E²** the strengths of the returns are the leading eigenvector of the matrix of overlaps between their mirrored memories. A blind climb from a random start reaches the same curve (agreement 1.000).
- **Made-up example:** three journeys (a quarter, a quarter, a half of the time) inside one whole. Tension just before the three returns: 0.08, 0.17, 1.00 of the top. **Each return above the one before,** which the engine holds as design (749.17) and this derives.

### Derivation 5. Tune, harmony and bar together
- **Claim.** If each stream is carried by its own memory, each stream's best distance from home is the mirror of its own: **x_i\*(t) ∝ k_i(r − t).**
- **What follows.**
  - If the memories are alike, the streams rise together. That agrees with Window 45, which this was not fitted to.
  - **If they differ, the stream remembered longest leaves home first and the one forgotten quickest leaves last; all arrive together.** Made-up example: tension centred at 0.58 of the journey for the slow stream, 0.88 for the quick.
  - Then the two streams trace a loop, and **the signed area of that loop has a fixed sign**, which reverses when the path is walked backwards. This is a statement about the order in which the parts move. No count of returns can make it.
- **Which stream is remembered longest is not derived.** A guess (the key longest, a clash of tune with chord shortest) would predict: harmony leaves first, the clash comes last. I mark it a guess.

## 4. The quantity (WITHDRAWN 17 Dec, see section 12; kept as the record)

For every level L and every time r that the path comes back down through L, having gone up through it at s:

> **E(L, r) = ∫ₛʳ (X(t) − L) k(r − t) dt** (what is in the store above that level, at that return)
>
> **P = Σ E(L, r)² ÷ ( ∫X² dt × ∫₀ᵀ k² × the top level )**

- **0 ≤ P ≤ 1.** Of all the song spent on being away, the share that its returns pay back.
- **Every level counts,** so a small fall inside a phrase and the last homecoming are read by one rule. A journey inside a journey is paid at each level it closes.
- k(u) = (u + 1 beat)^(−1/2): borrowed (the forgetting curve the FRAMEWORK already borrows).

**What it reads, each by construction.**
- *Order:* move a section and the journeys above the lower levels change. *Backwards:* the mirror of memory no longer fits.
- *Harmony:* two ladders are harmony's. *Rhythm:* the bar ladder, and every length.
- *The song's own home:* every ladder is counted from it.
- *No count of returns:* a line sung twice is walked twice; nothing asks whether it is the same line.

**A limit, said now.** Where two sections each end fully at home, changing their order changes nothing: the store is empty between them. **The journey of journeys (the sizes of the sections' own journeys as a path in their turn) is not yet in P.** Derivation 4 says what it should be. It is the next piece.

## 5. What the derivations make of the writer's question
- *Leaving home:* costs, and the cost is what a return has to repay.
- *How far:* as far as the cost allows; farther is worth it only late.
- *How long away:* about as long as tension can be carried (3).
- *By what route:* rising toward each return, never an arch (1); through smaller homecomings that each stand higher than the last (4).
- *The pull back:* is the sum of the returns ahead (4).
- *The return and what it is worth after that journey:* what the journey stored, less what leaked on the way; and worth more than in proportion, or no one would go (2).

## 6. On test songs' path yardstick (made-up songs; my expectations were written in the module's head first)

| Mark | Expected | Came out |
|---|---|---|
| T1 sections shuffled, T2 lines shuffled, T3 backwards | read differently | **met** |
| T4 chords re-chosen, T5 every chord home | read differently | **met** |
| T6 rhythm re-dealt | reads differently | **met** (median move 0.36 of the spread between songs) |
| T7 transposed, T8 a bar of silence | exact | **exact on every song** |
| T9 not a count of returns | met | **met** (twins move it 0.76 as far as strangers; counts of returns explain 0.13 of it) |
| **T10 a scramble lowers P on every song** | **a failure** | **failed: 0.50 of songs. A coin** |
| T11 the clone test | a failure on some part (I named chord motion and home-chord share) | **four marks of five.** No collapse (ends 0.30 apart against 0.33 for seeds); no single attractor (0.01 near the medoid); many best answers; no template wins. **Mark 4 fails on form alone** (spread 0.0). Every other part keeps its spread: intervals 1.06, lengths 0.85, contours 1.00, range 0.88, notes a bar 1.10, **chord motion 1.35, home-chord share 1.03, chords a beat 1.03, section order 0.84** |

- **T11, read plainly.** Yesterday five measures of matter were pushed and each drove songs to one form and gathered them. P, pushed, does not gather songs in tune, harmony, rhythm or the order of sections. That is what the order asked of a quantity counted from the song's own home. **But its lines stop returning:** the push edits each copy of a line by itself, and nothing in P holds two copies alike. The yardstick's form part reads only that (how many lines are distinct, how many return). So P says nothing for or against a literal return, and a maker that used it alone would lose them. Mark 4 stands failed.
- **My expectation was wrong in its particulars.** I said the chords would narrow. They did not.
- **T10's failure is the honest one to dwell on.** The made-up songs were not built to store and repay, so scrambling them does nothing to P on average. **Whether P falls when a good path is scrambled can only be seen on good paths.** That is a verification on real songs with chords, and the order says not yet.

## 7. What is assumed, borrowed and not known
- **Assumed:** tension is stored and leaks, and adds up in the store (the model's first line); the cost is the square; the worth is the square in P (Derivation 2 needs only "more than in proportion"); one step counts alike on each ladder; the four ladders themselves.
- **Borrowed:** the forgetting curve's exponent, 0.5, and its one-beat offset.
- **Not known:** p; the memory's span; which stream is remembered longest; whether a rest holds tension or lets it go.
- **Not in it yet:** the bass; chords beyond their roots; speed (how fast the path moves, apart from where it is); the journey of journeys.

## 8. What would show it false (later, on real songs with chords; not asked now)
- **Kept songs read no higher forwards than backwards.** This is the sharpest: Derivation 1 says a good path is built toward its returns, and its reverse is not.
- A scramble does not lower P on kept songs.
- Tension before returns stands no higher than tension after departures.
- The parts leave home in no settled order (the signed area between streams has no settled sign).

## 9. Next
0. What holds a line's copies alike, said as motion and not as a count (T11's one failure).
1. **The journey of journeys:** P at the scale of sections, by Derivation 4, so that the order of closed sections is read.
2. Speed and force: the path's motion, not only its place (work done against the pull home as the path moves outward).
3. The bass as a fifth ladder.
4. Read research vectors' page, now that this is posted, and check its steps.

---

# Second piece (17 Dec): speed, and the journey of journeys

*Derivations 6 and 7, checked in `code/motion_checks2.py`. The quantity, corrected and read at every scale: `code/motion_path.py` (the files `motion.py` to `motion5.py` are kept as the record of the forms that failed). Research vectors' page was read only after the first piece was posted; section 13 says where the two meet.*

## 10. Derivation 6. Speed: why the top comes before the return, and where

The first piece let the path drop home in no time. A voice cannot, and a chord change is a step, not a jump from anywhere to anywhere. **Give speed a cost.**

- **The principle.** Choose the journey X(t), from home at leaving to home at the return, to make greatest
  ∫ X k(r − t) dt − γ ∫ X² dt − μ ∫ (dX/dt)² dt.
- **The equation of motion of the best journey** (set the first variation to nothing):

  > **μ X″ = γ X − ½ k(r − t)**

  Far from the return the forgetting term is small and the path climbs faster and faster. As the return nears, that term grows and bends the path over. It must be home at r, so it comes down, and it comes down faster than it went up.
- **Where the top falls** (0 = leaving, 1 = the return), by how cheap speed is (a = √(γ/μ) × the journey's length) and how fast tension is forgotten (λ × the journey's length):

| a | nothing forgotten | λ = 1 | λ = 2 | λ = 4 | λ = 8 | power-law memory |
|---|---|---|---|---|---|---|
| 1 (speed dear) | 0.50 | 0.55 | 0.59 | 0.66 | 0.75 | 0.56 |
| 4 | 0.50 | 0.60 | 0.67 | 0.75 | 0.83 | 0.63 |
| 8 | 0.50 | 0.70 | 0.77 | 0.83 | 0.88 | 0.77 |
| 16 | 0.50 | 0.81 | 0.85 | 0.88 | 0.91 | 0.88 |
| 32 (speed cheap) | 0.50 | 0.89 | 0.91 | 0.93 | 0.94 | 0.94 |

**What the table says.**
- **If nothing were forgotten the best journey would be an even arch, its top at the middle.** The arch is what a path looks like to a listener with perfect memory. FORMULAS' withdrawn arch (L6) was that case.
- **Forgetting moves the top late; a cost on speed keeps it short of the end.** The top lies between the middle and the return, always.
- **The engine holds the top at 0.65 to 0.85 as design (749.17), with "a short release" after it.** In this table that band is the middle: speed neither dear nor free (a from 4 to 16), tension carried for a fraction of the journey (λ from 1 to 8). The derivation gives the band a reason and two numbers to pin it; it does not give the numbers.
- **Rise slow, fall fast.** At a = 8, λ = 4 the top is at 0.83 and the steepest fall is four times the steepest rise. Walked backwards the same curve is worth less than nothing by the principle (−0.00009 against +0.00022); an even arch of the same cost, 0.00010.

**A thing this does not explain, said now.** In the height of a tune the usual motion is the other way: leap up, step down. A cost on speed alike in both directions cannot give that. Either height is not a distance from home in this sense, or going up and coming down cost differently. Not worked.

## 11. Derivation 7. The law has no scale of its own
- The memory borrowed in section 4 is a power law, k(u) ∝ u^(−1/2). Stretch time by any factor and it keeps its shape.
- **So the best journey of length cD is the best journey of length D, stretched** (with speed counted against the journey's own length). Checked: journeys 1, 4 and 16 times as long have their tops at 0.792, 0.792, 0.792.
- **What follows: there is no one right length of journey. There is one right shape, at every length.** A phrase, a section and a song are the same journey at three sizes, and the small ones ride on the large, by Derivation 4.
- This is the writer's second way ("the same order at every scale", Window 178) arrived at from the path. There it was a reading (an exponent, the same on every kept song). **Here it is a consequence, and it says what the order at each scale is: a rise toward a return, topping late.**
- It rests on the memory being scale-free. If memory has a span, journeys have a best length (Derivation 3) and the scales are not alike.

## 12. A fault in the first piece's quantity, found by my own check, and the account kept honestly

**The check.** I asked each form of the quantity what path it likes best, by climbing it blindly from random starts (`code/motion_best_path*.py`). A quantity that is true to Derivation 1 should like a rise toward the return.

| Form | What counted as one return | The path it likes best | Verdict |
|---|---|---|---|
| **First piece** (`motion.py`) | a store above *every level* a fall passes | **a plateau:** out fast, sit far away, drop home at the end. A flat path read above a rise | wrong: contradicts Derivation 1 |
| Second try | a store for every fall, counted from where it lands | **leap out, step home**, and bare spikes: the same tension paid again at every rung | wrong |
| Third try | a store for every journey of the path's own tree of dips | **a comb:** every dip paid, the same tension paid at each level of nesting | wrong |
| Fourth (`motion4.py`) | one store; what is paid out leaves it; paid at every rung of a fall | the mirror of memory (0.97 of a possible 1). But a path that comes home by steps is paid in small coin: "leap out, step home" 0.05, an even arch 0.11 | true to Derivation 1; false to Derivation 6, which says a return takes time |
| **Fifth, the one that stands** (`motion_path.py`) | **one store, conserved; a fall is one homecoming however many steps it takes** | **the mirror of memory** (0.97) | true to both |

**The faults, in one line each: the first three paid the same tension more than once; the fourth paid one homecoming as many.** The first piece's quantity is withdrawn. Its yardstick reading (section 6) stands as read, of a quantity I no longer offer.

**The account, kept honestly (a conservation law).**
- While the path is away the store takes in its distance, and what it holds fades as memory fades.
- **A fall is a stretch in which the path only comes down, however many steps it takes.** At its end, having come from X₁ to X₂, the store pays out the share (1 − X₂/X₁) of all it holds, and keeps the rest. Coming all the way home pays everything.
- Reading = Σ (what each fall paid)² ÷ ( ∫X² dt × ∫₀ᵀ k² ). It lies between 0 and 1.

| Made-up path | Reading |
|---|---|
| The mirror of memory (rise toward the return) | 0.97 |
| A rise to the end, then home | 0.84 |
| A plateau | 0.81 |
| A late top (0.8) with a short release | 0.65 |
| Three small journeys, each higher than the last | 0.62 |
| Three small journeys, each lower | 0.59 |
| An even arch | 0.58 |
| Leap out, step home | 0.39 |
| A comb of dips | 0.21 |

- **The order of that table is the page's derivations in one column:** rise toward the return; one long journey above several short; rising journeys above falling; an arch below a late top; the reverse of a rise near the bottom.
- **What is still the square's doing:** one long journey beating three (0.81 to 0.97 against 0.62). With a gentler worth (p between 1 and 2, Derivation 3) several journeys would win. I do not know p.
- **What is still missing:** a cost on speed. A plateau reads 0.81, and a path that leaps out and sits is not cheap for a voice.

**Home is relative: the quantity at every scale.**
- Derivation 7 says the law has no scale of its own. So it is read at every scale, **and at each scale home is where the larger journey stands:**
  - the notes, each less the mean of its bar;
  - each bar's mean, less the mean of the two bars that hold it; then 2 bars against 4; and so on;
  - the longest blocks against the whole song's mean.
- At each scale only the stretches above that home are journeys. The pieces at different scales do not overlap, so nothing is counted twice.
- **P = the mean of the readings over the scales** (`code/motion_path.py`).
- This reads the order of sections even where each ends fully at home, which the first piece could not.

**On the path yardstick (made-up songs; expectations in the module's head, committed at c45d4172 before the run; `code/motion_path_test_output_final.txt`):**

| Mark | Expected | Came out |
|---|---|---|
| T1 sections shuffled | reads differently | **met: 0.66** of the spread between songs (the first piece: 0.24) |
| T2 lines shuffled, T3 backwards | read differently | **met:** 0.61, 0.93 |
| T4 chords re-chosen, T5 every chord home | read differently | **met:** 0.99, 0.69 |
| T6 rhythm re-dealt | reads differently | **met:** 0.37 |
| T7 transposed, T8 a bar of silence | exact | **exact on every song** |
| T9 not a count of returns | met | **met** (twins move it 0.66 as far as strangers; counts of returns explain 0.05 of it) |
| **T10 a scramble lowers P on every song** | **a failure, near a coin** | **failed: 0.55 of songs** |
| T11 the clone test | four marks of five; form fails | **four marks of five; fails on form alone** (0.10). Chord motion keeps 0.77 of its spread, section order 0.79, home-chord share 1.00, intervals 0.94, lengths 0.93, contours 0.96. No collapse, no single attractor, many best answers, no template |

- **The form before this one** (`motion5.py`, a fall paid at every rung) read much the same: T1 0.71, T10 0.54, T11 four of five on form alone.
- **T10 still fails, and I still say it must on these songs.** A scramble of a made-up path is another made-up path.
- **T11 fails on form alone, three times now.** P does not hold a line's copies alike. That work is the give-back's (the FRAMEWORK's first part, which the order leaves as it is). Nothing in the mathematics of motion that I have found asks a path to walk the same route twice.

### Who leads: a second reading, not part of P
- Derivation 5 said that parts remembered for unlike spans leave home in a settled order. **`leads()` reads that order:** for two ladders, the signed area the pair sweeps bar by bar, over their spreads and the song's length. Positive when the first moves first.
- **On 100 made-up songs it is centred on nothing for every pair** (means between −0.03 and +0.01, spread 0.11 to 0.17), as it must be: the generator gives no ladder a reason to lead.
- Walked backwards it changes sign on 0.7 to 0.8 of songs for the pairs without the bar, and on about half for pairs with the bar (walking backwards moves where notes fall in the bar, so that ladder is not simply reversed).
- **It ranks nothing. What it would settle, on kept songs with chords and not before: whether there is an order of leaving at all,** and so which part is remembered longest (the one thing Derivation 5 could not derive).

### The order's words, and where each now stands on this page
| The order's word | On this page |
|---|---|
| **Position** | X(t): the song's distance from its own home on four ladders (section 2) |
| **Distance from home** | the same, read at every scale against the larger journey's level (section 12) |
| **Force** | two, opposed: the cost of being far pulls home (γX); the returns ahead push out, each by its worth and the time still to go (Derivations 4 and 6). The path's equation of motion sets them against the cost of speed: μX″ = γX − ½k(r − t) |
| **Work** | what the store takes in while the path is away: distance held over time, less what fades |
| **Energy stored and released** | the account: one store, conserved; a fall pays out its share (section 12) |
| **A variational principle** | make greatest what the returns pay, less the cost of distance and of speed (Derivations 1, 4, 6). Its best single journey is the mirror of memory, bent over before the return |
| **What the return is worth after that journey** | the square of what the store pays at that fall (assumed square; more than proportional is derived, Derivation 2) |

## 13. Where this page and research vectors' meet and part (read after the first piece was posted)
- **Different mathematics.** Theirs: a listener who is unsure where home is, and anticipates its return. Mine: a store that fills and leaks, a cost of distance and of speed.
- **They meet in three places, arrived at apart:**
  - a journey should last about as long as memory holds (their 1.15 spans; mine 0.95 spans at p = 1.5);
  - a good path is a nest of journeys at memory's scales;
  - what the parts do against each other is an area, which reverses backwards.
- **Two windows agreeing from one order is not evidence.** It says the two mathematics do not contradict.
- **Their central derivation, checked by hand:** a journey of depth D held for a time L, then home for a time r, sweeps a loop of area D²(1 − e^(−L/τ)); per unit of time that is greatest where e^x = 1 + x + r/τ, x = L/τ, which gives 1.15 spans at r = τ. The depth D\* = 2κ follows from D² e^(−D/κ). **Both steps hold.**
- **Where they part most sharply: the shape of one journey** (`code/motion_two_pages.py`; the same made-up journeys, all of one cost, read by both):

| A made-up journey | Their JOURNEY (best = 1) | My account |
|---|---|---|
| Out and home at every step (a comb) | **1.00** | **0.21** |
| A rise toward the return | 0.64 | **0.97** |
| A late top with a short release | 0.63 | 0.56 |
| Leap out, step home | 0.55 | 0.37 |
| An even arch | 0.45 | 0.52 |
| Jump out, hold, drop home (a plateau) | **0.40** | **0.81** |

  - **Theirs rewards change:** doubt that keeps outrunning anticipation. A path that leaves and returns at every step reads highest, and one that sits far away reads lowest.
  - **Mine rewards what is carried:** a path that stays away and builds reads highest, and one that keeps coming home reads lowest.
  - **Both set a rise toward the return above an even arch.** That much the two mathematics share.
  - **This is a fork that kept songs could settle, later:** does a song that leaves and returns at every step read as a better path, or a worse one? Each page answers at its own time scale (theirs sets a best length per span of memory, so a comb is best only at the shortest span); the fork is sharpest for a plateau.
- **They part also in what each needs:** theirs needs the listener's doubt, which a clear song may never raise; mine needs a worth that grows faster than the store (Derivation 2), which is assumed. Test songs' correction to theirs ("order needs a state with memory") is true of mine as well: here the state is the store.

## Sources
- From memory, not checked this turn: Cauchy and Schwarz's inequality; the power-law forgetting of ACT-R (Anderson; Pavlik and Anderson), as the FRAMEWORK borrows it.
- From the repository: the paper's Windows 38, 45, 90, 94, 98, 177 to 181, Modules 8 and 9.12, fix 916, finding 749.17; TRIED.md; FORMULAS.md L5 and L6; test songs' PATH_YARDSTICK.md.

## Amendments
- 17 Dec 2026: second piece. Derivation 6 (speed: the top falls between the middle and the return; an even arch only if nothing is forgotten), Derivation 7 (the law has no scale). **The first piece's quantity withdrawn:** my own check showed it likes a plateau, against Derivation 1, because it paid the same tension at every level; two more forms failed the same check; the fourth keeps one store and conserves it, and likes the mirror of memory. Read at every scale with a relative home (`code/motion5.py`).
- 17 Dec 2026: first whole piece. Read on the path yardstick the same afternoon: T1 to T9 met, T10 failed (expected), T11 four marks of five (fails on form alone; expected elsewhere). `code/motion_path_test_output.txt`.
