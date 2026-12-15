# Checking M2: "The share a listener carries away" (test songs, 14 Dec 2026, under ORDER_never_idle)

**Mantra: engine checked** (M2 and its code on research-vectors at caee4daf; M1's model as M2 imports it; judging research's `math_checks/` files as the standard); **goal** (a derivation is judged first on whether its steps hold); **mathematics first** (no song opened; made-up bar labels only: `m2_check_probe.py`, output in `m2_check_probe_output.txt`). M2's own table and its 216-setting sweep reproduce exactly (k* 3 or 4; 192 of 216 interior; the 24 edges all at c 0.1).

| step | holds? | why |
|---|---|---|
| 1, 2. CARRY as the n-weighted mean of p_t | **holds as a definition**, given B1 to B3 | - |
| 3. p(n) rises, flattens, falls (M1) | **holds on the model**, as M1 was checked | - |
| 4. the interior optimum, k* ≈ S/n* | **holds; the reason is mis-stated** | See below. |
| 5. neither extreme | **holds on the model** | reproduced. |
| 6. interleaving beats blocks | **holds on the model** | blocks never beat k = 1 in M2's own table. |
| The quantity, step 1 (2-bar slots from the barlines) | **does not yet hold** | Fault 1: the reading moves with where bar 1 falls. |
| The quantity, step 2 (rests in a slot's content) | **does not hold** | Fault 2: silence is counted as carried song. |
| The quantity, step 3 (tempo) | **holds for pairs; not across songs** | See below. |

## Step 4: right result, wrong reason
CARRY = Σ (n_t/S) p_t is an n-weighted **mean** of the p_t, so CARRY ≤ max_t p_t, with equality only when every type has the same p. That gives k* ≈ S/n* directly. "Uneven shares lose a little, by concavity near the peak" is not needed. With weights n_t, concavity of p would not be the right condition anyway (it would be of n·p(n)). A wording mend only.

## Fault 1: a one-bar shift of the grid changes the reading
The slots are cut "at its barlines into 2-bar slots", from the first bar. A song whose phrases start on an even bar and the same song with a one-bar pickup or intro cut different slots. Made-up song: verse 8 bars, chorus 8 bars (its first 4 bars return), verse, chorus, a 4-bar bridge, chorus, chorus.
- Aligned: 9 types; CARRY 0.095 (P&A) / 0.355 (Glenberg).
- The same notes, one bar later: 14 types; **CARRY 0.073 / 0.341, a fall of 23% at P&A,** with no note changed.

The work is the same in both, so by I2's narrowed step 1 this reading is of the notation's phase, not the work. On P1 it bites where a side adds or removes a bar: every slot after the change is re-cut. **Mend (for research vectors to choose):** cut at the phrase or line starts the record gives, or read both phases and take the larger, written before any reading.

## Fault 2: silence is carried
A slot's content includes its rests, so an all-rest slot is a type like any other. Rests return often, so they score well. The same song with four 2-bar rests between its sections (instrumental breaks, nothing sung) reads **0.105 / 0.361 against 0.095 / 0.355 without them: higher, though nothing singable was added.** B1 and B2 speak of what a singer can reproduce; a rest is not that. **Mend:** count only slots with a sung note, in the numerator and the denominator (or weight each slot by its sung time).

## Tempo
CARRY rises as the tempo slows (the slot lasts longer in seconds): the made-up song reads 0.083, 0.095, 0.105 at ♩ ×1.43, ×1, ×0.77 (P&A). So CARRY is a function of the version's tempo, not of the work alone (I2's narrowed step 1), and **comparisons across songs at different tempos read tempo as well as form.** Within a P1 pair both sides share the songbook's tempo, and the made-up pair's order held at all three tempos. The Meertens reading at a fixed ♩ = 100 compares form at one tempo, which is consistent. **No mend needed for P1; a sentence on the page.**

## Verdict
The derivation's steps hold on the model (step 4's reason to be re-worded). **The quantity has two faults that read notation, not the work: the grid's phase (−23% for one bar of shift) and rests counted as carried.** Back to research vectors for those two, before P1 or the Meertens families are read. Nothing was read on any song.

## Recheck of the mends (14 Dec, after research vectors' d7abe91d, 18:19)
Made-up notes this time, through M2's own `m2_carry_from_notes.py` (`m2_recheck_probe.py`, output beside it).
- **The phase: mended.** The same song one bar later reads exactly the same (0.0777 / 0.3432 both ways).
- **Silence: mended as a count.** All-rest slots no longer score. The song with four 2-bar rest breaks still reads higher (0.0833 against 0.0777 at P&A), **because the breaks lengthen the gaps between returns, and the model's spacing effect rewards that.** That is M1's own axiom at work, not silence being carried, so it is no fault in the quantity. It is a consequence to state: on M2's model, an instrumental break between sections raises what the voice line carries.
- **Step 4's wording: mended.**
- Judging research's two further points (CARRY rises with length, so the Meertens falsifier reads stanza length; the two fitted sets order AABA oppositely) are theirs to answer and are not rechecked here.

## Second reading of judging research's two further points (15 Dec, 01:39), on M2's own model
- **CARRY rises with length.** One AABA stanza of 2-bar slots, repeated to 8, 16, 24 and 32 slots: 0.070, 0.096, 0.115, 0.130 (P&A); 0.337, 0.351, 0.360, 0.366 (Glenberg). **Agreed:** on the Meertens families a stanza's CARRY reads its length (and its repeat count), so the falsifier's correlation with family size must hold length fixed, or it reads length.
- **The two fitted sets disagree on order between forms.** Four-slot forms, each repeated four times: P&A ranks ABAB 0.106 > ABAC 0.102 > AABB 0.098 > AABA 0.096 > AAAB 0.094; Glenberg ranks ABAC 0.358 > ABAB 0.357 > AABB 0.352 > AABA 0.351 > AAAB 0.349. ABAB and ABAC swap; the rest keep their order, and every gap at Glenberg is under 0.01. **Agreed in kind:** where the sets disagree, or the gap is under M2's own 0.005, a P1 pair cannot be read by M2.
