# EQUATIONS, versions 2, 3 and 4 as they were written on 17 and 18 Dec (superseded by EQUATIONS.md, the joined set; kept as the record)

Formulas window, **version 3, with version 4 on trial and the join built on it** (the next two sections), 18 Dec 2026, 01:35 ET (version 2 was posted at 20:21; what version 3 adds is the next section, and everything below it is version 2's text, corrected where version 3 changes it). Under `coord/ORDER_the_equations.md`. Version 1 was posted at 19:23 (`EQUATIONS_v1.md`, kept whole as the record of every form tried and withdrawn). Written apart from the other two sets: I have read the head of research vectors' page since posting, and used nothing from it but the pointer that the missing half looks forward.

Mantra. 1. Checked first what the engine and my own pages hold: the paper's line in time (Window 124), gap-fill (Window 51), the song's summit (749.17); version 1 and test songs' check of it. 2. The goal: a mathematical framework by which we can know for certain, from the notes alone, that the music works, and an engine that writes great music by it, not by imitation. 3. Mathematics forward; no song opened; every figure is from bare paths or made-up songs; every expectation was committed before its run.

## The join (built 18 Dec 01:31 ET; not yet read)

Ruled by the maintainer at 00:08: research vectors withdrew its own quantity, both designs for the join agreed, and the frame is version 4 below. **The joined module is `code/equations_join.py`:** Q of version 4 with one substitution: what the listener holds at a return is read by research vectors' listener (`code/join_rv/join/held.py`, theirs, unchanged: units cut at their close only where it also ends a fall in the streams' sum; a unit held at three quarters agreement with one of the same length heard before). Read once at each return, never by the note. No gate.

- **I have not read it.** By the ruling test songs reads the joined module on the yardstick and the probes before either author. I ran it on a toy only, to see that it runs.
- **Expectations and what would show it false** are those of `JOIN_design_formulas.md`, committed before anything was built, and are restated in the module. One forecast was added before any reading: research vectors found that on made-up songs their closes and my returns do not cut alike (0.20 of line ends end a fall), so the joined listener cuts few units there, and I think damage may come in under version 4's 0.85.
- **Seen on the toy, for research vectors to check, not a reading:** in a song the solver writes as A B A B, the second A is not held at all (0.00 of its notes), while both hearings of B are (0.88, 0.94). The second A's units do not line up with the first A's: a unit that runs on from the section before changes every length after it, and a unit is held only against one of the same length.

## Version 4, on trial: one clock and one span

**Two assumptions taken out.** Versions 1 to 3 counted memory in each scale's own units (a finished unit held as one thing) and multiplied a return's worth by its unit's length. Version 4 has one clock: **memory fades in real time, k(t) = (t/H + 1)^(−1/2), with the same H = 4 seconds that looks forward, at every scale, and no scale is weighted.** H is then the one span of the listener: how far back the present reaches before it fades, and how far ahead a return can be enjoyed. Module: `code/equations_clock.py` (KNOWN = 1, CLOCK = 1). Expectations were committed before each run.

**What follows, by number** (`code/equations_realtime.py`, one scale, bare):

| The journey's whole length | 0.5 s | 1 s | 2 s | 4 s | 8 s | 16 s | 32 s | 64 s | 128 s | 256 s |
|---|---|---|---|---|---|---|---|---|---|---|
| What the best journey of that length returns, of the best of all | 0.25 | 0.37 | 0.50 | 0.66 | 0.84 | 0.97 | **1.00** | 0.94 | 0.89 | 0.76 |

- **The journey worth most lasts 16 to 32 seconds, and anything from 12 seconds to two minutes is within a tenth of it.** Derived from H alone: a shorter journey stores little before it is home (the reading grows as D^(p−1)); a longer one has forgotten its start. Eight to sixteen bars at 120 a minute is 16 to 32 seconds. *I expected the top between 8 and 40 seconds: met.*
- The shapes are version 2's: where units are short, out at once and home by steps; where long, a late top and a step of release. *Met.*

| Reading | Version 3 | **Version 4** | Expected for version 4 |
|---|---|---|---|
| Field against the law's ceiling (4×4×4×4 at 120) | 2.688 / 2.690 | **4.344 / 4.346**; a climb from the field gains nothing; a blind climb from a random start ends at 2.571 | "within 3%": met |
| Shares of effort: beat, bar, line, section | 0.05, 0.15, 0.35, 0.46 | **0.05, 0.24, 0.44, 0.28** | "none under 0.10": **failed for the beat.** The effort now centres on the line, not the section; inside the bar it is still a twentieth |
| The field walked backwards | 0.29 of itself | 0.41 | |
| Probes: nursery; its reverse; the wandering song; noise; vamp | 80.5th; 68th; 17.5th; 0th; 0.5th | **85th; 62nd; 20th; 0th; 2nd** | met |
| The nursery at 60 and at 180 a minute | 96.5th, 36th | **98.5th, 22nd** | "closer together": **failed; wider** |
| T1 to T6; T7, T8; T9 | met | 0.35, 0.32, 0.65, 0.83, 0.93, 0.55; exact; met (R² 0.061) | met |
| **T10: gross damage lowers Q** (songs Q did not make) | 0.81 | **0.85** (pitch 0.71, length 0.68, chord 0.64) | "0.7 or more": met. The best reading yet |
| T11 clone test | four of five; form 0.00 | **four of five; form 0.00** | met |

**On tempo, what the one clock says and what I make of it.** A field of four scales, solved afresh at each tempo, reads best near 60 a minute and 8% lower at 180: mild. But a given small song reads much higher slow (the nursery: 98.5th percentile at 60, 22nd at 180), because its journeys are a few seconds long and stand on the rising side of the table above. **The equations now say: a song whose journeys are short should be slow, and only a song with journeys of sixteen seconds and more can afford to be fast.** That is a statement that could be true; the one outside figure test songs hold (earworms the faster) points the other way. It stands against the set until read.

