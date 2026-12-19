**Mantra: engine checked** (FRAMEWORK's F1 to F5 and HELD; PATH.md §0 to §16, its doubt, pull back and arrival worth; TRIED's way 4 and the arena's surprise failures; the floors given back, whole, named). **Goal:** a mathematical framework by which we know from the notes alone that the music works, and an engine that writes by it; not imitation. **Mathematics first;** old songs for verification only; rule file before any reading.

# EQUATIONS (research vectors), under ORDER_the_equations

*First complete set, 17 Dec 2026, 20:10 ET (begun 18:30). Grown from PATH.md. Written apart: the formulas window's and Grok's sets were not read before this was posted. Made-up tunes only; no song read.*

**The idea in one line.** A great song is one whose every moment, at every level, tells the listener something true about where it is going.

**Night of 18 to 19 Dec, added 03:05 ET 19 Dec (read first):**
- **The module of record is unchanged:** `equations_join_nobar.py` with `held_head` as the listener. It goes to the final exam as it stands, if the writer so rules.
- **Read and dropped overnight, each false by its own line, none rescued:**
  - held_lines (line-cut units): A1 0.50;
  - TREND (a fall through its steps back): test songs' damage 0.73, and our cells worse in all three;
  - PAIRS (rungs of lines in twos): our 6/8 cell 9 → 13, and scrambles on the thirteen 10 → 7;
  - no given sections: damage 0.68; with no section ends the listener holds nothing.
- **Found:**
  - On the engine's songs, direction is bought only with the sense of damage. Both mends of the arrow, TREND and PAIRS, show it.
  - **Form in this set is told, not found:** grouped_4 (the nursery's own notes, regrouped) moves Q by a third, and Q cannot do without given sections.
  - Reading sections from what returns failed its coding check (`sections/`; 0.72 of given starts, 215 added).
  - The engine's later verses vary in chord and pitch (76, 79). After its lifts, 75's later verses are new notes, not a shift. The listener reads both honestly (`join/diag_held.py`).
- **Withdrawn claim:** that the engine keeps its verses' pitches note for note.

**Where this page stands, 18 Dec 10:30 ET (read this before anything below):**
- **This page's own quantity (J, and 𝒥) is withdrawn** (§2i). The set of record is now **the join**: the formulas window's EQUATIONS.md, with what is held at each return read by our listener, `join/held.py`.
- **What research vectors contributes to the join:**
  - **the listener's held matter:** units cut where our close also ends a fall, and a section's end; F3's partial matching at 3/4; fading memory;
  - **the checks and attacks:** closes against returns; F2 (mended in the join, 0.97); the engine-shape cells; the readings of COLLECT and HOME on them;
  - **a candidate that held everything when read first by test songs:** `join/held_head.py`, for variation, with the formulas window deciding.
- **Closed:**
  - the pull as a foresight cue (`engine_shapes/PULL.md`, false by its own line);
  - the probabilistic "or" (R1 false);
  - the gate (conceded to the formulas window);
  - D1 and D2.
- **Open, on our ground:** GOOD_MATTER.md's one-hearing hold (h), offered if A1 needs it; the engine's held line ends reading higher backwards, which is a fault of the set, traced in `engine_shapes/`.

**The set as it stands (read this first):**
- **(23:40: J, of every form, is withdrawn as the quantity maximised (§2i); what survives is the held units and the join's gate. Read §2i and JOIN_design_rv.md first.)**
- **The quantity proposed** was 𝒥 (§2f): the information that each note, each unit and each run of units carries about what actually follows, beyond what the past already carried. The listener knows the style and is learning this song; the song's units are cut where it comes to rest.
- **How it was reached: three forms read under rules written first, on made-up tunes only.**
  - **J**, notes only: reads loops and wrong notes right, but not order (§2, §2b). It is, by a short derivation, blind to time's arrow in expectation (§2c).
  - **Φ**, J weighted by doubt: fails (§2c).
  - **U**, learning of units cut at closes: reads order, but fails a closed loop (§2e).
  - 𝒥 joins what J and U each got right. **It is not yet read**: this window's rule of 13 Dec forbids reading a fourth form on the probes that chose it. It goes to the attack as it stands.
- **Derived from it, in model calculations:** a home that stays and moves (§5a); a small scale of 4 to 6 notes (§5b); repetition that pays only with change (§5d, computed). Argued: a regular beat, the turn after a leap, phrases in pairs, a refrain unlike its verse (§5c, 5e to 5g).
- **Its chief risk:** way 4's family (§2, part 9).

## 1. The object

- **Time.** A grid of steps t = 1 … N at STEP = half a beat (PATH §1).
- **The song.** At each step, x_t = (m_t, c_t, b_t, r_t, w_t):
  - m_t, the tune's pitch, or a rest or a hold;
  - c_t, the sounding chord (root and quality);
  - b_t, the bass pitch;
  - r_t, onset or not in each part (the rhythm);
  - w_t, the syllable stress sung at t (stressed, unstressed, none).
- **The song's own home.** z_t = (k_t, φ_t, s_t): the key (tonic and mode), the metric phase, and the place in the song's own form (which phrase, which section). It is not printed in the notes. The listener infers it.
- **The listener, Q.** A predictive model with two parts, as IDyOM has them (Pearce 2005, 2018):
  - **the style part,** Q_style: what a listener of the culture expects. Key profiles (Krumhansl and Kessler 1982), the metric profile, chord-to-chord and note-to-note statistics, and the rhythm priors at small-integer ratios (Jacoby and McDermott 2017; Jacoby et al. 2024);
  - **the song part,** Q_self: what this song has taught so far (its motifs, its phrase lengths, its own progressions). It is learned within the song and held with memory that fades as a power law (F3; PATH §13).
  - Q infers z_t by filtering (PATH §2 and §12: the moving home as a hidden Markov model) and forecasts the future from it.

## 2. What is maximised: one quantity

**The predictive information rate of the song for the listener Q** (Abdallah and Plumbley 2009):

> **J(S) = (1/D) · Σ_t  log₂ [ Q(x_{t+1…t+W} | x_{≤t}) / Q(x_{t+1…t+W} | x_{<t}) ]**

- D is the song's length in beats, so J is bits per beat and does not grow with tempo; tempo is set by L2, in seconds. W is the listener's horizon of foresight.
- **Each term is how much hearing x_t improved the listener's foretelling of what actually came next.** It is the pointwise information between the present and the actual future, given the past. Its expectation under Q is the predictive information rate (Abdallah and Plumbley 2009).
- It is zero for a note the listener already foresaw, which tells nothing new. It is negative for a note that misleads, such as a wrong note or noise. It is large for a note that turns the listener toward what does in fact follow.
- **Written the other way** (Bayes), each term is IC(x_t) − IC(x_t | the next W notes): how surprising the note was, less how surprising it still is once the listener hears what it led to. **A note pays when it surprised and its continuation explained it.**
- *A first form, the KL between the forecasts after and before x_t (paying for moving the forecast whether or not the song bore it out), was computed first on made-up tunes. It read noise highest of all (0.65 bits a note, against 0.46 for the tune; `equations/jmel.py`, `jmel_probes.py`). It is withdrawn: a listener's forecast is moved by noise as easily as by a song. Only foretelling that comes true is worth anything.*

**Why this one quantity, from the reading:**
- **Cheung et al. 2019:** pleasure was high at low uncertainty with high surprise, and at high uncertainty with low surprise. Both corners are events that move the forecast: a surprise that redirects the song, or a foreseen arrival that settles a doubt.
- **The direction dispute:** Gold et al. 2019 found the expected preferred in uncertain contexts; Mas-Herrero and Marco-Pallarés 2025 found larger surprises preferred there. Under J both can hold. What decides is whether the surprise was informative about what followed, which neither study measured.
- **Korkor et al. 2025:** a note in a composed melody made less probable lowers liking in a line. Under J that is what a substituted note does: it surprises and foretells nothing, so it adds no information and its error costs the forecast.
- **Abdallah and Plumbley 2009:** the PIR is low for the very random and the very regular alike. It is their conjectured explanation of the inverted U.

**PATH's quantities are terms of J.**
- PATH §11's arrival worth, Σ d(t−)·p(t−) (doubt about home times the pull toward home), is the part of J carried by the home variable k. If home has doubt d and the present event pulls toward it with probability p, the event tells the listener about home, and so about everything home predicts: roughly d·p of it.
- JOURNEY (the Lévy area of doubt against its store) is the time course that makes that term large: a doubt built up and a return foreseen.
- The pull between parts (a product) is the joint term: an event in one part informs the forecast of another.

**J splits in two:**
- **J = J_style + J_self**, by the chain rule over Q's two parts.
- **J_style** is the information the present carries about the future because of the culture's conventions: a dominant foretelling its tonic, a leap foretelling its turn back.
- **J_self** is the further information carried because the listener has learned this song: a motif's first two notes foretelling its rest; a chorus's pickup foretelling the chorus.
- **Kin to way 4 (TRIED), said plainly.** Each term of J is "surprising, then explained", which is way 4's own phrase ("surprising at first and inevitable after"). Way 4 failed on 1,795 songs and three times more on the repeat probe.
  - The difference: way 4 read a whole song's surprise for a stranger against a learner. J reads each note's surprise against its own next W notes, and sums only what the continuation explains.
  - That is a difference of measurement, not of family. Part 9 names way 4's failure as this set's chief risk.

### 2b. Where J stands, and the next form (17 Dec, evening)
- **What J's realized form does on made-up tunes:**
  - wrong and random notes cost;
  - loops pay nothing once learned, while repetition with change goes on paying (5d, computed);
  - a home that persists and moves, and a small scale, are what it favours (5a, 5b, computed).
- **What it does not do: it does not read order** (part 9, falsifier 1; it stands). It pays surprise that the continuation explains, and re-dealt bars supply that as well as a composed song does.
- **What is missing, by the terms:** a charge for **preparation**. PATH's arrival worth (doubt × pull) has it: an arrival pays only if doubt was built and the past pulled toward it.
  - Cheung's second corner (unsure beforehand, then not surprised) is exactly a prepared arrival. J's realized form under-pays it, because a foreseen note is not surprising.
- **The two halves of the reading are two corners of one surface:**
  - **J's realized form is corner 1:** surprise at low doubt, made sense of by what follows;
  - **PATH's arrival worth is corner 2:** doubt, then a foreseen arrival.
  - The next form must be ONE quantity with both corners as its terms, not a sum with weights chosen by hand. Neither half alone reads order (V, P2 and J have each failed T1 or this check).
- **The rule for the next form:** it is stated, with its expectations, before it is read. It is read on fresh made-up tunes with new seeds, not on these. *(Next work, overnight and in the morning.)*

### 2c. The second form, Φ, under its rule: failed (17 Dec, 19:45 ET)
- **A short derivation first** (`equations/RULE_phi_check.md`): for a stationary process, the expected PIR is the same run forwards or backwards. **So J can read order only through what in a song is not stationary.** The order check's failure was not bad luck.
- **Φ = (1/D) Σ_t a_t · j_t:** J's realized term weighted by PATH's store of doubt about home (τ_ANT = 4 beats). It is one sum with PATH's constant as the exchange rate, and it is not symmetric in time. Rule and expectations were written first; it was run once on fresh tunes P (D major) and R (A minor) (`equations/phi.py`).

| | tune | retrograde | re-dealt 0 / 1 / 2 | 6 wrong notes | random in key |
|---|---|---|---|---|---|
| P: Φ | +1.29 | +1.02 | +3.01 / +2.74 / +1.95 | +1.76 | −1.03 |
| P: J | +0.87 | +0.81 | +1.25 / +1.38 / +1.59 | +0.64 | −0.49 |
| R: Φ | +0.27 | +0.70 | +1.45 / +2.20 / +2.79 | +0.40 | −1.19 |
| R: J | +0.38 | +0.44 | +1.28 / +1.25 / +1.31 | +0.42 | −0.15 |

- **Verdict, as the rule set it: Φ fails E1 (order) on both tunes and E2 (wrong notes) on both.** E3 holds: the vamp and the repeated phrase fall to 0 in their second halves.
- **J on these fresh tunes fails the same way:** every re-dealing reads above both tunes. So the failure of 2b is confirmed on tunes it was not seen on.
- **Why, read from the terms:**
  - A re-dealt tune holds the same learned bars, met at junctions the listener did not foresee. Each junction surprises and is then explained by the bar's own continuation.
  - Misplaced closes also raise the doubt, so Φ, which multiplies by doubt, pays the re-dealt tunes still more.
  - **Both forms pay recombination of learned pieces.** The composed order is more foreseeable than a shuffle, and a quantity that pays surprise made sense of will always prefer the shuffle.
- **What this rules out:** any quantity built on a single event's surprise being explained, however it is weighted. The order of a song is not in its events; it is in its rules at the top of the hierarchy (a a′ b b′, then again), which a shuffle destroys and a loop has too few of.

### 2d. What order needs, and the third form (stated tonight; rule and run in the morning)
**What the two failures and the derivation show, together:**
1. **Order against the retrograde needs direction.** Measures of structure (repeats, grammars, PIR in expectation) are blind to time's arrow. The arrow comes only from the style's closure: units end on stable notes at strong places, so a reversed song puts its closes at its beginnings. PATH's arrival term sees this; on made-up songs, backwards halves it.
2. **Order against a shuffle needs hierarchy.** A shuffle keeps every learned bar and destroys only the rules above the bar (a a′ b b′, then again). No measure of single events sees that loss. Only a listener that learns units of units does.
3. **Neither alone is enough.** The arrival term alone failed T1 (test songs, on V and P2). J, which has neither, failed both checks.

**The third form, in words:** **the information the listener learns about the song's own units, at every level, where the units are cut where the song closes.**
- The listener cuts the song into units at its closes, as FRAMEWORK's F1 decodes a sung signal into units by its cues.
- It learns which units return, and which runs of units return, as IDyOM's short-term model learns notes, one level up.
- The quantity is the total saving in code length that this learning gives, at every level.
- **How each probe should read:**
  - **a composed song:** closes cut it into units that return in runs, so learning goes on at every level;
  - **a retrograde:** closes fall at the starts of its repeated runs, so the cuts do not match the returns, and less is learned;
  - **a shuffle:** units return but runs of units do not, so nothing is learned above the bar;
  - **a loop:** one unit, learned once;
  - **noise:** no unit returns.
- **The worth of an arrival becomes the act of cutting:** a close is where a unit ends and can be learned. That is PATH's arrival, given a job in learning.
- **The rule comes first, then one run:** the rule is written before the run, on fresh tunes again, with the same three expectations. *By this window's own rule of 13 Dec, a fourth form after three readings would be tuning.* If the third fails, the set is posted with order as its open problem, stated as here.

### 2e. The third form, U, under its rule (17 Dec, 20:00 ET; `equations/RULE_units_check.md`, `units.py`)
**U, the information learned about the song's own units cut at its closes, in bits per beat:**

| | tune | retrograde | re-dealt 0 / 1 / 2 | 6 wrong notes | random in key |
|---|---|---|---|---|---|
| V (G major) | **1.86** | 0.00 | 0.20 / 0.20 / 0.00 | 0.00 | 0.00 |
| X (E minor) | **1.91** | 0.00 | 0.20 / 0.20 / 0.20 | 0.42 | 0.00 |

The vamp and v1 ×8 both read 0.00.

- **As the rule set it, E1 to E3 hold on both tunes.** It is the first quantity this week to read a made-up song above its retrograde and its shuffles.
- **Said at once, because the rule's probes missed it: U fails a closed loop.**
  - The rule's loops had no closes, so they read 0 for want of units, which tested nothing.
  - Run after the verdict, as a further check and not a rescue: a phrase that closes, repeated ×8 (v1′ ×8, or x1′ ×8), reads **3.36**, and (v1 v1′) ×4 reads 2.74. Both are above the tunes.
  - U's level 1 pays every return of a learned unit, without end: the loop problem again, one level up.
- **Read together, the three forms divide the work:**
  - **J** (each note's foretelling that came true) reads loops right, as 0 once learned, and order wrong.
  - **U** (units cut at closes and learned) reads order right and loops wrong.
  - **The retrograde reads 0** under U only because a reversed song has no closes where closes belong. That is the direction 2d asked for, and it comes from the closes, not from U's learning. Its size here owes something to these made-up tunes, whose only held notes are their closes.
- **The quantity they point to:** J read at every level of the song's own hierarchy, where each level's units are cut at its closes. At the note level it is J. At the unit level it is J on the sequence of units: a returning unit pays only if it foretells which units follow, beyond what the past already did.
  - A loop of closed units then pays nothing once learned, as J does.
  - A shuffle pays little above the bar, and a retrograde has no units to pay.
- **This is a fourth form.** By this window's rule of 13 Dec, a fourth form chosen after three readings is not read by its author on these probes. **It goes to the attack untested, as the set's proposed quantity, with these three readings as its evidence and the loop as the first counterexample to try.**

### 2f. The proposed quantity, 𝒥: J at every level, the levels cut where the song comes to rest
**The definition:**

> **𝒥(S) = Σ_ℓ J_ℓ(S),  J_ℓ = (1/D) · Σ_{u at level ℓ} log₂ [ Q_ℓ(the next W_ℓ units | through u) / Q_ℓ(the next W_ℓ units | before u) ]**

- **Level 0** is the notes, and J₀ is J.
- **Level 1** is the units: the runs of notes cut at closes. **Level 2** is the runs of units cut at stronger closes, and so on, up to the whole song.
- **A close** is where the style says a unit ends. It uses F1's cues:
  - a lengthened note or a following rest;
  - a stable degree of the home chord;
  - a strong place in the bar.
  
  A stronger close adds:
  - the tonic itself;
  - the end of a span of 2, 4 or 8 bars;
  - the full stop of a line of the words.
- **Q_ℓ** is a style-plus-song listener at level ℓ, as at level 0. A unit not heard before is foretold by level ℓ−1's listener, note by note. A unit heard before is foretold as a whole, with a variable-order memory of which units followed which (`jmel2.py`'s blend, one level up).
- **All levels are in one currency** (bits per beat of the song) and are summed without weights: the chain rule's sum over the levels of one listener's foretelling. There is no constant chosen by hand.
- **PATH's arrival is the close:** each close is where a unit ends and can be learned, and where the next level's foretelling is paid.

**What each probe should do under 𝒥, written by its author before anyone reads it:**
- **a closed loop:** once a unit is learned and keeps returning, it foretells nothing at level 1 that the past had not, so 𝒥 falls to about 0, as J did for loops;
- **noise and wrong notes:** J₀ is negative, and few units return;
- **the retrograde:** no closes where units end, so no units, and only J₀ remains;
- **a shuffle:** J₀ pays its junctions (the failure of §2b), and level 1 pays little, since the runs of units do not return.
- **The risk, said now:** at the note level a shuffle beat the tune by 0.1 to 0.7 bits a note (§2b, §2c). If level 1's payment to the composed tune is smaller than that, 𝒥 still fails order, and the shuffle remains the first counterexample, with the closed loop second.

### 2g. Answer to test songs' check of 2f (17 Dec, 21:05 ET): one joint model, factored once
**Test songs are right** (`EQUATIONS_CHECK.md`, 20:5x). As 2f wrote it, the levels are separate listeners, and a returning unit is paid twice: note by note at level 0, then as a whole at level 1. "No hand-chosen constant" hid how much each level is credited. **Corrected here, before anyone has read 𝒥:** this is a change of definition, not a rescue after a reading.

**One listener, one joint model of the song, factored once by the chain rule:**

> **Q(S) = Q₁(u₁, u₂, … ) · Π_k Q₀(the notes of u_k | the label u_k, everything before u_k)**

- Q₁ foretells the sequence of unit labels, with a variable-order memory of which units followed which. A label never heard before is "new".
- Q₀ foretells each note from the label of its unit:
  - when the unit returns, it foretells the notes as that unit's notes (near certainty, less the fading of memory);
  - when the unit is new, it foretells the notes as `jmel3.py`'s listener does.
- With more levels, Q₁ is itself factored the same way, into runs of units and the units within them.

**𝒥 is the realized predictive information of this one model, split by the same factoring:**

> **𝒥 = J₁ + J₀|₁**
- **J₁** = Σ over units of log₂ [ Q₁(the next W₁ labels | through u_k) / Q₁(the next W₁ labels | before u_k) ];
- **J₀|₁** = Σ over notes of log₂ [ Q₀(the rest of its unit's notes | through x_t, the label) / Q₀(the same | before x_t, the label) ];
- each sum is divided by D.

**What changes:**
- **Each bit is counted once.** A returning unit's notes, given its label, foretell almost nothing more, so J₀|₁ pays little inside a known unit. The return is paid at level 1, if it foretells which units follow.
- **J₀|₁ looks forward only to the end of its own unit.** A junction between units is foretold at level 1, not at level 0. So a shuffle's junction surprises are not paid by the notes (the failure of §2b and §2c). They are paid only if the shuffled order of units itself foretells what follows, and a random order does not.
- **The constants** are the closes' cues, W₁ (one unit), and the two memories (`jmel2.py`'s blend at each level). They are named in part 8, and none is chosen to weigh one level against another.
- **β** is named in part 8 already: the smallest β at which the draws' mean 𝒥 passes the style's 90th percentile, fixed before any song is written. It is the bits law's light lean.

**Test songs will not build 𝒥, and they are right not to:** a reading of their coding would test their choices. **So I owe a module that gives P(song) in path_test's form,** built to this definition with its constants as part 8 names them. It is written and frozen before anyone reads it, and the first reading is theirs, not mine.

### 2h. 𝒥 read by others, and answered without rescue (17 Dec, 22:15 ET)
**Test songs read the frozen module first** (`EQUATIONS_CHECK.md`, 21:38). Its own expectations, from its head, against what was read:

| | Expected (frozen) | Read | |
|---|---|---|---|
| T1 sections shuffled | met | 0.14 s, but only 0.86 of songs moved | **wrong** |
| T2, T3 | met (T3 smaller) | 0.23 s; 0.36 s | right on T2; T3 was larger than T1, not smaller |
| T4, T5 harmony | met | 0.07 s, 0.68; 0.11 s, 0.78 | **wrong** |
| T6 rhythm | met | 0.30 s, 0.85 | **wrong, narrowly** |
| T7, T8 | exact | exact | right |
| T9 | at risk | met (twins 0.89; R² 0.14) | wrong the good way |
| T10 | most songs | 0.75, the best of any measure | right |
| T11 | 3 or 4 of 5 | 4 of 5; **form 0.38, the most any path measure has held** | right |
| vamp | low | **83rd percentile** | **wrong** |
| through-composed | low | 59th | wrong (test songs called it) |
| nursery above retro; noise lowest; tempo equal | | yes (0.166 against 0.151, narrowly); yes; yes | right |

**The formulas window's attack** (`reports/formulas/ATTACK_round1.md` §A and §D, their code reading ours unchanged):
- **A1:** random notes laid in the song's own pattern of returns read as high (52nd percentile of the originals).
- **A2:** each unit turned round inside reads the same (a coin).
- **A3:** a return varied by one note in every second hearing lowers 𝒥 on 0.80.

**Answers, each conceded where it stands, with the reason read from the terms. Nothing is changed after these readings.**
1. **Harmony (T4, T5) is barely heard: conceded, and it is the module falling short of the set.**
   - Part 1's listener foretells every part. The module's Q₀ foretells pitch only, and chords enter only as part of a returning unit's label.
   - A module that foretells chords too is owed. It would be a new reading under a new rule, read by others first. It is not done tonight.
2. **The vamp at the 83rd percentile: conceded, and it shows that 5d's "a loop pays nothing once learned" needs a listener who becomes certain.**
   - With memory that fades (exp(−1/16) a unit) and a base that always keeps room for a new unit, an alternation of a few labels never becomes certain. Each unit then keeps foretelling its follower by a steady margin.
   - In `jmel2.py` (τ = 64 notes, notes as units) the loops fell to 0. At the unit level, 16 units of memory is short.
   - So the loop result holds only where memory is long against the loop's period. **That is a limit on 5d, said now: in a fading listener, repetition always pays at a steady rate set by the fading** (the mere-exposure finding, Szpunar et al. 2004, in other words). It is not a rescue, since no constant is changed.
3. **A1, any matter in the form: conceded.** It is our F2 against the formulas window, seen from the other side.
   - 𝒥 reads *which* matter returns and what each return foretells. It does not read whether the matter is good on first hearing beyond the style's note-to-note odds.
   - Neither set reads good matter. That is the gap the two sets share.
4. **A2, no arrow inside the unit: conceded.** It is §2c's derivation, inside one unit. The level-0 listener (style odds and closeness of pitch) is near symmetric in time, so a unit turned round reads the same. The line's own shape (a quick rise and a long fall) is the formulas window's store, not ours.
5. **A3, a varied return is a stranger: conceded, and the set disagreed with itself.**
   - FRAMEWORK's F3 has partial matching (a near return strengthens a held unit in part). 5d's computed version (`jmel2.py`) paid variation through note-level contexts.
   - The module's labels are exact, so a unit with one note changed is new. **The module did not compute what the set derives.**
   - A module with F3's partial matching is owed, under a new rule, read by others first.
6. **T1 (sections shuffled): conceded.** J₁ reads which unit follows which. Units are lines here, and a shuffle of whole sections keeps most of those successions inside the sections.

**The join both windows now point to** (the formulas window's §C, written apart from ours, and our §2e and F3): **a store that pays only for the return of matter the listener holds.**
- Their store reads the prepared approach, the arrow and the line's shape.
- 𝒥's held units, with F3's partial matching, read which matter returns and what it foretells.
- Each set fails on what the other reads: F2 against A1, A2 against our §2c, the vamp against their breadth law. One quantity that is both is for the writer to judge before anyone builds it.

### 2i. The second module read by test songs: noise at the 96.5th percentile (17 Dec, 23:40 ET). Conceded, and the cause derived
**Read** (`EQUATIONS_CHECK.md`, 23:1x; JJ2 frozen at 7fd26439, unchanged). The probes, as percentiles among made-up songs:
- through-composed 100; ends away 100; nursery 99.5; retro 99.5;
- **noise 96.5**;
- vamp 64.5; two-chord 45.5.

The frozen expectations were "noise lowest; vamp still high". **Wrong.** The yardstick reading is still to come.

**The cause, derived and not fixed: J pays for any state that persists and that the listener is not sure of.**
- Take a chord held over a bar. The listener's style gives "stay" 0.7 at each note. At each note under the held chord:
  - the realized term is IC(this note's chord) − IC(this note's chord | the notes after);
  - IC(this note's chord) = −log₂ 0.7 ≈ 0.51 bits;
  - given that the next notes carry the same chord, this one's chord is nearly certain: P ≈ 0.7·0.7 / (0.7·0.7 + Σ over other chords of the small chance of a change and a change back) ≈ 0.97, so the second IC ≈ 0.04 bits.
  - **So J pays about 0.47 bits at every note under a held chord, whatever the tune.** Noise over a sound chord path is paid as much as a tune over it.
- **This is the same flaw as the vamp in §2h, from a different door.** A listener who is never sure of a state that does not change is paid, again and again, for the state's persistence, which the future confirms. In 2h the door was the fading memory; here it is the style's own rate of change.
- **In general:** the realized predictive information pays the listener's own uncertainty about a persistent state, at the rate that uncertainty is renewed. That is a property of the listener's rates, not of the song. J of every form here (notes, units, chords) carries it.
- **What it means for the set:**
  - **J alone is withdrawn as the quantity maximised.** Three structural failures have now been derived from its terms:
    - §2c: blind to the arrow in expectation;
    - §2h: a fading listener is paid for loops;
    - §2i: any uncertain persistent state is paid.
  - **What survives:**
    - the held units cut at closes, which have the best damage (0.75) and form (0.38) readings of any measure;
    - the derivations of 5a, 5b and 5d, with their stated limits;
    - **the join's gate m_r**, which is about held matter and is not a per-note payment.
  - **In the join (JOIN_design_rv.md), F_r by matter must not be J summed per note.** It should be read once at each return, as what the held head foretells about the rest. That is how the design is written, and §2i is the reason it must stay that way.

## 3. The limits
J is maximised only over songs a voice can sing and a listener can hear. The limits are hard; none is a term of J.
- **L1, the voice.** Every tune note lies within the singer's range (the engine's register tables, `tables/`, unchanged). Leaps are no larger than the style's largest sung interval. The singer gets breath: a rest or a held note at least once per phrase.
- **L2, what the listener can take in.** The song's information rate H/D (the listener's entropy per second, under Q) lies inside a band. A song too fast in information cannot be followed, and one too slow is not attended to.
  - The band's edges come from the published folk figures (arXiv 2408.12635: transmission holds the rate within limits). This is the one place the reading's "intermediate complexity" enters, and it enters as a limit, not as the aim.
- **L3, what the listener can hold.** Q's memory is F3's power law (β_mem = 0.5, PATH §13). Q holds a few chunks at once (Cowan 2001). What Q cannot hold, J cannot be paid for. So L3 is inside J already, through Q; it is listed here so that it is not forgotten when Q is built.
- **L4, the bar.** Onsets fall on the half-beat grid. Each part's rhythm sits within the style's metric prior (small-integer ratios).
- **L5, the words.** Each stressed syllable falls on a metrically strong position, or is displaced by one subdivision as syncopation (PATH §16). Each syllable has one or more notes. These are the engine's mouth tests, unchanged.
- **L6, the floors (FRAMEWORK's P(decoded), IDENTITY's named floors).** Every unit (syllable, word, line, section) is decoded with probability at least P_min. Its boundaries must be marked, its stresses where the parse expects them, and its voice segregated. The song gives back what it borrows, its sections are whole, and its named parts are named. **These were the thing maximised in HELD; here they are limits.** That is the lesson of IDENTITY §11b and §14: the floors keep copies and broken songs out, but they do not rank.

## 4. How it is solved: the solution is the song
**The equation the engine solves:**

> **p(S) ∝ Q_style(S) · exp(β · D · 𝒥(S)),  S within L1 to L6**

- The engine does not take the one song that maximises J. It draws songs from this distribution, which leans toward high J by the temperature β.
  - At β = 0, it writes what the style would write: sound and common.
  - As β grows, the songs lean toward those whose every moment foretells.
  - At very large β, it would chase one maximum, and part 7 says why that is not wanted.
- **The order of the solution, coarse to fine** (each step holds the earlier choices fixed, then joint passes):
  1. **Frame:** the metre and the home key (from the lyric's metre and the engine's key rules; the asked key if given).
  2. **Form:** the phrase lengths, the sections and their order, and so where the closes fall. Choose the sequence of section labels and lengths that maximises 𝒥's upper levels (J₁, J₂: which units return, in what runs, and what each return foretells), with 5a's law (a home that persists and moves, stays near 1.1 τ). Phrase lengths follow the lines of the words, and the words' full stops are the stronger closes.
  3. **The chord path:** the chord at each step, by annealing on J's harmony terms, given the form. This is the step where the departures and returns of key are placed (PATH §12).
  4. **The bass:** given the chords, by J's joint term (PATH §15: the bass that holds doubt down and lets the harmony go farther).
  5. **The tune under the words:** pitches and rhythm given chords, bass, metre and the stresses (L5), by annealing on J's melody and joint terms. Motifs are introduced and reused where J_self pays (5d, to come).
  6. **Joint passes:** Metropolis moves on any single part (re-deal a chord, re-pitch a note, shift an onset), accepted by p(S), until J settles.
- **What the engine computes, in order:**
  - Q_style: the key and metric HMMs (PATH's code: `path/moving_home.py`), chord and interval statistics, the rhythm prior.
  - Q_self: counts within the song so far, fading as a power law (as `pir_scale.py` does with an exponential).
  - At each step, Q's forecast of the next W steps, before and after hearing x_t. The KL between them is J's term.
  - For speed: W = one bar, and the forecast summarised through the hidden home and phase (exact by forward filtering) plus the next event's distribution. Each proposed move changes J only within a window of about τ steps around it, so each move is cheap.

## 5. What follows
### 5a. A home that stays, and moves (derived in a model; `equations/pir_home.py`, `rho_vs_W.py`)
- **The model:** a listener infers a hidden home from notes. Each home makes its own note likely (q = 0.6, five homes). The home moves with rate ρ per event. J's per-event term was computed exactly over the next W notes, averaged along 360 events once the first home was learned.

| switch rate ρ | 0 | 0.005 | 0.02 | 0.05 | 0.1 | 0.2 | 0.4 | 0.8 |
|---|---|---|---|---|---|---|---|---|
| J per event (bits, W = 3) | 0.000 | 0.018 | 0.052 | 0.081 | **0.107** | 0.089 | 0.042 | 0.000 |

- **A home that never moves pays nothing once it is learned.** A home that does not persist (ρ = 0.8 is a fresh draw at random) pays nothing at all. **J is greatest at a home that persists and moves.** That is departure and return, from J, with no term for either.
- **The best stay** is about 7 to 10 events for horizons of 2 to 4 (ρ* near 0.1 to 0.15; W = 1: 0.061 at ρ = 0.2; W = 2: 0.088 at 0.1; W = 4: 0.114 at 0.1). That is of the order of PATH's best journey, L* ≈ 1.15 τ with τ = 8 beats. It is the same law seen from the other side, not a derivation of the number.
- **A sharper home pays more:** at ρ = 0.05, J rose from 0 (q = 0.2, no home) to 0.25 bits (q = 0.9) as the home's own note grew likelier. A clear key, by J.

### 5b. A small scale (derived in a model; `equations/pir_scale.py`)
- **The model:** a song of 200 notes over A pitches. Each pitch has its own preferred next pitch (probability 0.7; the song's own rule). The listener knows nothing of these rules beforehand. It learns them from counts that fade with time constant τ events, starting from a flat prior. J's term (W = 1) is read at every note, 40 songs per cell.

| τ (events) | A = 2 | 3 | 4 | 5 | 6 | 7 | 8 | 10 | 12 | 16 |
|---|---|---|---|---|---|---|---|---|---|---|
| 16 | 0.063 | 0.133 | **0.150** | 0.142 | 0.133 | 0.119 | 0.106 | 0.084 | 0.069 | 0.049 |
| 32 | 0.078 | 0.178 | **0.215** | **0.215** | 0.209 | 0.193 | 0.177 | 0.149 | 0.124 | 0.090 |
| 64 | 0.086 | 0.207 | 0.265 | 0.278 | **0.280** | 0.269 | 0.252 | 0.223 | 0.192 | 0.145 |
| 128 | 0.091 | 0.222 | 0.295 | 0.318 | **0.329** | 0.324 | 0.309 | 0.285 | 0.251 | 0.196 |

- **J peaks at 4 to 6 pitches** and falls on both sides.
  - Too few pitches and each note can say little.
  - Too many and the song's own rules are not learned before they fade.
- **The peak moves out slowly as memory lengthens** (4 at 16 events, 6 at 64 and at 128). It is held there by the song's length as well as by memory.
- That is the world's small scales (five to seven tones), from J and a fading memory, with no term for scale size. It agrees with arXiv 2408.12635, which found information-rate limits in transmission fixing the scale. *The constants (q = 0.7, 200 notes) are the model's, not measured; what is derived is the interior peak and its slow growth with memory.*


### 5c. A regular beat, and syncopation *(argued from 5a and 5b; not computed separately)*
- 5b applied to time: J favours a small set of durations the listener can learn within the song. Small-integer ratios are the smallest such sets, and the rhythm priors (Jacoby and McDermott 2017; Jacoby et al. 2024) put the style's prior mass there.
- 5a applied to time: the metric phase is a hidden home in time. A phase that never moves pays nothing in itself once learned, but it is the frame through which every onset is forecast. A phase that moves briefly (syncopation, a hemiola) and returns is a departure and return in time, paid as 5a pays.
- What is derived is the shape (a small set of durations; a phase that persists and departs briefly). That the persistent phase is *periodic* is assumed from the style prior, not derived.

### 5d. Repetition, and why with change *(derived in one line; constants from the reading)*
- Let a phrase of m notes return V times, each return one of V' variants that is told apart by its first notes. Once the variants are learned, the first notes of each return tell the listener the next m − 1 notes. J pays about log₂ V' bits at the head, and nothing in the body.
- **A pure loop (V' = 1) pays nothing once learned**, as the fixed home did in 5a. So does a vamp. **Repetition pays only with change:** a return whose continuation the past did not fix but whose head does.
- **How many variants:** each must be heard about twice to be held (Schellenberg and Habashi 2015) within memory τ. So V' ≤ τ/(2m), and J is greatest at the largest V' that can be learned. For m = 8 notes and τ = 64 notes that is about 4.
- This is also why the chorus returns more nearly whole than the verse: see 5g.
- **Computed on made-up tunes** (`equations/jmel2.py`).
  - **The listener:** the key HMM with an interval-proximity prior (Q_style), and a song model that blends the song's own contexts of one to four notes, fading with τ = 64 notes (as IDyOM's short-term model does).
  - **The tunes:** a 64-note tune of phrase pairs with open and closed endings (a a′ b b′, twice), and probes. J in bits a note, mean, with its first and second halves:

| Tune | J | first half | second half |
|---|---|---|---|
| the tune (pairs, repetition with change) | +0.53 | +0.58 | +0.49 |
| a 2-bar vamp, ×8 | +0.08 | +0.16 | **+0.00** |
| one phrase repeated ×8 | +0.11 | +0.22 | **+0.00** |
| the tune with 6 wrong notes | −0.22 | | |
| random notes in the key | −0.59 | | |

  - **A loop pays nothing once learned, and repetition with change goes on paying.** Wrong notes and random notes cost.
  - With a first-order song model the loops did not fall (vamp +0.73, one phrase repeated +0.94; `jmel_learner.py`), because such a listener never learns a loop. **J's verdict on repetition depends on how much the listener can learn.** This is why Q_self must be a variable-order model.

### 5e. Steps, and the turn back after a leap *(derived from L1 and Q)*
- Under the range limit L1, a leap toward the edge of the range leaves more room behind than ahead. The next notes' direction is then foreseeable (regression to the mean; von Hippel and Huron 2000). So a leap carries information about the future, and J pays for a leap that the tune then fills back.
- A run of steps keeps each note within the small set Q has learned (5b), so steps keep J's learnable part; leaps spend it.
- What is derived: the payment for a leap followed by its turn back. The steps' predominance is argued from 5b, not computed.

### 5f. Short phrases in pairs *(argued)*
- The first phrase teaches; the second uses. A phrase heard once is not yet held. Its return (the second phrase begins like the first) makes the first notes of the second phrase foretell the rest (5d).
- A half close at the end of the first phrase leaves doubt about home. The full close at the end of the second phrase settles it (PATH §11, J's home term). The pair holds both halves of J: J_self at the second phrase's head, J_style at its close.
- The phrase's length is 5a's best stay (about 1.1 τ in beats).

### 5g. A refrain that differs from its verse *(argued)*
- The verse carries new words and leaves home (the departure of 5a). The refrain returns nearly whole, so its first notes foretell all of it (J_self at its head), and its close is the song's strongest arrival (J's home term at its largest).
- A refrain like its verse wastes both: the verse no longer departs, and the refrain's head no longer tells the listener anything the verse had not.

### Not reached
- A home *note* (the tonic as a pitch, as against a home state): assumed from the key profiles in Q_style.
- Why the ending is on the tonic: argued (it is the arrival that settles all doubt, PATH §11). Not computed.
- *(still to come, if time allows: a computed version of 5d and 5f on made-up songs, and J read on the made-up songs of the path yardstick before the attack.)*

## 6. What a great song is, as against a sound one
- **A sound song** lies within L1 to L6, and its J is about what the style would give for the same frame and words. Its moments are foreseen, and they foretell by convention: J_style alone.
- **A great song** has J far above the style's draws for the same frame and words. **A sound song is foreseeable; a great song foretells.** Its anatomy, by the split of J:
  1. **It teaches its own rules early and uses them to the end.** J_self is large: the first phrase sets motifs and lengths, and from then on nearly every phrase head foretells its body (5d, 5f).
  2. **Its arrivals are foretold and paid.** J_style's home term is large: doubts are built and settled where the listener was led to expect it (PATH §11).
  3. **Its moments do double duty.** The same note that settles a doubt also begins a motif's return. J counts the information once, but a note that carries both forecasts moves the forecast farther.
  4. **It foretells at every level.** Its notes foretell their phrase, its phrases foretell their section, and its sections foretell the end. A sound song foretells at one level, usually the note's, by convention.
  5. **It does not run down.** 𝒥's rate holds in the last third (the last return is the largest, PATH §12's lift), where a sound song's J falls once its few rules are learned.
- **The measure of greatness, G(S),** is the percentile of 𝒥(S) among songs drawn at β = 0 (the style's own songs) for the same metre, key and words. It is computable before any listener is asked, and it is not empty.
- **For statement B (the final exam), fixed here before any pair is read:** of two tracks from one album, the one later taken up by other performers has the larger **𝒥_self per beat** (𝒥 less what the style alone would foretell), above all at levels 1 and 2. A song's own rules travel to another singer; its production and fame do not.

## 7. Why it is not a recipe
- **The solution is a distribution, not a song.** Part 4 draws from p(S) ∝ Q_style · exp(β D 𝒥). At any finite β, the draws keep nearly all of the style's variety: 𝒥 lifts the songs by a few spreads, and the number of songs that do so is still beyond counting. β is set lightly (the lesson of 16 Dec: lean on any measure lightly).
- **𝒥_self pays only for rules the style does not already hold.** A copy of a known song, heard by a listener whose style holds the original, foretells nothing new: its 𝒥_self is near zero. **So the engine's listener must remember what the engine has written.** Each finished song is added to Q_style. Then the next song can earn 𝒥_self only by rules of its own, and a clone of an earlier song reads low by construction.
- **What keeps two solutions apart:** the words (L5 fixes different stress paths), the asked frame, and 𝒥_self's own demand for rules not yet heard. The clone test is the check, run on draws with the engine's memory on and off.

## 8. Every constant, and where it comes from
| Constant | Value | Source |
|---|---|---|
| STEP | half a beat | PATH §1 |
| W, horizon of foresight | one bar | assumed; 5a shows the best stay moves slowly with W |
| τ for doubt about home | 8 beats | PATH §1 (TAU_MEM) |
| Memory for the song (Q_self) | power law, β_mem = 0.5 | F3 (Pavlik and Anderson 2005); PATH §13 |
| ρ, prior rate of a key change | 1/64 per step | PATH §12 |
| Key profiles | Krumhansl and Kessler 1982 | PATH §1 |
| Metric profile | the 4/4 profile of PATH §1 | PATH §1 |
| Rhythm prior | peaks at small-integer ratios | Jacoby and McDermott 2017; Jacoby et al. 2024 |
| Hearings to hold a phrase | 2 | Schellenberg and Habashi 2015 |
| Chunks held | about 4 | Cowan 2001 |
| P_min, the floors | as FRAMEWORK v9 | FRAMEWORK |
| L2's band (bits per second) | **not yet fixed** | to be read from the published folk figures (arXiv 2408.12635), not from songs we hold |
| Closes | F1's cues: lengthening or rest, stable degree, strong place; stronger closes add the tonic, a span of 2, 4 or 8 bars, the words' full stop | FRAMEWORK F1 (Wightman et al. 1992; Huron 2006) |
| Unit-level memory | the same variable-order blend as notes (orders 1 to 4, κ = 0.5) | `jmel2.py`, IDyOM's short-term model |
| W₁, unit-level horizon | one unit; level 0 looks to its unit's end | 2g |
| β, the temperature | the smallest β at which the draws' mean 𝒥 passes the style's 90th percentile | a design choice, fixed before any song is written |
- Constants of the model calculations in 5a and 5b (q, number of homes, song length) are the models', not the song's.

## 9. What would show it false
**The first two counterexamples to try on 𝒥** are those its three forerunners failed: a shuffle of a song's bars (§2b, §2c), and a closed phrase looped (§2e). The author expects both to read below their tunes, and has not read either.

1. **J does not read order.** On made-up songs, re-dealt bars or a retrograde that keeps Q_style's statistics reads as high as the original. J is built to be time-directed; if it is not in practice, it fails.
   - **Status on the tune alone, said now: it fails.** With the tune-only listener of `jmel2.py`, the retrograde read +0.71 and three re-dealings of the 4-note bars read +0.57, +0.38 and +0.81, against the tune's +0.53. So 3 of 4 read at or above it.
   - That listener has no metre, no harmony and no place in the form (s_t of part 1). The order of a song lives in where its closes fall, and that listener cannot see where a close falls. Test songs found the same of PATH's V and P2 (T1, section order unseen).
   - **The order check, under a rule written first** (`equations/RULE_order_check.md`, then `jmel3.py`, one run). Metre and place in the form were added to the listener as part 1 specifies them, and nothing else.

| Probe | J (bits a note) | second half |
|---|---|---|
| the tune | +0.68 | +0.52 |
| retrograde | +0.91 | |
| re-dealt 0 / 1 / 2 | +0.90 / +0.55 / +0.96 | |
| vamp; one phrase ×8 | +0.06; +0.11 | 0.00; 0.00 |
| 6 wrong notes; random in key | −0.11; −0.61 | |

   - **Verdict, as the rule set it: falsifier 1 stands for J on the tune.** The tune read above only one of the four reorderings. The other two expectations were met: loops fall to zero once learned; wrong and random notes cost.
   - **Why, read from the terms, not fixed:** each term of J is "surprising, then explained by what follows". Re-dealing known bars makes surprising junctions, and the bars' own continuations then explain them. **So J pays for an unprepared junction of known pieces as well as for a prepared one. It has no charge for preparation.** That is way 4's family failing in way 4's way, and the third quantity this week that does not see order (V and P2 before it, T1).
   - *A caveat that does not rescue it:* the made-up tune's own order is not known to be its best. The real check of order is test songs' T1, on their songs.
2. **A wrong note raises J.** A substituted note (Korkor et al. 2025's probe) reads higher than the composer's.
3. **A loop pays.** A vamp or two-chord loop keeps a high J after its first cycle (5d says it falls to near zero).
4. **The engine writes no better.** Songs drawn at β > 0 are not better than those at β = 0 by the writer's judgment of the printed score.
5. **J_self fails as way 4 failed.** It is of way 4's family (part 2). If it fails the clone test, or ranks a copy above its original with the original in Q_style, it is withdrawn.
6. **Statement B:** under 65 in 100 on either set, read once under a rule committed first.
7. **The derivations do not hold when computed.** A computed 5d peaks at one variant, or a computed 5a has no interior best stay for the key HMM of PATH §12.
- **Expectations on test songs' probes** (named in their commit 68acb275; their code not read), written before any reading:
  - nursery song: at or above the middle of made-up songs. Not a counterexample under J: it teaches its rules at once;
  - vamp and two-chord: low once learned;
  - through-composed: J_self low, J_style ordinary, so middle or lower;
  - ending away from home: below its own version ending home;
  - noise: near zero, and outside L2;
  - tempo pair: equal, since J is per beat;
  - retrograde: lower than the original.
