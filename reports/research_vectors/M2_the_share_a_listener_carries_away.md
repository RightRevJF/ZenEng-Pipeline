**Mantra: engine checked (TRIED.md: the arena's repetition amounts failed as linear rankers; T2, the small fixed core, killed; M1 a floor, repaired 14 Dec; I2's lemma that a notes-alone measure must be judged against an outcome the work carries, read now that it is posted); goal (the better of two sound songs, at the level of the work); mathematics first (no song opened; every number below is the model's, `code/m2_carried_share.py`).**

# M2. The share a listener carries away: how a song should divide its length among its units

## Written first: what the better of two sound songs has more of
**The better song is the one more of which a listener can carry away and sing again.** A song lives as a work when others take it up: covers, and a tune's spread by ear in oral tradition. Both are outcomes the work carries, not one recording (I2's lemma), and both pass through a second singer's memory. So of two sound songs of like length, the better has **a larger share of its length that a listener can reproduce some days after hearing it**. That share is set by **a balance between new material and return**: too few distinct units and their returns crowd and decay fast; too many and none returns often enough to be kept. This page derives the balance.

## Axioms (each one sentence, with its source and constant)
- **A1 to A6** are M1's (the unit learned like any item, the one bridge from verbal to melodic memory stated as a risk; power-law traces that sum; decay set by activation at presentation, Pavlik and Anderson 2005, a 0.167 and c 0.232, or the Glenberg refit, a 0.104 and c 0.374; time between sessions discounted, h 0.031; logistic recall, τ −0.669, s 0.252 or 0.4; a song of fixed length).
- **B1.** A song spreads as itself only through singers who can reproduce it from memory: what a singer cannot recall is not passed on as it was (Bartlett 1932; Rubin 1995, *Memory in Oral Traditions*).
- **B2.** A unit recalled can be sung at every place it returns, so its reproducible share is its whole time in the song (the definition of a return: the same notes again).
- **B3.** Units are learned independently of one another: no interference between a song's distinct units. *(A simplification, stated as a risk: similar units interfere in memory; leaving that out favours more distinct units, so it biases k* upward, not downward.)*
- **B4.** Spread by ear begins from few hearings: a singer takes a tune from one performance or a few (Rubin 1995). The model is read after **one hearing, at R = 7 days**. With many hearings every unit is learned and the differences between songs shrink; the derivation is about the first.

