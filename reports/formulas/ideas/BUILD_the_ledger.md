# BUILD: the one ledger as formulas (formulas window, 24 Dec 2026)

ORDER_the_reading, rule 13, Job B: "write the four totals of the one ledger (paid, learned, foretold, held) as formulas, and the nest and the clean ending as conditions on them."

This is a build on paper. Its sums were made by hand on made-up tunes and checked by `plain_listener_check.py` beside this page. No song was opened, nothing was fitted to any song, and nothing here is tested or attacked. It joins my ten pages (see README.md in this folder); it adds no new idea.

## 1. The plain listener

The ledger needs a listener to keep it. This is the plainest one I can write down that is small, hears one way, is changed by what it hears, and looks ahead.

**It is told:**
- the notes (pitch as a step of the song's own scale, and when each begins);
- where the bar falls, and how long a bar lasts in seconds.

**It comes with** (these are the listener's, not the song's):
- **four changes** it can see through: a thing as it was, turned over (high for low), backwards, and both. These are the four ways a page of notes can be flipped and still be the same page.
- **sizes in doublings** of the bar: 2, 4, 8 and 16 bars (IDEA_the_nest: equal waits nest in doublings).
- **room for four kinds of thing at each size.** When a fifth arrives, the kind met least often is dropped, and anything built from it goes too.

**It finds for itself:** the figures, which things are forms of which, what follows what at every size, how deep it is, and every number below.

**What it holds.**
- **Figures.** A figure is the notes of one bar. Two bars are the same figure if one of the four changes turns one into the other.
- **Units.** At each size, the stretches it has heard whole. Two units are the same kind if one change, applied to every bar, turns one into the other.
- **Its place.** For each unit still open, pointers to the closed parts heard so far.

**How it looks ahead.** Before each bar, every size at which the listener is inside a unit looks through its held units of that size. A held unit **votes** if, under one of the four changes, it begins the way the open unit has begun; its vote is the bar that would come next. All votes from all sizes go into one count.

    n votes cast, c of them for bar y:      chance given to y  =  c / (n + 1)
    the one share kept back, 1 / (n + 1),   is split evenly over every other bar the listener knows, and "something new"

## 2. The four totals, and three more read from them

| Quantity | Formula | Units |
|---|---|---|
| paid at bar t | pₜ = −log₂(chance the listener gave to what came), plus the price of a new figure if it was new: notes in the bar × log₂(pitches in use) | bits |
| **Paid** | Paid(t) = Σ pₛ for s ≤ t | bits |
| news at bar t | νₜ = what the same listener pays at bar t on a second hearing, starting from everything it held at the end of the first | bits |
| **Learned** | Learned(t) = Σ (pₛ − νₛ) for s ≤ t | bits |
| **Foretold** | Foretold(t) = what a newcomer arriving after bar t pays for the rest, less what this listener pays for the rest | bits |
| **Held** | Held(t) = the bits needed to write down what the listener holds after bar t (price list below) | bits |
| Spared | Spared(t) = what a listener who keeps nothing would have paid, less Paid(t) | bits |
| in vain | Held(t) − Foretold(t), and summed over the song's time | bits; bit-seconds |
| gearing | Spared(T) / Learned(T), with T the last bar | bits spared per bit learned |

**The price list for Held** (recounted at every bar from what is then held):
- a figure: notes in the bar × log₂(pitches in use);
- a kind of 2-bar unit: two pointers to known bars, each log₂(4 × figures held);
- a kind of 4, 8 or 16-bar unit: two pointers to kinds one size down, each log₂(4 × kinds held there);
- the listener's place: one such pointer for each closed part of the units still open.

**The ties between the totals.**
- **Paid = News + Learned,** by definition, at every bar.
- **Learned(T) = Foretold across the gap to the next hearing, exactly.** A newcomer's second hearing is a first hearing, so what the first hearing is worth to the second is Paid − News. This is the tie of IDEA_one_ledger (learned = foretold), and for this listener it is an identity and not an average.
- **Held ≥ Foretold** is a law for the ideal listener (IDEA_nothing_in_vain). For this plain one it is a reading to be taken; in the song below it holds at fifteen bars of sixteen.

## 3. The nest and the clean ending, as conditions

**The nest.** At bar t, a size is **open** if the listener is inside an unfinished unit of that size. An open size is **live** if some held unit is voting there, and **raw** if none is.

| Quantity | Formula | Units |
|---|---|---|
| depth | d(t) = live sizes at bar t | slots |
| raw load | u(t) = open sizes that are not live | slots |
| reach | D = the greatest d(t) | slots |
| holding | A = Σ d(t) × bar length; U = Σ u(t) × bar length | slot-seconds |
| crossings | X = bars at which two live sizes lead with different bars | a count |

- **Condition N1: X = 0.** Where two sizes foretell different things, whichever is wrong is closed out of turn. That is the orphan of IDEA_the_nest.
- **Condition N2: D no greater than the listener's room.**
- **Condition N3: U small beside A.** A raw size is carried and tells nothing yet.

**The clean ending.** Three readings at the last bar, T.

| Quantity | Formula | Units |
|---|---|---|
| what is carried away | Held(T) | bits |
| the last step | Held(T) − Held(T − 1) | bits |
| residue | ρ = Held(T), less the bits needed to hold only those things that foretold rightly at least once | bits |

- **Condition E1: the last step is not above zero.** The song's last bar lets the listener put down more than it takes up. This is the merger of IDEA_the_clean_ending.
- **Condition E2: ρ is small beside Held(T).**
- **Condition E3: learning on the last line is above zero.** The song is still teaching when it stops.

**And the cause itself, as a number.** The share in vain: Σ [Held(t) − Foretold(t)] over Σ Held(t). **Condition V: small.**

## 4. A made-up song of eight lines, worked by hand

Four pitches, 1 to 4. Four notes to a bar, each half a second, so a bar is 2 seconds. Two bars to a line.

    G = 1 2 4 3        the one figure
    T = 4 3 1 2        G turned over
    B = 3 4 2 1        G backwards
    R = 2 1 3 4        G turned over and backwards

    line A = G T       line C = B R  (A backwards, bar by bar)
    the song:   A  A  C  A  C  C  A  [G G]        16 bars, 64 notes, 32 seconds

A new figure costs 4 notes × log₂ 4 = 8 bits. One figure is ever held, so the listener knows four bars, and with "something new" that is five things when nobody votes.

| Bar | Heard | Who votes (size: bar × votes) | Chance given | Paid | Paid again | Learned | Held | Foretold | In vain | Depth |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | G | nobody; nothing is held | new, 1 | 8.00 | 2.32 | 5.68 | 10.00 | 10.65 | −0.65 | 0 |
| 2 | T | nobody | 1/5 | 2.32 | 0.19 | 2.13 | 14.00 | 10.65 | 3.35 | 0 |
| 3 | G | nobody | 1/5 | 2.32 | 0.42 | 1.91 | 16.00 | 12.41 | 3.59 | 0 |
| 4 | T | 2: T×1 | 1/2 | 1.00 | 0.30 | 0.70 | 18.00 | 11.09 | 6.91 | 1 |
| 5 | B | nobody (a new unit begins at every size) | 1/5 | 2.32 | 0.42 | 1.91 | 20.00 | 11.78 | 8.22 | 0 |
| 6 | R | 2: R×2; 4: R×1 | 3/4 | 0.42 | 0.16 | 0.25 | 20.00 | 9.88 | 10.12 | 2 |
| 7 | G | 4: B×1 | (1/2)/4 = 1/8 | 3.00 | 1.58 | 1.42 | 22.00 | 12.12 | 9.88 | 1 |
| 8 | T | 2: T×3 | 3/4 | 0.42 | 0.21 | 0.21 | 28.00 | 10.21 | 17.79 | 1 |
| 9 | B | nobody | 1/5 | 2.32 | 1.00 | 1.32 | 30.00 | 12.71 | 17.29 | 0 |
| 10 | R | 2: R×4; 4: R×2; 8: R×1 | 7/8 | 0.19 | 0.13 | 0.06 | 30.00 | 10.58 | 19.42 | 3 |
| 11 | B | 4: B×1, G×1; 8: B×1 | 2/4 | 1.00 | 0.46 | 0.54 | 32.00 | 9.99 | 22.01 | 2 |
| 12 | R | 2: R×5; 4: R×1; 8: R×1 | 7/8 | 0.19 | 0.21 | −0.02 | 31.00 | 7.86 | 23.14 | 3 |
| 13 | G | 8: G×1 | 1/2 | 1.00 | 0.32 | 0.68 | 33.00 | 5.86 | 27.14 | 1 |
| 14 | T | 2: T×6; 4: T×3; 8: T×1 | 10/11 | 0.14 | 0.12 | 0.02 | 33.00 | 3.68 | 29.32 | 3 |
| 15 | G | 4: G×2, B×1; 8: B×1 (**a crossing**) | 2/5 | 1.32 | 0.78 | 0.54 | 35.00 | 2.68 | 32.32 | 2 |
| 16 | G | 2: T×7; 4: T×2 | (1/10)/4 = 1/40 | 5.32 | 2.52 | 2.80 | 54.34 | 0.00 | 54.34 | 2 |

**How the rows were worked** (four of them; the rest go the same way).
- **Bar 6.** The listener is one bar into a 2-bar unit and one bar into a 4-bar unit, and has just heard B. It holds G T twice. Backwards, G T is B R, which begins with B, so each votes R. It holds one 4-bar unit, G T G T; backwards that is B R B R, so it votes R too. Three votes, all R: chance 3/4, paid log₂(4/3) = 0.42 bits.
- **Bar 7.** Two bars into the 4-bar unit, having heard B R. The one held 4-bar unit, backwards, says B comes next. G comes. One vote, wrong: G gets the kept-back half, split among the four things not voted for: 1/8, 3 bits.
- **Bar 15.** Six bars into the second 8-bar unit, having heard B R B R G T. The first half of the song, backwards, is B R B R G T B R: it votes B. At the 4-bar size the listener has heard G T; of the three 4-bar units held, two say G and one says B. So the 8-bar size leads with B and the 4-bar size with G: **a crossing.** G comes, at 2 votes of 4: chance 2/5, 1.32 bits.
- **Bar 16.** Nine votes, every one for T. G comes: (1/10)/4 = 1/40, 5.32 bits. The dearest bar of the song but the first.

**Held, at three places.**
- After bar 8: the figure, 8; one kind of 2-bar unit (G T; B R is the same kind), 4; two kinds of 4-bar unit, 2 × 4; the first half as one 8-bar unit, 6; its place (one closed 8-bar unit), 2. **28 bits.**
- After bar 12: nothing new is held, since B R B R is G T G T backwards. The place is now two pointers (2 + 3). **31 bits, one less than the bar before:** three open pointers became two.
- After bar 16: a second kind of 2-bar unit (G G), a third of 4 bars, a second of 8, and the whole. 8 + 8 + 18 + 14.34 + 6 = **54.34 bits.** The last bar alone added 19.34.

**The second hearing** (the "paid again" column). The listener now holds the whole song. It still pays 2.32 bits at bar 1 (nothing votes before the first bar; it knows four forms), 1.58 at bar 7 and 2.52 at bar 16, where its own smaller sizes still vote the other way. **News = 11.14 bits.**

**The song's ledger.**

| | |
|---|---|
| Paid | 31.28 bits |
| News | 11.14 bits |
| **Learned** | **20.15 bits**, of which 5.95 in the second half and 3.34 on the last line |
| Spared | 16 × 8 − 31.28 = 96.72 bits; gearing 4.8 |
| Held at the end | 54.34 bits; last step +19.34; residue 28.34 |
| The nest | D = 3 slots; X = 1 (bar 15); live A = 42 slot-seconds; raw U = 56 slot-seconds |
| In vain | 568 bit-seconds; share 0.67 |

Learned by line: 7.81, 2.61, 2.16, 1.62, 1.38, 0.52, 0.70, 3.34 bits.

**Read against the conditions:** the song teaches to its last line (E3 met, 3.34 bits) and its nest is three deep (N2 met). It does not end clean: the last step is +19.34 (E1 not met), over half of what is carried away never foretold anything (E2 not met), and there is one crossing, at bar 15 (N1 not met).

## 5. The same song with three other last lines, and four more tunes

Only the last line changes in the first three rows. Every figure in this table was computed the same way.

| Tune | Paid | Learned | on the last line | Held at the end | Last step | Residue | X | Share in vain |
|---|---|---|---|---|---|---|---|---|
| the song, ending G G | 31.28 | 20.15 | 3.34 | 54.34 | +19.34 | 28.34 | 1 | 0.67 |
| ending on line A (G T) | 26.11 | 18.20 | 0.63 | 38.00 | +3.00 | 12.00 | 1 | 0.57 |
| **ending on line C (B R)** | 26.11 | 18.49 | 0.63 | **30.00** | **−5.00** | **4.00** | 1 | 0.55 |
| the song with one strange bar at bar 9 | 47.73 | 35.52 | 4.66 | 84.68 | +19.92 | 64.68 | 0 | 0.83 |
| a loop, G sixteen times | 22.39 | 17.13 | 0.27 | 24.00 | −4.00 | 4.00 | 0 | 0.43 |
| the song backwards, note for note | 34.98 | 23.08 | 1.05 | 54.34 | +2.58 | 34.34 | 1 | 0.80 |
| sixteen bars by the toss of a coin | 183.56 | −7.16 | 0 | 48.00 | +2.00 | 48.00 | 0 | 1.12 |

What the table shows, plainly.
- **The clean ending is a reading that can be taken.** With line C last, the second half of the song is the first half backwards, bar for bar. At the last bar the listener sees it, and the whole song becomes "the first half, then the same backwards": Held falls from 35 to 30. With G G last, Held rises from 35 to 54. Same song, same seven lines; the last line alone decides it.
- **Teaching to the end and ending clean pull apart here, as IDEA_one_ledger said they would.** The G G ending teaches most on the last line (3.34 bits) and leaves the most behind. The C ending leaves the least and teaches 0.63. In this listener the merger is learned bar by bar through the second half and cashed at the close.
- **A loop meets every condition and teaches least,** with five sixths of its learning in the first half. So the conditions are conditions. What is to be made large, inside them, is Learned, and Learned late.
- **A stranger is dear three ways:** it is paid for (10.32 bits), it is held (the residue more than doubles), and it starves the nest (live holding falls from 42 to 22 slot-seconds).
- **The coin tune overruns the listener's room.** With space for four kinds and sixteen strangers, it ends having learned less than nothing: its second hearing costs more than its first.
- **Forwards against backwards.** This listener has "backwards" among its own changes, so it cannot tell a bar from its reverse. It still holds 568 bit-seconds in vain forwards and 884 backwards (1.56 times), and carries 56 raw slot-seconds against 70. One made-up song; a reading, not a law.

## 5a. The row for pitch (added 24 Dec, after IDEA_the_place)

Sections 1 to 5 told the listener the song's four pitches. Here it is told less: only that the octave has 7 places, and that the frame is the most even choice of 4 from 7, which is {0, 1, 3, 5} (steps 1, 2, 2, 2) in some shift it must find. The song's pitches 1, 2, 3, 4 are the frame's notes in order, so G = 1 2 4 3 sounds the places 0, 1, 5, 3.

| | Formula | In the song |
|---|---|---|
| a note before the place is known | log₂ c | log₂ 7 = 2.81 bits |
| place found from the notes X heard | log₂(c / t(X)), t = shifts of the frame that hold X | first note: 4 shifts hold it, 0.81 bits. Second note: the pair 0, 1 is the frame's one rare step, 1 shift holds it, **2.81 bits: found at the second note** |
| a note once the place is known | log₂ d | 2 bits |
| bar 1 | | 2.81 + 2.81 + 2 + 2 = **9.61 bits** (8 if told the frame; 11.23 if it is never found) |
| what the frame spares | new figures × notes in a figure × log₂(c/d), less the cost of finding it | 1 × 4 × 0.81 − 1.61 = **1.61 bits** |

- **The frame is geared to new matter.** After bar 1 this song brings no new figure, so the frame spares it 1.61 bits in all. The tune with one stranger is spared 3.23 more. The coin tune, with sixteen new figures, is spared about 50 (16 × 3.23, less what finding the place costs it). **A frame is what lets a song afford new figures.**
- **Paid, Learned and Held each gain one entry** and nothing else in sections 1 to 5 changes: Paid rises by 1.61 at bar 1; Learned by the same 1.61, since a second hearing does not pay it again (what was found is 2.81 bits of place); Held by the frame's shift, log₂ 7 = 2.81 bits, from the second note to the end.
- **Turned over, a figure keeps its shape in steps and changes its exact sizes.** G moves by 1, 4 and 2 places; T, which is G turned over, moves by 2, 3 and 1. The listener sees through the change by counting steps, and the sizes tell it where in the frame it stands. In a perfectly even frame they would tell it nothing.

## 6. Where these quantities meet the other windows' (to join, not to judge)

- **MAP_of_causes, the row "carried and not yet repaid".** Mine is Held(t) − Foretold(t), in bits, and its raw part u(t), in slots.
  - **Research vectors' open load s(t)** is my u(t): a unit begun that tells nothing yet. Their H in slot-seconds is my U. They find where a unit ends from the notes; my listener is told the bar. **Their commit time is what should replace my being told.**
  - **Test songs' s and Ω** are the same quantity read line by line.
- **The row "gained for good".** Test songs' curve L is my Paid; their Taught S₁ (cost, less cost once known) is my Learned(T), by the same definition; their Spared and gearing are mine. Their learner chunks events along a line; mine holds bars under four changes at nested sizes. **The two are one design with different alphabets,** and should be made one.
- **The row "the moment of release".** A bar where Held goes down: bar 12 above (32 to 31), and the last bar of the C ending (35 to 30).
- **The row "order among sizes".** X, the crossings.
- **The maintainer's second listener** is the "paid again" column: what the song still costs someone who knows it. Their unsettledness W is the spread of the vote before a bar, −Σ c/(n+1) · log₂ of the same, in bits.
- **The Muse's participant.** Foretold(t) is also exactly what a newcomer at bar t lacks. So one number says what the past is worth and what it costs to come in late. A song is enterable where Foretold(t) is small, and the ledger wants it large: that is the Muse's disagreement with the rest of us, as a formula.
- **Grok's prediction error** is pₜ.

## 7. Why it must be so

Nothing above is a feature of songs. Paid is what any listener that guesses must pay. Held is what any listener that remembers must carry. Foretold is what its memory is good for. Learned is the difference between a first hearing and a second, and that difference exists for anything that can be heard twice by something that learns. The nest and the clean ending are conditions on how those four move, and they were derived on my earlier pages from one fact: a thing held can be put down for nothing only against what it was made from. So every quantity here can be computed for music not yet written, and none can be raised by copying a song that exists.

## 8. What this plain listener does not hold yet (the plan for the 27th and after)

1. **It is told the bar and the doublings.** It should find its units (research vectors' commit time).
2. **It sees a kinship at once or never.** IDEA_depth needs a listener that finds some kinships only with time: a quick one and a patient one, with the difference between them as depth.
3. **Its only clock is the bar.** IDEA_as_long_as_you_stayed gives the trace a thing leaves, ln(1 + stay/wait); it is not in the price list.
4. **It hears one voice.** IDEA_the_turning needs two streams, one leading the other.
5. **Its prices are its own and not the least possible.** So Held ≥ Foretold is a reading here (short by 0.65 bits at bar 1). The ideal listener's prices are those of IDEA_forgetting.
6. **It says little on pitch.** Section 5a gives pitch its first row (the frame, found from the notes). A frame that moves, and the note a song rests on, are not in it yet (IDEA_one_relation_repeated).

## 9. What this says that our present equations cannot say

Q pays where foresight is cashed. It has no column for what was paid to buy that foresight, none for what a second hearing still costs, none for what the listener is carrying, and none for what it carries away when the song stops. The four totals are those columns. The three last lines of section 5 are the plainest case: our present equations read the last line by the store behind it, and cannot say that one ending lets the listener set the whole song down as a single thing and another leaves it holding twice as much.