**Tempo, read again with the form free** (`code/equations_tempo.py`; expectation committed first). When the bars to a line and the lines to a section may change with the tempo, the best form's ceiling moves by only 2% from 60 to 240 a minute (3.60 to 3.69). **The equations fix a journey's length in seconds, not the tempo:** at every tempo the best lines last 8 to 21 seconds and the best sections 32 to 64, and in bars they grow with the tempo (sections of 16 bars at 60 a minute, 32 at 120 and above). *Expected and met:* tempo nearly free once the form may change; sections longer in bars at faster tempos. *Half met:* a fixed form of 8-bar sections reads best at 120, as I said, but 16-bar sections read best at 60, where I said no slower than the 8-bar form.
- So the earlier line, "prefers slow", is true only of a small form held fixed. **What can be read on kept songs:** a section's length in seconds should not depend on tempo, and in bars it should grow with it.

**My recommendation:** version 4 should stand in place of version 3. It assumes less, derives one thing more (how long a journey should last), and reads no worse on any mark. The tempo reading and the beat's small share are its two open faults.

## The order of sections under version 3: read, and still not reached

`code/equations_form5.py` (levels only; a section held by how often and how lately its kind was heard). Expectation committed first, and **failed on three counts of four:** A A B A stands 6th of 10 (I said top three; it was 7th), A B C A is 1.4 times A A B A (I said under 1.2; it was 2.7), A B A B C B stands 92nd of 106 (I said top quarter), A B A B at the middle. The best orders do all end on their lowest kind. **Version 3's favourites are A B B A and A B B B A: out, stay far on matter that becomes known, and home.** Known returns doubled the reading of songs' common orders without bringing them to the top. The order of sections remains not reached.

**With the floor of hearings put in** (`code/equations_form6.py`; a new rule with its own expectation, thought of after the reading above and said so). FORMULAS L7: a thing must be heard about three times to be held. So let the song's home kind of section, the lowest, on which it ends, be heard at least three times.
- **Four sections: A A B A is the best order that meets the floor** (0.964; A B A A 0.760; A B B B 0.482; A A A A nothing). *Expected, and met.* This is the first order songs use that the equations pick out, and they pick it as the best way to hear the home section three times in four and still make one journey with a known return.
- Five sections: A A B B A (1.581); A B A B A is 6th of 17.
- **Six sections: A B A B C B stands 48th of 66.** *I expected the top half: failed.* The best is A A B B B A. The verse, refrain and bridge order is still not reached.

## Version 3, in one place: the return known

**The fault it answers.** Version 2 sees a return coming only by the pace of the approach. So it paid any steady walk home, whoever took it: test songs' wandering song with no returns read at the 81.5th percentile, the plain nursery tune at the 49.5th; and research vectors showed (F2) that a tune re-pitched at the same distances reads identically, though its repeated lines fall from 372 to 4. Q read distances and no matter.

