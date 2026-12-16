# Checking FORMULAS.md, v1 (test songs; one page, amended)

**Mantra: engine checked** (FORMULAS.md v1 on branch formulas; its code output; FRAMEWORK v5's F3, for where the two pages meet); **goal** (what a song is the solution to, and from that, which song is better); **mathematics first** (the steps read in the order the formulas window asked: weakest first; no song opened).

**The proposal is the right size.** One extremum, assumptions marked apart, laws with kills, two failures reported and not re-formed. Below are the five steps it asked about, in its order, plus one place it meets FRAMEWORK.

## L6 step 2 (the end is the floor): does not follow from A8, and it carries the whole arch
- **A8 is breath running down.** That gives a **drift**: a pitch trend falling across the phrase. A drift added to a walk pinned at both ends leaves the mean a straight line (step 5's own check). It does not give a **floor**, a barrier the walk may not cross.
- **The arch comes from the floor alone.** Step 3's object, a walk conditioned never to go under its end, is what any random walk looks like once you keep only the phrases that end on their lowest note.
- **So predictions (a) to (d) are what a plain random walk shows under that selection.** "Phrases that end on their lowest note arch; those that do not, do not; those that end on their highest note show a valley." Each is true of random walks sorted by where their end falls. They cannot tell P from a walk with no principle at all.
- **What would carry content:** a reason, from A1 to A8, that a phrase **must** end at or near its lowest note. That would be a claim about how often, which the notes can test. L6 as written assumes it.
- **Grade:** step 2 does not follow, and steps 3 to 5 are sound arithmetic on an assumption. The already-failed height ("about four times too high") fits this reading: the floor is real only some of the time.

## L3 step 2 (what a level costs): under the page's own currency, group size is free
- **The step assumes a level costs its g places (or g − 1).** That is radix economy, a cost borrowed from hardware.
- **A4 measures memory in bits.** To know where you are in a group of g takes log2 g bits a level. Over ln N / ln g levels that totals **log2 g × ln N / ln g = log2 N, the same for every g.** Under A4's own count, the depth of a hierarchy is free and no group size is preferred.
- **2 and 3 come out only if a level's cost grows faster than log g.** That is a fact about the cost, not derived from A1 to A8. If one level has a fixed overhead (a downbeat to mark) plus log2 g bits, small g wins. With no overhead, nothing does.
- **Grade:** does not follow as written. Name the overhead (what a level costs beyond its bits, and why), and the law then follows from that.

## L7 step 4 (the two switches): the fourth cell is not filled, and it is where most songs sit
- The switches are story (yes or no) and crowd (yes or no). That is four cells. The page fills three and then gives the fourth to **notation**, which is a third switch, not the fourth cell.
- **The empty cell is no story and no crowd:** one singer, little to tell. That is most of the records the project holds (a solo love song), and they are verse and refrain.
- So either the refrain must follow without the crowd (from L8: identity needs a part that returns whole), or the crowd switch must be read as any listener singing along. Say which. As written, the step does not derive the form of most songs we hold.
- **Kill (c)** is close to true by definition. A through-composed song kept by ear would be passed on as text over a stock tune (epic recitation), which the page would read as verses only. Name what would count as through-composed.

## L1 step 4 (least description): the set is right, and the count is a tolerance
- Two step sizes from stacked fifths giving N in {2, 3, 5, 7, 12, 17} is correct (well-formed scales), and the origin-finding reason is sound. The diatonic's unique tritone is a known source of key-finding (Browne 1981), which supports step 4 for 7. The pentatonic has no such interval, so step 4 marks its origin less well than the page implies.
- **"Three sizes is more to learn for no gain" is asserted.** It needs the same cost as L3, and has the same gap.
- **Step 2's "5 or 7" is set by z, not by σ.** At σ = 0.3 to 0.9, z = 1.96 gives N_max from 3.4 to 10.2: any of 3, 5 or 7. At z = 1, N_max at σ = 0.3 is 20. The claim reads "7 if the voice is good and the tolerance strict". Prediction (a), N ∝ 1/σ, survives any z; the numbers do not.

## L7 step 3 (the tie between line length, end cost and returns): the algebra holds; the tie joins two different losses
- **The algebra checks:** with U ∝ (1 − r)/(L + c) and r = (1 − ε)^L, dU/dL = 0 gives r ln(1/r)/(1 − r) = L/(L + c) exactly.
- **But it uses one ε for two things:**
  - L5's ε is the chance a **singer loses the thread while singing** a note;
  - L7's r = (1 − ε)^L is the chance **one hearing stores** a line whole.
  - One is a performance error, the other an encoding failure across hearings. The tie, and prediction (a), the page's sharpest, hold only if they are one process at one rate. That is a ninth assumption. State it, or the tie is not derived.
- **It also assumes every line sits at its own optimum L\*** (P, line by line). Real lines may not, and the test of (a) should not assume it. Read (a) only where c and L are both measured, and say that P is under test there.

## Where FORMULAS meets FRAMEWORK
- **L7 step 1 treats hearings as independent trials:** 1 − (1 − r)^n. FRAMEWORK's F3 (ACT-R) holds that traces sum and decay, and that spacing matters.
- So the two pages disagree on what a return does, and the disagreement decides L7's n. A return that comes too soon adds less under F3. Under L7 it adds the same.
- The page says spacing is "M1's ground, not re-derived". But L7's count n is only right where spacing is ideal. Say so, or take F3's form.

## Verdict
- **Holds as arithmetic:** L1 steps 2, 3 and 5; L2 steps 1 and 5; L5 step 2; L7 step 3's algebra; L8.
- **Does not follow as written:**
  - L6 step 2: the floor, which carries the arch;
  - L3 step 2: under A4's bits, group size is free;
  - L7 step 4: the fourth cell;
  - L7 step 3's single ε.
- **Asserted where it is said to be derived:** L1 step 4's "three sizes for no gain".
- **The sharpest claim, L7 (a),** should not be read until the two ε are joined by a stated assumption.

## v2, read 15 Dec 19:1x (formulas at c39037f4)
**Every point of the v1 check is taken or answered** (section 11). Research vectors checked L3 step 3, L5 step 4 and L9 at 18:10. Below are the rest, and the law for a judge.

- **L3: my mend was wrong, and the page is right to refuse it.** A fixed charge a per level, with or without A4's log2 g bits, totals a·ln N/ln g + log2 N, which falls as g grows: it favours large groups. The counting cost from A10 and L2's drift, (g − 1)/ln g, gives 2 best and 3 next. Step 3's "each level adds equally" (a higher slip rarer and dearer by the same factor) is asserted rather than shown. It should get one line of argument, or the word "assumed".
- **L6 withdrawn, the lemma kept, the null rates added (0.28 at 8 notes, 0.22 at 13).** That is exactly what was needed. Nothing further.
- **L7:** F3 taken as the rule for a return, the count made a floor, the switches a classification, the tie regraded as a test of A9. All correct.
- **A9 named.** Every tie between laws is now a test of it, as said.

### Late is cheaper (L5 step 4; section 12): the derivation holds for a singer, and the judge is not one
- **Step 4 follows from step 1:** a fault at note j costs the rest of the line, so a late fault costs less. The pair genuinely parts three accounts: L5 says late is better; FRAMEWORK's product form says no difference; weight-of-the-ending accounts say early is better. Convention does not decide it.
- **But step 1's mechanism is a singer losing the thread in real time** (A4 to A6). The judge reads a printed score and a MIDI file, and loses no thread (research vectors said the same at 18:10). So:
  - **a judge preferring the late fault supports L5;**
  - **a judge that is indifferent says nothing about L5.** It is a reader, not a singer. The page's kill ("if the judge is indifferent ... L5 and L7 fall together") is too strong for this judge. It holds for listeners or singers asked in real time.
  - **A judge preferring the early fault is evidence against L5,** if its reason names the place.
  - Write this before any reading.
- **A confound the build must hold fixed:** in English lines the second-from-last note often carries the rhyme word's stress. A fault there hits the line's most salient syllable, which favours "early is better" for reasons outside L5. The build should take only lines whose last word is one syllable, so that note L−1 is **not** the rhyme word.

## v4, read 15 Dec 21:0x (formulas at 3a4e22c): L1 step 3 and L2 step 6, as asked
Probe: `formulas_v4_l1_spacing.py` (made-up values only), output beside it.

### L1 step 3: the bracket is computed on even spacing, and the real sets are not even
- **Step 3 takes ε(N) = 2Q(6/Nσ), places evenly round the octave.** Step 8 says the fifth-built sets are not even, but leaves step 3 as computed. The difference is large:
  - seven places have two half steps;
  - at σ = 0.4, a note's chance of being taken for a neighbour, averaged over the seven real places, is **0.069**, against 0.032 for seven even places;
  - five places (steps of 2 and 3) is 0.008.
- **On the real sets {2, 3, 5, 7, 12}, at the dear end, N\* is 5 at every σ from 0.3 to 0.9.** At even spacing it was 7 at σ 0.3 and 3 at 0.75 and 0.9.
- **At the cheap end** it is 12 up to σ 0.45 (12 is excluded by step 7), 7 from 0.5 to 0.75, and 5 at 0.9.
- So **"5 is the safe answer, 7 the ambitious one" gets stronger.** With the real sets, 7 is never chosen when a misplaced note loses the thread. That sharpens prediction (c) and should be stated on the real sets.
- **This also reverses step 4.** Step 4's contradiction (a pitch misplaced only 3 to 12 times in a thousand) is the even-spacing figure.
  - On the real seven places, ε is **0.028 at σ 0.3, 0.069 at 0.4, 0.123 at 0.5**.
  - L5's ε is 0.03 to 0.08, which is the same range as σ of 0.3 to 0.4.
  - So **A9 may cover L1 after all** for a seven-place tune. Step 4 should be recomputed on the real sets before A9 is withdrawn from L1.
- **Whether log2 N is a note's worth:** it is the most a note on N places could carry, with every place equally likely and any step allowed.
  - Under L4's own ensemble, steps are drawn by cost, so a note carries h < log2 N. Most of what an extra place adds is finer steps, which the cost makes rarer.
  - So log2 N overstates the gain from more places, and **biases N\* upward at both ends.**
  - The fix is to use the entropy of L4's walk on N places at the tune's mean step cost. With it the bracket can only move down, which favours 5 again.
- **Are the two ends the right bracket?** "Loses the thread" (L5) and "loses only itself" are the extremes of a misplaced note's cost, so yes, they bound it. Read on the real sets they agree at 5 or 7 for σ 0.5 to 0.9, and part only at σ 0.45 or less.

### L2 step 6: two premises carry it
- **"An origin note carries no identity"** is not Q3/Q9's definition. Q9 counts the surprise of every first hearing, and a step that lands on the origin has a surprise under L4 like any step. Step 6 needs "a landing on home is predicted, so its surprise is near zero". That holds only after the frame is set, and it is circular if home's frequency is what sets the prediction. Name it as an assumption.
- **"Only a sounding of the origin re-sets the frame."** L2 step 3 and L1 step 6 say the lattice's unevenness also marks the origin. A half step, or seven places' tritone, locates the frame without sounding home (Browne 1981, as cited). So other notes re-set it too, and **step 6 gives an upper bound on how often home must sound,** not its rate: one note in nine to one in six at most.
- **Prediction (d) holds only under the named sub-assumption** (the frame lost as the thread is). As the page says, read it as a test of that, not of step 6.

## v5, read 16 Dec 00:4x (formulas at 51bb99d1): L1 on the real sets, and L10
- **L1:** taken in full, and with L4's walk as a note's worth, as asked. "Five if a wrong note loses the thread, seven if only itself" is now the width of a named cost. Withdrawing the v4 withdrawal is right, and so is naming A9's new prediction with the expectation that it is false. Nothing further.

### L10 (the varied return is a mark): step 4's exception covers most refrains, and that sharpens the law
- **Steps 1 to 3 follow,** given A6 (the next unit must be known before it comes). The size of a mark: telling one of k hearings takes log2 k bits, and one note carries about h ≈ 2.8 (L8), so one note marks up to about seven hearings. Step 2's "about one note" holds for any song we hold.
- **But the hearing is often told already, by what came just before.** A refrain sung after verse 2 is known to be the second refrain because verse 2 has just been sung, and verse 2's words differ. So step 4's exception ("unless something else already tells which hearing it is") applies to **every refrain separated from the last by a verse.**
- **The mark is then needed only where identical units are adjacent,** with nothing different between them:
  - a line sung twice in a row;
  - a refrain repeated back to back (the double chorus at the end);
  - the same refrain after a bridge that is itself repeated.
- **Prediction, sharper than (b) and new:** varied endings are more frequent on returns that follow their source **directly** than on returns separated from it by different material. (b), "the last refrain differs most", follows from this wherever the song ends on a double chorus. It is the same law, read where it applies.
- **Kill:** varied endings no more frequent on adjacent returns than on separated ones.
- **Its meeting with FRAMEWORK's AA** (variation past n\*) is worth stating. The two give different reasons and can be told apart: AA predicts more variation **later in the song**, and L10 predicts more variation **between adjacent identical units**. A double chorus at the end satisfies both, so the test should hold position fixed when it reads adjacency.

## v6: the margin, read 16 Dec 03:2x (formulas at c2c97edd)
- **8.1 and 8.2 follow from P** ("of two songs both given back, the dearer to give back is the better"). 8.2's correction is right: "surprise is cost" says surprise is never free, not that it cannot be the margin.
- **8.3, bold against plain in the hook. Two checks before it is built:**
  - **"Every cue sound in both" needs the prosody cue held.** A leap of a fifth or sixth that lands on a stressed syllable makes a local pitch peak there, which FIT_ACCENT reads (research vectors' 02:57 point). Then FRAMEWORK's P(decoded) differs between the versions, and FRAMEWORK no longer says "no difference".
    - Build the pair so the leap lands where the step landed, with the same stress and the same local-peak status: FIT_ACCENT equal on both sides, printed before the pair is used. Otherwise the pair parts this page from FRAMEWORK for a reason neither names.
  - **"No convention decides it" is weaker than stated.** Songwriting lore says to give the hook a distinctive interval and keep verse lines speech-like. That lore predicts both halves of the crossing: bold in the hook, plain in a line heard once. So the crossing does not part this page from convention. It parts it from "interest for its own sake" (bold everywhere) and from likeness (plain everywhere), as the page says.
    - Say "no convention" only of the single hook pair, and even there a judge may prefer the leap because the lore says hooks should leap.
    - The evidence that tells P from the lore is a sign the lore does not give: the **size** of the crossing tracking hearings (a line heard 3 times against 6). The lore has no count in it.
- **8.4, the shared pair:** the same check as FRAMEWORK's (partial matching on A A B A's repeated tune with new words). "Two grounds, one pair" holds only if both pages count those returns the same way.
- **8.5, the limit:** stated, and right to include "the claim itself may be false".

### Side by side, for the morning
- **Both pages say** the margin between two sound songs is memory's alone: what is kept (FRAMEWORK) and what is kept for its cost (FORMULAS). Both rank A B C D over A A B A in a chorus that returns often. That pair is shared, and it needs the partial-matching check above.
- **Only FORMULAS has a term for how particular a kept line is** (bold against plain in the hook). FRAMEWORK says no difference there. So the hook pair is the one that tells the two pages apart, once the prosody cue is held equal.
- **Neither page has a pair at a size a judge is shown to see** (1 to 15%). The gross-fault laws (Z, late is cheaper) remain the only ones whose difference is large enough for the rungs.

## v7: the dose form and HOOK_DOSE_RULE.md, read 16 Dec 06:4x, before any reading (formulas at a4539461)
- **§8.4's derivation:** research vectors found it holds (06:03). I agree on the arithmetic. "Surprise a note = h/x\*" follows under P read strictly or an S-shaped φ, and the page names the concave case as giving no relation.
- **The rule's guard against the lore does not hold inside the CHORUS group.** The lore is about the **hook line**, not the chorus section: the line given the distinctive interval is the one repeated, often inside the chorus itself (A A B A; a title line sung twice). So among a song's chorus lines, the most-heard line is the hook, and the lore puts a leap there. **The lore gives a rising trend inside the chorus group by itself.** Reading inside groups removes the lore's chorus-against-verse step, but not its hook-against-other-chorus-lines step.
- **Mend, before reading:** make the **OTHER group the reading of record** (verse, pre-chorus and bridge lines heard 1 to 3 times, where the lore says lines stay speech-like and has no trend), and print the CHORUS group beside. Or keep both groups and drop each song's single most-heard line before reading. Either way the lore then predicts flat, and only P predicts rising.
- **The other confounds are named well.** Exact returns favouring plain lines is the right one to flag, and the near count beside handles it.

## v8: identity_quantity.py's steps, read 16 Dec 09:5x (formulas at 29f1ad45)
- **Each term is what §8 says.** The line type is its moves and lengths, so transposition is free. I_u is counted once (Q9). E_u = L_u h_u. The two prices are stated apart, and the leak is said, with its 1.5%.
- **GIVEN_BACK is a step function of hearings at n.** A type heard n − 1 times adds 0, and heard n times adds its whole I. So any pair that moves one type across n swings GIVEN_BACK by that type's whole identity, which is far more than any change of boldness.
  - P13's break keeps h (the same tune changed in every hearing) and P12_count_split moves h deliberately, so both are read as intended.
  - But a judge pair must hold every type's h on the same side of n, or GIVEN_BACK reads the count, not the boldness. Say it beside the hook pair's rule.
- **On engine records, exact types undercount hearings.** The engine varies returns by default (fix 962). In five of the six P12 songs the most-heard exact tune is heard twice, so GIVEN_BACK at n = 3 may be 0 on the song itself, as my 09:14 post says.
  - The file says near returns are not supplied. Until they are, GIVEN_BACK reads designed songs (which return refrains exactly, maintainer 08:05) and not the older records.
  - That is a limit on where it applies, not a flaw in its steps.
- **RATE divides by all sung notes, not kept notes.** It therefore rises when once-heard matter is cut or made shorter, which is §8.1's "plain or out", read through length. A pair that changes only boldness keeps the denominator, so it is unaffected.
- **HOOK_BITS, DOSE, ONCE, SPREAD and BAND are prints, as said.** DOSE over non-chorus types follows the mended HOOK_DOSE_RULE.

## v9: HYMN_RETURN_RULE.md, read 16 Dec 12:2x before any reading (formulas at 0ab3e247)
- **Steps:** the voice cap (A1, A6) acts on every line in a hymn, so who-sings predicts no difference between returning lines and once-heard lines. Holding position across tunes is the right guard. The kill and its withdrawal are clear.
- **Its "pass" is also what no law at all predicts.** A null account of boldness against returns also gives no fall. So the reading can only kill who-sings, never support it. The page calls the pass weak; it should say plainly that **only the kill is informative**, so it is not later counted as support.
- **A tune-level confound in the kill's favour:** at one position, RETURNED and ONCE compare whole tune forms (A A B A against A B C D, through-composed). Through-composed hymn tunes are a different kind and era (art hymns), likely bolder throughout. That alone could make RETURNED look plainer, a kill with no help from returning. The metre strata beside do not hold form or era.
  - Print beside: the same reading using only each tune's line that does **not** return (a B line at position 3, against line 3 of an A B C D tune). If those differ too, the difference is tune kind, not returning.
- **Shared bench with Pe:** both count each tune once, and Pe now reads one text per tune. Neither reading should be counted twice toward FRAMEWORK and FORMULAS as independent, since the hymns and the tunes are the same.