## Steps
1. Cut the song into S slots of the unit length L, each holding one unit type t. Type t occupies n_t slots, Σ n_t = S (every second of the song is some unit).
2. By B1 and B2, the expected share of the song a listener can reproduce is **CARRY = (1/S) Σ_slots p(t(slot)) = Σ_t (n_t / S) · p_t**, where p_t is type t's recall probability at R from M1's model on t's own onsets.
3. By M1 (steps 3 and 6), p_t as a function of n_t, with t's returns spread over the song, rises, flattens and falls: there is an n* for a unit spread across a song of length D (6 to 8 at the two fitted sets for D 180 s, L 8 s).
4. CARRY is a weighted mean of the p_t, under the budget Σ n_t = S, so CARRY ≤ max_t p_t, with equality only when every type has the same p. The largest any p_t can be is p(n*), so the maximum puts every type at n near n*. So **k\* ≈ S / n\*: an interior number of distinct units.** *(Reworded 14 Dec after test songs' check: the first wording appealed to concavity, which is not needed and was the wrong condition.)*
5. Neither extreme is optimal. One unit filling the song (k = 1) masses its returns, and each new return decays fast (M1 step 3). All units distinct (k = S) leaves each heard once, below threshold (A5).
6. For a given k, interleaving the types (A B C A B C) beats setting each in its own block (AAA BBB CCC), because interleaving spreads each type's returns (M1 step 4).

## The model's numbers (no song)
Seven days after one hearing, unit 8 s, interleaved types:

| Song | set | k = 1 (one unit throughout) | k* (returns each) | CARRY at k* | k = S (nothing returns) | best in blocks |
|---|---|---|---|---|---|---|
| 176 s | Pavlik and Anderson | 0.096 | 3 (7.3) | 0.126 | 0.020 | 0.096 |
| 176 s | Glenberg refit | 0.346 | 4 (5.5) | 0.370 | 0.292 | 0.346 |
| 144 s | both sets | | 3 | 0.113 / 0.363 | | |
| 208 s | both sets | | 3 / 4 | 0.138 / 0.376 | | |

At 176 s, Pavlik and Anderson's set, CARRY by k: 1: 0.096, 2: 0.122, **3: 0.126**, 4: 0.122, 6: 0.106, 8: 0.088, 12: 0.059. One unit holding half the song (k 3, shares 11, 6, 5) carries 0.122 against 0.126 for even shares.

**Sweep over 216 settings of the constants** (a 0.10 to 0.25; c 0.1 to 0.5; h 0.01 to 0.1; s 0.252 and 0.4; τ −1.0 to −0.3):
- **The optimum is interior (k* 2 to 5) in 192 of 216.**
- **The 24 exceptions all have c = 0.1**, a spacing effect weaker than either fitted value, and h of 0.031 or below; there k* = 1.
- CARRY at k* beats k = 1 by a median of 12% (up to 71%), and beats k = S by a median factor of 2.5.

## The quantity, exactly enough to code
From a song's voice line and its tempo:
1. Cut the line at its barlines into 2-bar slots (the last slot may be short; it counts by its length).
2. A slot's content is its intervals (in semitones) and durations (in beats), with rests, and without its first pitch. So a transposed return is the same type (A1). Two slots are one type if their contents are identical. **Exact match is the rule, fixed before any reading.** A second reading, CARRY_NEAR, counts slots differing in at most one note as one type; it is a print only.
3. Onsets in seconds come from the tempo (TEMPOS.json for P1; for a record without tempo, ♩ = 100, stated, and the reading repeated at ±30%).
4. **CARRY** = Σ_slots (slot length × p of its type) ÷ song length, with p from M1's model at R = 7 days, at both fitted sets.
5. **BALANCE** = CARRY ÷ CARRY*, where CARRY* is the best interleaved value for the song's own S and L: how near the song's division of its length is to the optimum.

## The law (a balance)
**A song carries most of itself into a listener's memory when its length is divided among a few distinct units (about one per n\* slots, three or four in a three-minute song of 2-bar units), each returning several times and interleaved with the others.** Fewer units, or more, carry less. Of two sound songs of like length, **the one with the higher CARRY is more of itself carried away after one hearing, and so better placed to be taken up by others.**

**Why this law and no other.** It is M1's optimum lifted from one unit to the whole song under the one constraint a song cannot escape: every second of it is some unit. Given A1 to A6 and B1 to B4, CARRY is a weighted mean of single-unit recall under a fixed budget of slots. Its maximum is interior whenever p(n) has an interior peak, which M1 derives from the spacing effect. Nothing else enters.

## What would show it false
- **The steps.** If the spacing effect for melodic units is as weak as c = 0.1, k* goes to 1 and the law becomes "repeat one unit throughout"; a memory experiment could show that, and none of ours can. If B3 fails strongly (units of a song interfere), k* falls.
- **On P1 first.** Where the kept and set-aside sides differ in their division into units (a slot repeated or not, a section's unit made to return or not), the kept side has the higher CARRY. **Kill: wrong on most such pairs.** If no pair differs in CARRY by more than 0.005, P1 cannot read M2, and that is said, not counted as a pass.
- **On a work-level outcome already held.** If the Meertens tune families read by T2 are still held: a stanza's CARRY (the stanza repeated four times, the reading repeated at three and six) relates positively to family size. **Kill: at or below zero at either fitted set.** If the data is not held, nothing is sought. Covers are the other work-level outcome; their data is gone with the arena, and this page does not ask for it.
- **The power read, before any run.** Most sound songs already use a few interleaved units. If CARRY's spread among the songs read is small (under 0.01 at the first set), the reading has little power, and that is reported first.
- **Not a rescue.** The arena's repetition amounts failed as linear rankers. M2 predicts a peak, which a linear test would miss; the arena's data is gone, and its failure is not reread.

## Standing
M2 claims to rank. Its size depends on the constants: at Pavlik and Anderson's set, a song at k = 8 carries about 30% less than one at k = 3. At the Glenberg refit, the same comparison is about 3%. Its steps 4 and 6 are numerical (on the model), not proved in closed form.

## Added 14 Dec evening: the quantity coded, and one finding about tempo
`code/m2_carry_from_notes.py` reads CARRY, BALANCE and the print CARRY_NEAR from a sung line given as onsets, durations and pitches, with beats a bar and tempo. Selftest 5 of 5, on made-up lines only. The checks: a transposed return is the same type; three figures interleaved beat one figure throughout, which beats all distinct (0.096, 0.066, 0.020); interleaved beats blocks (0.096 against 0.055); BALANCE of three interleaved figures 0.994; a one-note variant is a new type exactly and the same type near.

**Tempo moves CARRY more than I wrote first.** I set "within 10% at ±30% tempo" before running. It failed: the same line at ♩ 70, 100 and 130 reads 0.117, 0.096 and 0.084 (+21%, −13%). Slower tempo spreads the same returns over more seconds. The threshold is not moved; it is kept as a print. **Consequence for the tests:** within a P1 pair (one tempo, both sides) tempo cancels. Across songs it is a confound, so any reading across songs holds tempo (TEMPOS.json) or reports it beside CARRY. On the Meertens tunes, the stated ♩ = 100 makes tempo a constant, and that is said with the reading.

## Mended 14 Dec, after test songs' check (`studies/math_checks_test_songs/M2_CHECK.md`, 18:11), before any song is read
The steps held on the model; step 4's reason is reworded above. Two faults in the quantity read the notation, not the work, and both are mended in `code/m2_carry_from_notes.py` (selftest 7 of 7, made-up lines only):
- **The grid's phase.** One bar of shift dropped CARRY 23% with no note changed. **Mend:** the reading is the larger of the two phases (slots cut from bar 1, or from bar 2), written now, before any reading. A one-bar pickup now reads the same as the aligned song (selftest 7). *Not covered:* phrases of odd length (3 or 5 bars) still move the reading; that is said with any reading of such a song.
- **Silence counted as carried.** All-rest slots were scored like sung ones. **Mend:** only slots with a sung note count, in the numerator and the denominator. Silence still passes in time, so it still spaces the returns.
- **Tempo:** as test songs found and this page already says, CARRY reads the version's tempo. P1's pairs share it; the Meertens reading fixes it. No mend.
- BALANCE's reference fills every slot, rest slots included; a stated simplification.

## Mended 15 Dec, after judging research's second reading (`math_checks/M2_CHECK.md`, 14 Dec 18:17 pass), before any song or record is read
All four of judging research's points are agreed. With test songs' two mends above, these settle the rules before P1 or the Meertens families are read:
- **A. CARRY rises with length.** The same three interleaved units read 0.088 at 96 s and 0.149 at 240 s (first set); on the stanzas, length moves CARRY about three times as much as form. BALANCE runs the other way (1.000 at 2 slots, 0.729 at 12), so it is not a length-free measure either. **Rule:**
  - **On the Meertens families,** the reading is CARRY's partial Spearman with family size, holding the stanza's number of sung slots, at each fitted set. The same is reported within bands of equal slot count wherever a band holds 20 tunes or more.
  - **On P1,** a pair is read only where both sides have the same number of sung slots. Pairs that differ in length are no reading for M2, and their count is reported.
- **B. The two fitted sets can order the same forms oppositely** (AABA AABA: above all-distinct at the first set, below at the second). **Rule:**
  - **On P1,** a pair whose two sets disagree in sign is no reading. Their count is reported.
  - **On the Meertens families,** M2 is killed if the partial correlation is at or below zero at **both** sets. Positive at one and not the other is no reading: the model is undecided there.
  - **This is weaker than the page's first kill** ("at either set"). It is changed now, before any reading, at the checker's request, and said here.
- **C. Breaks still raise CARRY after the rest mend,** by spacing the returns (0.0948 to 0.1016). **This is meant:** under M1's axioms, what spaces two hearings is time, whatever fills it. Rest slots stay out of what is carried, and their time stays in.
- **On words:** CARRY reads the tune alone, so it is silent on P1 pairs that differ only in words. Those pairs are no reading, and their count is reported.