**What is added: no constant and no ladder, one clause.** *A return is also seen coming when the stretch has been heard before.* If the stretch from a journey's top to its landing is matter the listener holds (φ between 0 and 1), he knows from the top's first moment when home comes, however sudden the drop:

    A = max( A by pace ,  φ · (1 − exp(−(the time from the top's start to the landing) / H)) )

φ of a line is what memory holds of it: the sum over earlier sections of (its best agreement with a line there) × k(g), not above 1, with the same k as everywhere. Version 1's withdrawn "heard" ladder put matter into the *distance* and failed four ways. This puts it into the *foresight*. Module: `code/equations_known.py` (`equations.py` with KNOWN = 1). Expectations were committed before any run (in that file).

| | Version 2 | **Version 3** | Expected for version 3 |
|---|---|---|---|
| nursery tune (percentile among made-up songs) | 49.5th | **80.5th** | "above the 60th": met |
| the wandering song with no returns | 81.5th | **17.5th** | "nursery above it": met |
| the nursery backwards | 46th | **68th** | "nursery above its reverse": met (2.183 against 2.100) |
| vamp; two-chord song | 0.5th; 0.5th | 0.5th; 1.5th | "rises but stays under the median": met |
| a tune re-pitched at the same distances (40 made-up songs) | identical on 0.88 | **identical on none; lowered on 0.90** (by little: 0.06 sd at the median, since the chords, half of the agreement, are untouched) | "lowered on 0.7 or more": met |
| **T10: gross damage lowers Q, on songs Q did not make** | 0.43 | **0.81** (pitch 0.70, length 0.68, chord 0.61) | "fails near a coin": **wrong, the right way.** The best of any set so far; still short of "every song" |
| T1 to T6 (median change, in sds); T7, T8; T9 | all met | 0.39, 0.25, 0.60, 0.78, 0.93, 0.46; exact; met, R² on the count of returns 0.065 | "T9 at risk, R² above 0.2": **wrong**: Q is still not a count of returns |
| T11 clone test | four of five; form 0.04 | **four of five; form 0.00** | "form above 0.04": **wrong. A blind climb still dissolves every copy** |
| my copies check: a change made in every copy reads at or above the same change in one | 0.32 | **0.26** | "0.6 or more": **failed.** (The statistic is confounded: most changes harm a song written to the field, and a harm done in every copy is done twice. It does not show that Q holds copies, and I do not claim it) |
| tempo 60 against 180, the same tune | 1.478, 1.463 | **2.397, 1.935** (96.5th against 36th) | not called. **The preference for slow is now strong, and I still do not trust it** |

**What follows, and joins versions 1 and 2** (`code/equations_known_units_output.txt`; the best journey and count of units, for matter the listener holds and for new matter):

| The unit | New matter: best journey; best counts | Held matter: best journey; best counts |
|---|---|---|
| a bar (H/2) | 9 6 3 0: out at once, steps home; five or six | 9 9 9 0: stay far, drop home; five or six |
| a line (2H) | 6 9 4 0: a step of release; **three and four tie**, two at 0.42 of them | 7 9 0: late top, home at once; three best, four 3% under, **two 7% under** |
| a section (8H) | 6 9 4 0; **three and four tie**, two at 0.38 | 9 0 or 7 9 0; **two and three tie** (2.095, 2.090), four 3% under |

- **New matter must show the way home; known matter may drop home at once.** A return nobody has heard before can be seen coming only by its pace, so it comes by steps or with a step of release. A return the listener knows is seen coming because he knows it, and version 1's shape (a slow rise, the top last, home at once) is then the best.
- **Pairs belong to known matter.** For matter the listener holds, two and three units to a journey tie at the scale of sections, exactly as version 1 found for everything. For new matter a pair is worth less than half. So the equations now say: verse and refrain can go in pairs because the refrain is known; a new section needs a third unit to come down in. *Derived; not yet set against any fact.*
- **F2 is answered in kind, and A1 with it:** what Q could not read (which matter returns) now enters through what the listener holds. It is my own reading of matter (agreement of lines laid from their starts), cruder than research vectors' labels; theirs could take its place.

**What version 3 does not mend:** form under a blind climb (0.00); the solver still writes every section as new matter; the order of sections has not been read again; tempo is worse; a home note, a small scale and the ground (H0) are as before.

## What changed from version 1, in one place

**Version 1's store looked only back.** Its best journey rose slowly and came home at once, at every scale. For the whole song that agrees with the engine (the summit late). For the sung line it is the reverse of what the paper holds (a quick rise and a long fall, the top a quarter through), and test songs' plain nursery tune read higher backwards.

**Version 2 adds what looks forward: a return seen coming is worth more.** One term, one borrowed constant (H, the span of the felt present, 4 seconds). With it the best journey is no longer one shape. It depends on how long the unit is beside H:

| The unit | Its length | The best journey of four units (0 to 9; last is home) | In words |
|---|---|---|---|
| a beat (in a bar) | H/8 | 9 7 5 0 | out at once, steps home |
| a bar (in a line) | H/2 | 9 6 3 0 | **a quick rise and a long fall** |
| a line (in a section) | 2 H | 6 9 4 0 | a rise, a top, one step of release, home |
| a section (in a song of six) | 8 H | 5 5 6 9 4 0 | **a slow rise, a late top, a short release** |

**So one constant gives three figures the engine holds:** the line's quick rise and long fall (Window 124), a leap filled by steps (Window 51), and the song's summit late with a short release after it (749.17). None was fitted; H was taken from outside.

What it cost: version 1's result that two and three units to a journey are equally good is gone. A pair has no room for a return to be seen coming. Now three and four tie, and twos stand far behind (part 5).

## Standing, at a glance

- **One quantity, Q, and its solution.** On a bare grid the field the solver builds reads 2.688 where the law of shares gives a ceiling of 2.690; a blind climb starting from the field gains 0.05%; blind climbs from random starts end a quarter below it.
- **Exact on bare grids:** the law of shares and the ceiling (to three figures); the breadth law (streams should leave and land together).
- **On songs it did not make, gross damage lowers Q on 0.81 in version 3** (0.43 in version 2).
- **On the path yardstick: four marks of five in the clone test.** T1 to T9 met. Form fails (0.04): nothing in Q holds a copy. (Version 1 is also four of five on the current yardstick, by test songs' rerun at 20:09; my own run of it used a copy of the yardstick from before their amendments and read three. Version 2 was run on the current one. No gain is claimed.)
- **What is weak or failed, said first:**
  - *(Version 2's fault, answered in version 3 above:)* the plain tune read above its own reverse by a hair and stood at the 49.5th percentile, while a wandering song with no return read at the 81.5th. In version 3: 80.5th, 68th, 17.5th.
  - **Twos are lost for new matter, and return for known matter** (version 3 above). For new matter a journey of two units is worth less than half a journey of three or four at the scale of lines and sections.
  - **The order of sections it prefers is not the one songs use.** Its best order of four is A B C A (home, far, a step of release, home): more than twice A A B A or A B A B. Verse-chorus-bridge stands 84th of 106.
  - **Almost all the worth is in the large scales.** Lines and sections carry 0.81 of the effort; what happens inside the bar, 0.05. A field with no journey inside the bar at all loses 2%. I doubt this.
  - **Q now reads tempo, and prefers slow** (2.87 at 60 beats a minute against 2.54 at 180, the same field). Nothing in Q counts what a second costs, so tempo is not solved.
  - **Repetition is a limit, not a result** (version 1's fifth ladder for heard matter failed three checks and was withdrawn). **Home is known** is a limit Q does not supply. **A home note, a small scale, steps:** assumed or limits.
  - **A one-chord vamp reads at the very bottom** (0.5th percentile), by the breadth law.
  - **The solver's notes are dull:** demonstrations that the equations can be solved to notes, not songs to judge.
  - **Nothing has been read on a kept song.** I open none.
- **Taken from test songs' check (19:51):** that damage lowers the solver's own songs, and that they read lower backwards, is no evidence for Q. Any quantity falls when its own optimum is disturbed. Those figures are kept only as checks that the solver solves Q (part 4).

## 0. The set on one page

**Object.** A song S: notes (pitch, length) and rests in lines, lines in sections; a chord and a bass note at every moment; a bar of b beats; a tempo; a stress on every syllable; a home (a home pitch, a home chord, the bar's first beat).

**Path.** X_ℓ(t) ≥ 0: the song's distance from its own home at each sounding moment in each stream ℓ (harmony, between, tune, bar; part 1).

**Scales.** s = note, bar, line, section. Z_{s,ℓ}(i) = [ mean of X_ℓ over unit i − mean of X_ℓ over the unit of the next scale that holds i ]₊ , and Z_s = Σ_ℓ Z_{s,ℓ}. The song holds its sections.

**Store and return, at each scale.** k(n) = (n + 1)^(−1/2), n counted in that scale's units. Each unit i carries a kept share κ_i, at first 1.
- Store at a return r: E_s(r) = Σ_{i before r} Z_s(i) · κ_i · k(r − i).
- A fall is a stretch in which Z_s only comes down, from Z₁ to Z₂. It is one return. It pays σ·E, σ = 1 − Z₂/Z₁, and every κ_i before it becomes κ_i(1 − σ).
- **The return foreseen.** At each unit i of the fall before the landing, the listener carries the last step forward: at this pace home is t_go(i) away, in real time. Then

      A_r = Σ_{i in the fall} exp(−[t_go(i) − d_i]₊ / H) · (1 − exp(−d_i / H)),   not more than 1 − exp(−D_fall / H)

  with d_i the unit's real length and D_fall the fall's. A drop at once has A = 0. A steady descent has A = 1 − exp(−D_fall/H).
- **The return known (version 3).** A_r is the greater of that and φ·(1 − exp(−D_known/H)), φ being how well the stretch from the top to the landing is held and D_known its real length up to the landing.

**The quantity.**

    W = Σ_s  u_s · Σ_{returns r at s} ( σ_r E_s(r) )^p · ( 1 + s·A_r )          u_s = the length of a unit at scale s
    C = Σ_s Σ_ℓ ∫ Z_{s,ℓ}(t)² dt
    Q = (W / T) / (C / T)^(p/2)                                                 T = sounding length;  1 < p < 2

**Limits.** The voice's range, steps and breath; what a listener can hold (home is known; a kind of section is the same notes each time; few kinds; a few places in the octave); the bar and the words' stresses (part 3).

**Solution.** For each scale, the best journey J of n_s units for that scale's real unit length (solved by number; with s = 0 it is version 1's closed form, the mirror of memory). Then

    Φ(t) = Σ_s A_s · J_s( the place of t in its unit at scale s ),      A_s² ∝ a_s^(2/(2−p))
    X_ℓ(t) = Φ(t) / L   for every stream ℓ
    Q_max = L^(p/2) · ( Σ_s a_s^(2/(2−p)) )^((2−p)/2)

a_s is what a path of such journeys returns for its effort at scale s. The song is any setting of notes, chords and copies, inside the limits, whose streams follow Φ.

## 1. The object

| Part | What it is | In the path |
|---|---|---|
| Tune | notes: pitch and length; rests | **tune** stream: scale steps to the nearer home pitch, 0 to 3 |
| Harmony | a chord at every moment | **harmony** stream: the chord's root, in fifths from the home chord, 0 to 5; **between** stream: 0 if the tune's note is a tone of the chord, 1 if not |
| Rhythm | where each note begins in its bar | **bar** stream: 0 on the bar's first beat, 1 on another beat, 2 between beats |
| Tempo | beats a minute | sets H in beats (H is 4 seconds) |
| Matter | which lines and sections are sung again | **Not in the path.** A limit (H1). Tried as a fifth ladder and withdrawn (`EQUATIONS_v1.md` 2.6) |
| Bass | the lowest note at every moment | **Not yet in the path.** Proposed stream: 0 on the chord's root, 1 another chord tone, 2 otherwise. Unread: the yardstick's songs carry no bass |
| Words' stresses | a stress on every syllable | **Not yet in the path.** Proposed stream: 1 where a stressed syllable falls off the beat or an unstressed one takes the bar's first beat. Until then a limit |
| Its own home | home pitch, home chord, the bar's first beat; its bars, lines, sections | every stream is counted from the song's own home; the parts are the scales |

**Assumed:** that a step is the same size in every stream; the rungs themselves. They are MOTION's. Time is sounding time (bars of silence change nothing: T8 exact), and every stream is relative (transposing changes nothing: T7 exact).

## 2. What is maximised

**The idea.** A listener holds how far the song has gone from home. While it is away a store fills; what it holds fades as memory fades; when the song comes home the store pays out. **A return is worth more the more it pays, and more again if it was seen coming.** Going away costs effort. Q is the worth of the song's homecomings for the effort of its goings away.

- **Home at each scale is where the larger journey stands** (the mean of the holding unit). *Assumed, with a reason:* a bar in the far part of a line is not far from where the listener now stands. Lerdahl's tension, inherited down a tree, is the same thought.
- **One store at each scale, counted in that scale's own units.** A finished unit is held as one thing. *Assumed* (the chunk of memory research); the exponent ½ and the offset of one unit are *borrowed* from ACT-R.
- **A fall is one homecoming however many steps it takes;** what is paid leaves the store. (MOTION section 12.)
- **Effort** is the square of distance over time, counted stream by stream. **The store is one** and takes the streams' sum. *Assumed;* the consequence is the breadth law (5.1c), checked.
- **Worth** is (what the store paid)^p, counted for the length of the unit returned to. **1 < p < 2 is forced:** at p ≤ 1 the best journey is the shortest there is, at p ≥ 2 it is one journey as long as the song (`code/equations_checks_v1.py` part A).
- **The return foreseen** (new). A path coming down toward home at a steady pace is a return the listener can see coming, and it is enjoyed ahead: by exp(−t_go/H) when it is t_go away. *Borrowed:* savouring (Loewenstein 1987); dopamine in the caudate before the peak of pleasure in music and in the accumbens at it (Salimpoor et al. 2011); Huron's tension response. H is the span of the felt present, 2 to 8 seconds in what I have read; I take 4. s is how much a return seen coming adds at most; 1, 2 and 3 give the same shapes and the same ties (below); I take 2.
  - *Two forms of this term failed first and are kept* (`code/equations_foreseen.py`): "any fall counts by its length" was best served by a plateau sinking by a hair's breadth; "count by how far home the path has come" by a leap, a half drop and a hover. A return is seen coming by the **pace** of the approach.
- **The ratio** makes Q blind to the size of the whole path. How far a song goes is set by the limits.

**It is one thing, not a list.** No weights. Scales and streams are added because effort adds and each return is paid once. How effort divides among them is solved, not chosen (5.1).

## 3. The limits

A song inside all of them is **sound**. They are not maximised.

| | Limit | From | Standing |
|---|---|---|---|
| V1 | **Range.** The tune's span S ≤ R − w | FORMULAS, the range | Read: not killed, weakly |
| V2 | **Steps, and the turn back** | FORMULAS L4 | The turn back follows from V1. *Version 2 now derives the steps home, as the best fall where units are short (5.3)* |
| V3 | **Breath.** A line is 2 to 6 seconds, 8 at most | the engine | Held by the engine |
| H0 | **Home is known:** the song stands at home more than anywhere else | the object: a home seldom stood at is not the home heard | **Q does not supply it.** The solver sets the field on a ground |
| H1 | **Hearings.** A kind of section is the same notes each time, or nearly; few kinds; the last section one already heard | FORMULAS L7 | A floor only. **Q does not hold it** |
| H2 | **Places.** Five to seven pitches to the octave | FORMULAS L1 | Derived there given one cost; unread |
| H3 | **The song's own matter is small:** 4 to 8 notes | FORMULAS L8 | Arithmetic |
| B1 | **Stress** on the beat | the engine | To become a stream |
| E1 | **The end** at home | follows from Q: a store not paid by the end is lost | Kept by the solver |

**The identity floors, given back whole and named:** `whole_floor` (its B killed; by its build it cannot meet "every song") and `whole_any` (cannot tell a song from itself with the tune destroyed): **left out.** The join "own and bound": **left out of Q**; H1 is what remains of it. **FORMULAS:** L2 is the object's home; L3 (two cheapest) is now *contradicted* by 5.1b and I do not know which is right; L5 is a rival ground for "how long"; L6, L9, L10 and section 8 were withdrawn, suspended or killed and are left out.

## 4. How it is solved

1. **Choose the lengths and the tempo:** beats to the bar, bars to the line, lines to the section, the number of sections. By 5.1b: three or four at the scales of lines and sections; four to six bars to a line; inside the bar the count matters little. The words decide where they can.
2. **Solve each scale's best journey** for its unit's real length (`best_shape`: a climb of the account's own reading from five shaped starts and three random ones).
3. **Add them into the field** Φ, each sized by the law of shares. In the bar the first beat is home and the journey runs from the second beat to the next bar's first; above the bar the last unit is home.
4. **Order the sections and give each kind its level** (`best_levels`), under H1. Version 2's own best order is home, far, release, home (5.2).
5. **Set the field on its ground** (H0), and **share it among the streams**, each in proportion to its room.
6. **Write:** for each bar a chord at harmony's share of distance; for each beat the rhythm (where the bar stream's share is high a note begins between beats and is held over the next); for each note the pitch, by step, nearest the tune's and the between stream's shares. *Free:* which chord and which note at a given distance.
7. **End at home.** 8. **Read Q** and its shares against the ceiling and the law.

**Does the solver solve Q?** (`code/equations_checks_v2.py`, `equations.py`. These are checks of the solver, not evidence for Q.)

| Check | Result | Expected (committed first) |
|---|---|---|
| Grid 4×4×4×2 at 120 a minute: the field | Q 2.190; shares of effort 0.09, 0.26, 0.62, 0.03 | |
| Law of shares for that grid | 0.09, 0.26, 0.62, 0.03; ceiling 2.194 | |
| A blind climb starting from the field | 2.191 | "within 3%": met (0.05%) |
| Three blind climbs from random starts | 1.642, 1.629, 1.732 | "below the field": met |
| Grid 4×4×4×4: the field; the ceiling | 2.688; 2.690 | |
| In the field: bar and line | top in the first unit away, then falling | met |
| In the field: sections | top late, one unit of release | met |
| Random songs (60) | Q 1.506, sd 0.149; no lower backwards (0.47 of them) | |
| Songs written to the field (40 of each of five orders) | Q 2.37 to 2.84, sd 0.11 to 0.22: 5.8 to 8.9 random sds above | "above the random mean on 0.9": 1.00 |
| Written songs lower backwards | 0.95 to 1.00 | "0.9": met |
| Gross damage lowers written songs | pitch 1.00, length 0.88, chord 1.00, all 1.00 | |
| Lines shuffled; sections shuffled | 0.97; **0.72** | |
| Written notes against the field, beat by beat | correlation 0.93 (sd 0.01) | |
| Spectrum by octave bands: field; written songs; random songs | −1.25; −0.08 (sd 0.36); 0.15 (sd 1.76) | the notes do not carry the field's spectrum |
| Two written songs of one order apart; two random songs | 0.105; 0.259 | narrower than they should be |
| A written song as notes (A B A B) | lines on ii ii IV I, ii ii V I: far first, home by fifths; a tune of D E E E … C; the home section's last line I I I I on a held C | **dull** |

## 5. What follows from them

Marks: **Derived** (from Q, checked by number), **Derived given** (one named thing granted), **Assumed**, **Not reached**.

### 5.1 The exact results

**(a) The law of shares, and the ceiling.** If scale s returns a_s for its effort and x_s is its share of the effort, Q = Σ_s a_s x_s^(p/2), so the best division is x_s ∝ a_s^(2/(2−p)) and Q_max = (Σ_s a_s^(2/(2−p)))^((2−p)/2). Test songs checked the algebra by hand. *By number:* 2.190 read against 2.194 (two sections); 2.688 against 2.690 (four); the climb's shares equal the law's to two figures.

*New in version 2:* a_s is no longer the same at every scale. A return can be seen coming for longer where units are longer, so a_s rises with the unit: 0.93 (beat), 1.38 (bar), 1.86 (line), 2.04 (section). **The shares follow: 0.05, 0.15, 0.35, 0.46.** Version 1's "journeys alike in size at every scale", and the 1/f spectrum that went with it, are withdrawn: the field's spectrum is now steeper (−1.25).

**(b) How many units to a journey.** a(n) / (ln n)^((2−p)/2), by the unit's length (`code/equations_v2_units_output.txt`; p = 1.3, s = 2; best in bold):

| The unit | n=2 | 3 | 4 | 5 | 6 | 8 |
|---|---|---|---|---|---|---|
| a beat (H/8) | 0.698 | 0.786 | 0.828 | 0.851 | **0.864** | **0.872** |
| a bar (H/2) | 0.698 | 1.085 | 1.229 | 1.268 | **1.302** | **1.301** |
| a line (2 H) | 0.698 | **1.657** | **1.659** | 1.631 | 1.596 | 1.548 |
| a section (8 H) | 0.698 | **1.821** | **1.823** | 1.792 | 1.754 | 1.679 |

- **At the scales of lines and sections three and four tie, for s = 1, 2 and 3 alike, at p = 1.3.** At p = 1.2 threes lead by 4%; at p = 1.4 fives and sixes lead.
- **p = 1.3 was fixed in version 1 by "twos and threes tie". That tie is gone.** The same p is where threes and fours now tie. I did not refit it, and I count this as a coincidence noticed, not as a second support.
- **Twos stand at 0.38 to 0.42 of threes and fours** at those scales: a journey of two has no unit of fall in which its return could be seen. *Limit of the reading:* the return foreseen is read only in whole units of its own scale. An approach that lies inside a pair's one away unit is not seen. So twos may be under-read; I cannot say by how much.

**(c) The breadth law.** (Σ_ℓ Z_ℓ)² ≤ L·Σ_ℓ Z_ℓ², so for a given effort the store is greatest when every stream stands equally far: Q_max gains L^(p/2). Checked in version 1 on a bare grid: two streams in step 1.922 (law 1.922), three 2.501, four 3.016; the second stream a beat late 1.630; two streams dividing the scales between them 1.225, no better than one. The term added in version 2 touches only the worth, which reads the streams' sum, so the law stands. A one-note chant whose rhythm alone makes the journeys reads 0.965 where random songs read 1.506 (sd 0.149).

### 5.2 The large facts

| Fact | Mark | How |
|---|---|---|
| **A home note** | **Assumed.** | The object brings its home. Derived only: one home to each holding unit; the end at home |
| **A regular beat** | **Derived in part.** | Every journey at a scale meets the same trade, so the best count is the same each time and the returns come evenly. Strict evenness is not forced where counts tie |
| **In twos and threes** | **Threes: derived given** p. **Twos: not reached, and contradicted.** | 5.1b. Fours tie with threes. FORMULAS L3 derived two as cheapest on another ground; the two pages now disagree |
| **A small scale** | **Not reached.** | Limit H2 |
| **Short phrases** | **Derived.** | A line is the journey of four to six bars; a section of three or four lines |
| **In pairs** | **Not reached.** | 5.1b. Version 1 had it; version 2 lost it |
| **Repetition** | **Not reached.** A limit (H1). | Q is blind to whether matter has been heard |
| **Steps, and the turn back** | **Steps home: derived. Steps out: not.** | Where units are short the best journey goes out at once and comes home by even steps (9 7 5 0), because only a paced approach is seen coming. That is a leap filled by steps. The turn back after a leap follows from the range (V1) |
| **A refrain that differs from its verse** | **Reached in one thing only.** | Under H1 a kind has one level, and Q wants several levels: one section sung throughout has no journey of sections. Which kinds and what differs: not reached, and Q's own best order is not the one songs use |

**The order of sections** (`code/equations_form4.py`; levels only, at most three kinds, the last section heard before; expectation committed first and met on all four counts):

| | Best | A A B A | A B A B | A B A B C B |
|---|---|---|---|---|
| Four sections | **A B C A** with A home, B far, C half-way: 1.350 | 0.495, 7th of 10 | 0.614 | |
| Six sections | A A B C B A, A B C B A A: 1.439 | | 0.614, 83rd of 106 | 0.614, 84th of 106 |

**By version 2 the best song goes home, far, a step of release, home; and two kinds of section cannot do it,** because two levels cannot make a step of release. Songs mostly use two or three kinds in pairs. This is against the set. (Version 1's three readings of the same question are in `EQUATIONS_v1.md` 5.2; none picked out songs' forms either.)

### 5.3 The path facts

| Fact | Mark | What the equations say |
|---|---|---|
| **Departure** | **Derived.** | At once. Where units are short the journey's first unit is its top. The paper: a line's first note is its most surprising (4.3 bits against 2.8) |
| **Where the top stands** | **Derived for both scales, from H alone.** | Early where units are shorter than H, late where they are longer; the turn comes at about H to 2H for s of 1, 2 and 3 alike. The line: first quarter (Window 124). The song of six sections: the fourth, centred at 0.58, with one section of release; of eight: 0.69. The engine holds 0.65 to 0.85 with a short release (749.17) |
| **How far** | **Derived** in proportion; **not reached** in size. | The law of shares: most effort where a return can be seen longest. Q is blind to the size of the whole |
| **How long** | **Derived given** p. | 5.1b |
| **The return** | **Derived.** | By steps where units are short; with one step of release where they are long; never at once unless the journey has only two units |
| **The cadence: every stream home at once** | **Derived.** | The breadth law |
| **Each rise above the last** | **Derived**, by nesting only. | A unit's journeys ride on the larger journey under them |
| **Time's arrow** | **Derived, strongly, for the field; weakly borne out on a plain tune.** | The field walked backwards reads 0.29 of itself (version 1: 0.68). Test songs' nursery tune: 1.467 forwards, 1.447 backwards. Random songs: no difference |
| **The spectrum** | **Withdrawn as a result.** | Version 1's 1/f came from equal shares, which are gone |
| **Tempo** | **Not reached.** | Q now reads it and prefers slow; I do not trust that (Standing) |

## 6. What a great song is, by these equations, as against a merely sound one

**A sound song** stays inside the limits: it can be sung, held, and scanned.

**A great song is one that makes a journey at every scale and in every stream at once, and whose every return is seen coming for as long as it can be enjoyed.** Inside the line that means going far at once and coming home by steps. Across the song it means rising to the far point late and taking one section to come down. The streams leave and land together. Q is how nearly a song does this, and Q ranks any two songs.

At the top, Q_max = L^(p/2) · (Σ_s a_s^(2/(2−p)))^((2−p)/2): **breadth** (how many streams travel together), **depth** (how many scales carry a journey), and **foresight** (a_s is greatest where the return is seen longest).

What is lost by what, on a bare grid of four scales, one stream (`equations_checks_v2.py` part D):

| | Q | of the best |
|---|---|---|
| Each scale's best journey, sized by the law of shares | 2.688 | 1.00 |
| No journey inside the bar | 2.644 | 0.98 |
| No journey of bars within the line | 2.542 | 0.95 |
| No journey of lines within the section | 2.314 | 0.86 |
| No journey of sections | 2.171 | 0.81 |
| Journeys only of sections | 2.044 | 0.76 |
| **Version 1's field** (slow rise, return at once, alike in size) | 1.225 | 0.46 |
| Journeys only inside the bar | 0.917 | 0.34 |
| The same values in a random order of beats | 0.825 | 0.31 |
| **The field walked backwards** | 0.774 | 0.29 |
| The same values, the bars in a random order | 0.765 | 0.28 |

**Six questions this puts to a printed score,** in the order of what they cost:
1. Read backwards, would it be as good? (It should lose seven tenths.)
2. Is every stream alive: do tune, chords and rhythm leave and land together? (One of three doing it all: half lost.)
3. Do the sections make a journey: a far one late, and one that comes down before the last? (None: a fifth lost.)
4. Do the lines of a section make one: a top, a step down, home? (None: a seventh.)
5. Inside the line, does it go far early and walk home? (None: a twentieth. Backwards: far more.)
6. Is each homecoming one the listener could see coming, by a steady pace toward it?

**What these equations leave out, and I think wrongly:** which matter it is. Two songs with the same paths read the same whatever their tunes. And the small scale: by these numbers almost nothing inside the bar matters, which no writer of tunes would grant.

## 7. Why it is not a recipe

**How many songs solve it.** The field is one, once lengths and tempo are chosen. The songs are not: Q is blind to which chord stands at a given distance, which note (above home or below), the key, the words, and which matter returns. At least two pitches are open at nearly every note: more than 2^200 solutions of one field for a song of 200 notes. Near-ties are free: three or four units at the large scales, four to eight at the small.

**The path yardstick and the clone test on Q** (test songs'; `code/equations_path_test_output.txt`; expectations in `code/equations_v2_expected.txt`):

| Mark | Version 1 (test songs' rerun on the current yardstick, 20:09) | **Version 2** (my run, current yardstick) | Expected for version 2 |
|---|---|---|---|
| T1 to T6 read differently (median change, in sds) | 0.30, 0.27, 0.60, 0.94, 0.87, 0.56 | **0.28, 0.36, 0.66, 0.81, 0.85, 0.67: all met** | "all differ; backwards above 0.59": met |
| T7, T8 exact | exact | **exact** | met |
| T9 not a count of returns | met; R² 0.058 | **met; R² 0.056** | met |
| T10 gross damage lowers, every song | 0.46: failed | **0.43: failed** | "fails near a coin": as said |
| T11 clone test | four marks of five | **four marks of five** | "three or four": met |
| …no collapse; no single attractor; many maxima; no template | all four met | **all four met** (ends apart on 0.95 of seeds; the ten best 0.275 apart where 0.264 is asked) | |
| …no part collapses | form 0.00: failed | **form 0.04: failed.** Chord motion 0.77, section order 0.83, the rest 0.96 to 1.22 | "form near 0": as said |

*(In version 1's page I reported three marks of five. That run used a copy of `path_test.py` taken before test songs' amendments of 17 Dec; theirs is the reading to keep.)*

**Test songs' counterexample probes** (their `counterexamples.py`; percentile among made-up songs):

| Probe | Version 1 | **Version 2** | Expected for version 2 |
|---|---|---|---|
| nursery | 1.293, 89th | **1.467, 49.5th** | |
| retro (the nursery backwards) | 1.363, 95th | **1.447, 46th** | "nursery above retro": **met, by 1.4%** |
| ends_away | 1.135, 44.5th | 1.328, 25.5th | "below nursery": met |
| **through: nothing returns, a random walk, random chords** | 1.076, 24th | **1.657, 81.5th** | not called. **Against the set** |
| vamp; two_chord | 0.5th; 0.5th | 0.5th; 0.5th | "still low": met |
| noise | 0th | 0.5th | "low": met |
| tempo 60 and 180 | identical | 1.478, 1.463 | "differ": met |

**The solver leans lightly:** it writes once to the field and does not climb Q. A blind climb ends a quarter below the field anyway.

## 8. Every constant, and where it comes from

| Constant | Value | Source |
|---|---|---|
| p, how fast a return's worth grows with what it pays | 1.3 | **Bounds derived** (1 < p < 2). **Value:** fixed in version 1 by a tie that version 2 has undone; it is now where three and four units tie at the large scales. Not secure |
| H, how far ahead a return is enjoyed | 4 seconds | **Borrowed** range 2 to 8 s (the felt present). Not fitted. Where the top stands turns on it: early for units under H, late for units over 2H |
| φ, how well a stretch is held (version 3) | 0 to 1 | The same memory k over earlier sections; agreement of two lines = same degree (half) and same chord (half), laid from their starts. The halves are **assumed** |
| s, how much a return seen coming adds, at most | 2 | **Assumed.** 1 to 3 give the same shapes and the same tie; the shares of effort and the size of time's arrow do depend on it |
| Memory's exponent and offset | ½; one unit of the scale read | **Borrowed** (ACT-R); "of the scale read" **assumed** |
| Effort: the square of distance; squares add over streams; the store takes their sum | | **Assumed** |
| Worth counted for the unit's length | u_s | **Assumed** |
| The rungs and the streams' room | fifths 0 to 5; tune 0 to 3; bar 0, 1, 2; between 0, 1 | **Assumed** (MOTION) |
| Tempo where a song gives none | 120 a minute | convention |
| In the solver only: the ground at the field's middle; the top given 0.75 of the streams' room; a step's cost 0.15; the free draws; range an octave either side of home; one chord a bar; a kind's level 0, 1 or 2 | | **Free choices** of the writing |

## 9. What would show it false

On kept songs, which I do not open; each a reading for another window under a rule committed first.

1. **Where the top stands, by the unit's length.** In kept songs the top of a line's journey of bars is not early, or the top of the song's journey of sections is not late. And the new prediction: **for lines within a section (units near 2H) the top is the second line of four, with the third a step down.** And: **at slow tempos, where a bar is longer than H, the line's top moves later.**
2. **Time's arrow.** Kept songs read no lower on Q backwards. (The field loses seven tenths; random songs nothing.)
3. **Shares.** In kept songs the effort does not sit mostly at lines and sections.
4. **Threes and fours.** At the scales of lines and sections kept songs group in twos far more than in threes and fours. *I expect this to go against the set.*
5. **Statement B,** as the final exam. Q now reads tempo, so a pass that vanishes when tempo is held does not count.
6. **The writer's judgment of the printed score** of songs written to the field by the engine's own writers.

**Already against it** (all said in Standing): the wandering song at the 81.5th percentile; twos; A B C A as its best order; almost nothing inside the bar; slow preferred; repetition and home outside Q; the vamp at the bottom; form 0.04.

## 10. What I read and borrowed

ACT-R (Anderson and Schooler 1991): memory's fading. Lerdahl 2001, Lerdahl and Krumhansl 2007: tension inherited down a tree (a parallel). Farbood 2012: tension read in a moving window (a parallel; her window is of the order of H). Chunking (Miller 1956; Cowan 2001). **Loewenstein 1987** (anticipation and the valuation of delayed consumption): the form of the foreseen term. **Salimpoor et al. 2011:** anticipation and peak are two phases with two sites. Huron 2006: tension before the event. Voss and Clarke 1975: 1/f (no longer claimed). Research vectors' page (head only, after my post): that what the present tells of what follows is a quantity in its own right; I have not used their mathematics.

## 11. The gaps, in the order I would take them

1. **Copies under a climb.** Version 3 lets matter in through foresight and answers the wandering song and F2, but a blind climb still dissolves every copy (form 0.00). Either the reading of what is held must be sharper (research vectors' labels), or holding copies alike is truly a limit.
2. **The solver and the order of sections under version 3.** The solver writes every section as new matter; for held matter the best journeys and counts differ (pairs; home at once). The order of sections should be read again with φ: A A B A and verse-refrain pairs may now stand where songs put them. Not run.
3. **The small scale.** By these numbers nothing inside the bar matters. Either H is not one span but one for each scale of hearing, or the worth of a small return is not counted for its length.
4. **Home known inside the quantity;** tempo; the bass and the stresses as streams; rungs alike across streams.

## Files

| File | What |
|---|---|
| `code/equations.py` | Q (path, scales, account with the return foreseen) and the solver (`best_shape`, `journey`, `field_grid`, `best_levels`, `write`); P = Q for the yardstick. `equations_posted_v1.py` is version 1's |
| `code/equations_clock.py` (version 4 on trial), `equations_realtime.py` and output, `equations_clock_probes_output.txt`, `equations_clock_grid_output.txt`, `equations_clock_path_test_output.txt`; `equations_form5.py` and output; `JOIN_design_formulas.md` | version 4's derivation and readings; the order of sections under version 3; my design for the join |
| `code/equations_known.py` (version 3's module: P = Q with KNOWN = 1), `equations_known_probes_output.txt`, `equations_known_path_test_output.txt`, `equations_known_checks.py` and output, `equations_known_units_output.txt` | version 3: the return known, its expectations and readings |
| `ATTACK_round1.md`, `attack/` | round 1 of the attack on the other two sets, and my answers to theirs |
| `code/equations_foreseen.py`, three outputs | the new term on one scale: three forms, two withdrawn |
| `code/equations_checks_v2.py`, output | S: each scale's journey. C: field against blind climbs. D: what lowers Q. E: the solver's songs. G: spectrum |
| `code/equations_v2_expected.txt`, `equations_v2_probes_output.txt`, `equations_path_test_output.txt`, `equations_v2_units_output.txt`, `equations_form4.py` and output | version 2's expectations and readings |
| `EQUATIONS_v1.md`; `code/equations_checks_v1.py`, `equations_v1*`, `equations_sum_*`, `equations_heard_*`, `equations_form*.py`, `equations_copies.py`, `equations_refrain.py`, `equations_chant.py` | version 1 and everything tried and withdrawn on the way |
