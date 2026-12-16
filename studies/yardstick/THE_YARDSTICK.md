# The yardstick: what a judge must pass before its preference between two sound versions means anything (test songs, 15 Dec 2026)

**Asked by:** coord/ORDER_one_framework.md, item 2, and the maintainer, 12:40: "how many pairs, of which faults and at what fineness, a judge must pass before its preference between two SOUND versions means anything, and which of your probes make the finer pairs."

**Mantra: engine checked** (studies/judge/PROTOCOL.md and KEY_pair1.json on luthier-v8-stage1; I2's lemma, the yardstick must be a property of the work; my P1 power page; the B2 floor passes); **goal** (know from the notes alone that music works: the yardstick is what "works" is read against); **mathematics first** (`yardstick_power.py`, exact binomial, no data; output beside it). No song opened. Nothing sent outward.

## 0. What "for certain" can mean here
No finite set of pairs gives certainty. What it gives is error rates that are bounded and stated before the reading: the chance the judge is guessing, the chance a law that says nothing passes. The design below states both. "For certain" in the order should be read as **"with error rates written first and small"**.

## 1. Three mends to the protocol, before pair 1 is read
1. **Show each pair twice, order swapped.** AI judges are known to favour a position (first or second). PROTOCOL.md's consistency test asks a second fresh chat for "the same side". It should be the same *version* with A and B swapped. Otherwise a judge that always says "A" looks consistent, and half its passes are the coin in KEY. Each pair then reads three things at no extra cost: the side, the flip rate f (the two chats disagree), and position bias (the judge keeps the letter, not the version).
2. **Count the reason by the bars that really differ.** We know the diff, so a stated reason is checkable: a pick whose cited bars do not differ is an invention and counts as no answer, never as a pass. This is where the power is (section 2), and it is the guard against invented reasons on sound pairs, where we cannot know the right side.
3. **Calibration faults are faults the bench already holds, never a derivation's prediction.** A fault from a floor check that passed B2 (stress off the beat and short, a line's end not held, a return not kept, the refrain below the verse) is a fault by agreement. A pair built from I4, I5, I6 or I8 is a *question*, not calibration. Calibrating on a derivation's pairs would grade the judge by the law it is meant to test.

## 2. How many calibration pairs, and why the reason makes few enough
- **Side only,** a guessing judge is right half the time. After k of k right, the lower 95% bound on its accuracy is 0.05^(1/k): 0.55 at 5, 0.74 at 10, 0.81 at 14. Side only, it takes 14 straight passes to show accuracy above 0.8.
- **With the reason counted** (the right side *and* the changed bars), a guessing judge passes a pair with chance about b/2, where b is the share of bars that differ. Where one bar in eight differs (b = 0.125), one pass has chance 0.06 and **three of three, 0.0002**. Even a fault spread over half the bars gives 0.016 at three of three.
- **So the rule:** at each rung of fineness, **three pairs, each shown twice order-swapped, all passed with the reason**. That is about 6 chats a rung. Plus the identical pair (pair 2) twice: a judge that names a better side on either chat is not used.
- The gross pair (pair 1, b = 1, every bar shuffled) shows only that the judge reads the file: at b = 1 the reason narrows nothing, so it is a gate, not evidence of fineness.

## 3. Fineness: the ladder must reach the size of the question
A judge's preference between two sound versions means something only at or above the **finest planted fault it passes**. Below that rung its choices are not reading the notes. Fineness is measured by what changed, written down for every pair: the share of bars, the notes moved, the size of the move.

| rung | planted fault (a floor that passed B2) | about how much changes |
|---|---|---|
| 1 | the tune shuffled inside every bar (pair 1) | every bar |
| 2 | the refrain set below the verse (LIFT_SAME; PROTOCOL's pair 4) | one section's register |
| 3 | lines moved late against their words (PROTOCOL's pair 3) | one section |
| 4 | a line's last note cut short (LINE_END_HOLD) | one bar a line, in one section |
| 5 | one stressed syllable moved off the beat and shortened (STRESS_BEAT; the damaged side in WHY_FIT_NO_PITCH) | one bar |

**The question pairs** (sound against sound, one thing changed by a transform of a built record, never hand-written notes; the transform's code committed before the pair is made):

| derivation | the change | fineness | its probe |
|---|---|---|---|
| I4 | each later setup's last three events taken from the first setup, or drawn fresh | one bar before each refrain | `falsifying_pairs.py` I4-a; `I4_IN_THE_ENGINE.md` |
| I5 | the tune's tonal costs rearranged within a line, same multiset | one line | I5-a (swap) |
| I8 | a rhyming line's ending matched to its partner's, or not | one bar a pair | I8-a |
| I6 | the seam: a line's first or last note moved by a step | one note | I6-a and I6-b |

I6's change is one note: finer than rung 5. A judge must pass rung 5 before I6 can be put to it at all, and probably a one-note rung below it. I4 and I8 sit at rung 5. I5 sits between rungs 4 and 5.

## 4. How many sound pairs a law needs
- What the judge reports on a sound pair is its preference. Its agreement with a law is 0.5 + (q − 0.5)(2a − 1)(1 − 2f): q is how often the law is right, a how often the judge is, and f its flip rate between chats.
- **Exact test at .05, power .8, one pair per song per law** (pairs from one song are not independent):
  - law right 0.9, judge right 0.9, flips 0.1: **23 pairs, 46 chats**;
  - law right 0.8, judge 0.9, flips 0.1: **42 pairs, 84 chats**;
  - law right 0.7, judge 0.9, flips 0.1: **98 pairs**.
- **For comparison, P1 today** (11 places, pass at 9): even with the writer as a perfect judge, a law right 0.8 of the time passes only 0.62 of the time.
- **What a passing law then means:** that law and judge agree, well beyond chance, at a fineness the judge is shown to read. It does not show the law is right about listeners. PROTOCOL.md says the same of the judge. That is the yardstick's honest limit. Two judges from different makers, each calibrated, agreeing with the law, narrow it.

## 5. The smallest design the writer could run
Run by hand, one fresh chat at a time, nothing sent by any window:
1. **Per judge, the gates:** pair 1 and the identical pair, each twice order-swapped: 4 chats.
2. **Per judge, one rung at the question's fineness:** three planted-fault pairs at rung 5, each twice: 6 chats. A judge that misses any is not used for that question.
3. **Per law, the question:** about 23 pairs from 23 different songs' records, each twice: about 46 chats. That holds only if the law is strong (right 0.9) and the judge steady (f ≤ 0.1). The flip rate read in steps 1 and 2 sets the number before step 3 begins: write it first.

About 56 chats for one law and one judge. This is the reason **one law at a time, chosen by the framework (FRAMEWORK.md), not by the last lead**, should go to the judge. The order's item 3 says the same of P1.

## 6. What would show this page wrong
- If a judge passes rung 5 with reasons but its order-swapped chats disagree often (f above 0.2), section 4's counts roughly double. The page has no way to know f before the judge is run.
- If b/2 understates guessing (judges name the middle bars, where faults often sit), section 2's chances are too small. Place each fault at a coin-chosen bar to keep them honest.

## Amendment, 15 Dec 13:5x: structural pairs (the framework's first law)
- Where versions differ by the order or count of sections, nearly every bar after the first move differs (b near 1), so a reason naming bars adds no power. **The side alone must carry the reading:** 14 straight passes for accuracy above 0.8, or 3 of 3 only at a structural rung whose reason can be checked by **section** ("the chorus comes twice in a row") rather than by bar.
- **No B2 floor is structural,** so no agreed structural fault exists yet to calibrate on. Until one is named, a judge's structural preferences are uncalibrated.
- **Pairs where the law and convention agree calibrate the judge; only pairs where they part are evidence for the law** (FRAMEWORK_CHECK J).

## Amendment, 15 Dec 14:2x: the structural rung (the maintainer's ask, 14:20)
The rung must be a fault agreed to be a fault, not a derivation's prediction. It must be made by the **same kind of change** as the law's pair, the order of one set of sections, with nothing else changed. And its reason must be checkable by **section**.
- **S1, the song ends on its bridge.** The sound order (for example V C V C B C) against the same sections with the last two swapped (V C V C C B). The song then stops on its bridge.
  - Why it is a fault by agreement: the close returns to the frame (F4; PR04's floor, "closes release").
  - **Use only songs whose bridge ends off the tonic,** on its last sung note and its last chord, read from the record before the pair is made. Otherwise the swap may not be a fault.
  - A pass names the ending: "B ends on the bridge" or "B does not close".
- **S2, one section's lines put in a scrambled order inside it** (the maintainer's example, by lines, not bars, so each line stays whole). The rhyme scheme and the sense of that section break.
  - The words move too, so a reason may lean on the words. The reason counts only if it names the music at that section: the tune's lines out of shape, or the cadence in the wrong place.
  - S2 is finer than S1. It is a section-level fault, nearer in kind to the law than any B2 floor.
- **The order of rungs for the first law:**
  1. gates: pair 1 and the identical pair;
  2. S1;
  3. S2;
  4. then the law's divergent pairs, under FRAMEWORK_CHECK K and L.
  Each rung is three pairs from three songs, each shown twice with A and B swapped.
- **What would make S1 wrong:** a judge may prefer the bridge ending as bold. Then S1 is not a fault to that judge, and it cannot be calibrated on order at all. That would be said, not mended.

## Amendment, 15 Dec 16:3x: S1's records (`s1_bridge_endings.py`, output beside it)
Read from the held, spent records only. The rule was written in the script before it ran: a bridge qualifies when its last sung note is off the tonic, its last chord is not I, and the song's last sung section is a chorus. Songs 65, 67, 69, 70, 72 to 75 and 77 to 79 were not opened, and the hold-outs 49 and 59 were left out.
- **Four qualify: 52, 58, 66 and 71.** Each bridge ends on V with the melody off the tonic.
- **Not used:**
  - 50 and 60: the bridge's last note is on the tonic;
  - 61 and 68: the last chord is I;
  - 54, 55 and 76: no bridge.
- **Three are needed for the rung.** Use 52, 58 and 66. Song 71's run did not pass its own marks (the ledger: "NOT passed"), so its record may not be a sound side. It is a reserve only.
- **How each pair is made:**
  - The bridge moves to after the last chorus.
  - **The outro is cut on both versions,** so that an instrumental close does not resolve the fault. Cutting it is the same change on both sides.
  - Nothing else moves.
  - A pass names the close.

## Amendment, 15 Dec 17:3x: S2's and Z's records (`s2_and_z_candidates.py`, rules in its docstring before it ran)
- **Song 71 is now out of the reserve:** it went back into build on the design route at 17:20. S1 stands on 52, 58 and 66.
- **S2 (a section's lines scrambled):** every one of the ten usable records has sections of 4 or more lines, each with its own tune. Take one section a song, from three songs not used for S1: **54, 55 and 60** (a first verse each).
- **Z (two faults together against apart; FRAMEWORK v10's first law):**
  - All ten usable records hold qualifying pairs: two lines of one verse, neither the last, with equal note counts, stresses on both, and tunes that return equally often. That is 2 to 14 pairs a song.
  - **Ten songs is under the count.** About 23 independent songs are needed at the strongest settings (section 4), and more if the judge's flip rate is high. One pair a song is used, never two.
  - So **Z's reading, with these records alone, is a pilot of 10.** It passes only at 9 or more of 10 (exact, .05: 9 of 10 has p .011), and it is no reading otherwise. The other 13 songs must come from new builds, each a song's first record, never a forbidden song.
- **Which faults:** rung 5's (one stressed syllable off the beat and shortened) and rung 4's (the line's last note cut short), the same two in every pair.
  - "Together": both on line a.
  - "Apart": one on line a and one on line b. Which line takes which fault is set by a seeded coin.
  - The judge must have passed rungs 4 and 5 first, so that it is shown to see each fault alone.

## Where every pair stands, 16 Dec 05:0x (for the morning briefing)
| pair | what it tests | records | waits on |
|---|---|---|---|
| **pair 1** (song 78, tune shuffled in every bar) | the judge reads the file at all (a gate) | made (the maintainer) | the writer's answer, two chats, A and B swapped |
| **pair 2** (identical versions) | the judge does not invent | to be made: one record twice | after pair 1 |
| **rungs 4 and 5** (a line's end cut; a stress off the beat) | the judge sees each single fault | rung 5's fault (P11 swap) passed B2; copies on six songs in `studies/framework/probes/` (made under P11 without the word rule) | built as judge pairs once pairs 1 and 2 pass, under late v7's word rule |
| **S1** (song ends on its bridge) | a structural rung | songs 52, 58, 66 named | built once pairs 1 and 2 pass |
| **S2** (a section's lines scrambled) | a finer structural rung | songs 54, 55, 60 named | the same |
| **the hook crossing** (FORMULAS 8.3; first margin law) | bold kept lines; the gain follows hearings | **none built.** Three levels per song (heard once, 2 to 3 times, most); the leap on a stressed or held syllable with FIT_ACCENT equal | a rule file and a builder (mine, when asked), after my 03:23 check |
| **A B C D against A A B A** (second margin law) | memory's count: inner repetition past n\* | none built; only choruses heard 4+ times (sign holds at half credit there) | a builder; and Pd's bench reading at 10:17 says whether writers lean this way |
| **Z** (two faults together or apart) | the cues' independence | **4 pairs** (54, 55, 61, 76), key `KEY_Z.json` | 6 more from new songs' first records (pilot of 10) |
| **late is cheaper** | L5's thread | **2 pairs** (61, 66), key `KEY_LATE.json` | 8 more from new songs' first records (pilot of 10) |
| span and bridge pairs | CARRY's order; the fitted constants | templates only | dropped unless asked for again (PROTOCOL 03:06) |

**What is built and waiting:** pair 1, Z's four, late's two. **What blocks everything:** pair 1's answer. **What the margin laws need from me next:** a builder for the hook crossing at three levels, and one for A B C D. Each needs its rule written first. None can reach a pilot of 10 from the ten usable records alone.

## Where every pair stands, 16 Dec 13:3x (after the maintainer's 11:07 order)
| pair | records | waits on |
|---|---|---|
| pair 1 (gate) | made (the maintainer) | the writer's answer, A and B swapped |
| pair 2 (identical) | one record twice, to make | pair 1 |
| rungs 4 and 5 | rung 5's swap passed B2 (P11) | pairs 1 and 2; built under late v7's word rule |
| S1, S2 (structural rungs) | songs named (S1 52, 58, 66; S2 54, 55, 60) | pairs 1 and 2 |
| **Z** (two faults together or apart), **leads** | **4 pairs** (54, 55, 61, 76), `KEY_Z.json` | the rungs; 6 more from new songs' first records |
| **late is cheaper**, **leads** | **2 pairs** (61, 66), `KEY_LATE.json` | the rungs; 8 more from new songs' first records |
| A B C D, last | builder written; none in the ten records | a song with a chorus of 4+ hearings and lines 1, 2, 4 matched; its bench form (Pd) killed, said beside |
| hook crossing | builder written; none in the ten records | **no song is made to order for it** (11:07); its bench form (the dose) killed |

**The margin quantities' floors (not judge pairs):**
- P12 was read at 10:28: MARGIN saw its breaks, and its controls failed on two premises of mine and one seam.
- P12b's mended controls are made, and the floor marks (the nines' lowest) are committed.
- P12b waits on judging research with MARGIN2. P13 (GIVEN_BACK) reads near 0 on the older records.
