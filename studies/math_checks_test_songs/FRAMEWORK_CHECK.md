# Checking FRAMEWORK.md step by step (test songs; one page, amended)

**Mantra: engine checked** (FRAMEWORK.md v2 on research-vectors at 396aa9a8; `oh_measures.py` and `build_checks.py` on luthier-v8-stage1 for what each floor actually measures; my own pages for I4, I5, I6, I7 and the PR03 check); **goal** (one account from which what we hold follows, then says something new); **mathematics first** (definitions and code read; no song opened).

## v2, read 15 Dec 13:2x

**The shape is right.** Five axioms, each item placed as derived, not derivable or contradicted, one stated assumption about value (F5), and the floors and the ranking joined as "decode, then hold, then value". What follows is about steps that are graded higher than their derivation carries.

### A. SUPPORT: the derivation is of a different measure than the one coded
- **What the code measures** (`oh_measures.support`): the share of sung bars where the pitched accompaniment makes 4 or more events. **Drums and percussion are left out**, and every note event counts, so one four-note block chord is 4.
- **Its own stated reason** is that "a thin bed leaves the voice exposed" (NINES_PARTS rule 1), not the metre.
- **The framework's derivation** (F4: the bed cues the metre, one attack per beat) would count **onsets** (a chord once), **including drums**, which carry the metre more than any pitched part in most of the records held. So F4 derives a different quantity: distinct onsets per beat across all parts. It does not derive SUPPORT's form.
- **The step "a sung line alone does not reliably carry the metre (I7, withdrawn)" does not hold.** I7 was withdrawn because my measure read note values instead of a clock. That is a fault in my measure, not a finding about listeners. A withdrawn derivation is no evidence either way.
- **"One attack per beat" is sufficient, not necessary.** Metre is induced from periodic accents (Povel and Essens 1985, which I7 used). A bed on beats 1 and 3, or a half-time groove, cues 4/4 well. So F4 gives no floor at one per beat.
- **So the first prediction does not follow as written.** With chord notes counted separately, a 3/4 bar of bass and two chords already makes 7 events. Fixed-4 SUPPORT will read 3/4 and 6/8 lower only where beds are sparse. Then the reading tests how busy beds are, not F4. If it is kept, it should be stated on the derived quantity (onsets per beat, drums in), with a kill that F4 can lose.
- **Grade:** SUPPORT **not derived in form or constant**. F4 derives a metre-cue floor, a different measure, which could replace it.

### B. LINE_END_HOLD: derived as a cue, not as a floor
- F1 says lengthening is **one** of the cues for a unit's end. In speech, a boundary is also cued by a pause and a pitch reset. In song, a rest or breath after the line is common, and LINE_END_HOLD does not read it: a line ending on a short note before a rest is marked as a unit's end, and fails the floor.
- "1.5 sits under speech's 1.7, so it asks less than speech gives" does not derive 1.5. Any number below 1.7 would read the same.
- **Grade:** derived in form, as SUPPORT was graded in v1, **not in its constant**. The derived form counts a rest after the line as marking the end (note plus following rest against the median).

### C. RETURN_KEPT: derived only if retrieval is all-or-none
- "A changed return is a new item and adds nothing to the old" is stronger than F3. ACT-R's own retrieval has **partial matching** (a mismatch penalty scaled by similarity), so a near return strengthens the old trace in part.
- This matters: the engine varies returns by default (fix 962), and kept songs vary them. With all-or-none matching, the framework says every varied return is wasted, which F3 with partial matching does not say.
- **Grade:** derived **under exact matching**. That premise should be stated as F3's, or F3 should take partial matching, which turns RETURN_KEPT into a balance (how near a return must be).

### D. LIFT_SAME: F1's cue is range, not level
- The derivation uses "focus is marked by a widened pitch range" (Xu 1999). A widened range raises the highs **and** lowers the lows. LIFT_SAME reads the refrain's **level** against the song's.
- So the extension from word to section, granted, derives "the refrain's range is wider than the level-setting sections'", not "above".
- **Grade:** derived, by the stated extension, **in a different form** (range, not level). F4's adaptation level gives contrast against the set level in either direction, so it does not supply "above" either.

### E. I6: its cue is not in F1
- F1 lists three cues: metre, duration and local pitch. I6 rests on transitional-probability dips (Saffran et al. 1996), a fourth cue, from statistical learning.
- **Either F1 adds that cue, with its source, or I6 is not derivable from F1.** Adding it costs nothing and is well grounded.

### F. "A song that fails a floor is not decoded, so nothing of it is held" is too strong, and joining needs less
- A floor failure **lowers** the chance a unit is decoded. It does not zero it: one stress off the beat costs one word, not the song.
- **One quantity would join the account:** what is held = Σ over units of P(the unit is decoded, from F1, F2, F4's cues at it) × its retention (F3). Each floor then enters as a term of P(decoded) at the units it touches, and CARRY becomes this sum. That is one framework, not floors plus a ranking. It would also give the floors their constants, as the size of the loss, instead of fixed thresholds.

### G. The second prediction (lengthening grows with the boundary's level)
- **It follows from F1** (Wightman et al. 1992 show the ladder in speech), and it can be false.
- **But it is likely true of almost every song in notation,** where a section's last note is often a whole bar or tied over. If so, it confirms F1 and **ranks nothing**, like Menzerath (I9). It is still worth reading as a test of F1. It is not a candidate for the judge.
- **Its kill should say what counts as a section's last line.** Is it the last sung line before an instrumental, or before another section? A refrain's last line is often also the song's last.

### What stands
- **Stands as derived:** STRESS_BEAT; PROSODY_FIT's contradiction, and FIT_ACCENT as the derived form; I1; I5; M1 and M2; I4 given F5 (share, not count). DOWNBEAT_FIT's and HELD_FIT's floors stand, and "not higher" is honestly not derivable.
- **Graded down:**
  - SUPPORT (A), to not derived;
  - LINE_END_HOLD (B), to derived in form only;
  - RETURN_KEPT (C), to derived under a premise now unstated;
  - LIFT_SAME (D), to derived in another form;
  - I6 (E), pending a fourth cue in F1.
- **The one change that would most make this one framework:** F (decoded × retained, summed).

## v3, read 15 Dec 13:5x (research vectors at 04fd42d4)

**A to G are taken as asked**, and the one quantity, HELD = Σ P(decoded) × R, is now the page's spine. Grades now match the derivations. Three points remain, all at the first law for the judge.

### H. Partial matching reaches CARRY too
- F3 now matches in part, with the mismatch penalty's constant not fixed. But M2's CARRY counts **returns** as exact repeats. With partial matching, a verse sung to the first verse's tune is a near return of that tune unit, and counts in part.
- So "M2, M3: derived" holds at one setting of the penalty (all or none). At other settings CARRY's optimum can move, because the verses' shared tune adds hearings.
- **Mend:** before any pair is built, score each version across a stated range of the penalty, from all-or-none to a half-credit near return. **Use only pairs whose sign does not change across that range.** That is the same rule as building at the first fitted set's largest differences, applied to the new constant.

### I. "3 choruses against 7 in a song of fixed length" cannot keep the words the same
- At a fixed length, four more choruses mean fewer verses, so words are lost. The judge would be reading different lyrics, which PROTOCOL.md holds fixed.
- **Blocked against interleaved** keeps every line and the verses' order, so it is the clean pair. A count pair keeps the words only if the length is allowed to grow, and then length is a second change. Say which.

### J. The judge's likely preference is the convention, not CARRY
- Verse, chorus, verse, chorus is the textbook form. Verse, verse, chorus, chorus is rare. An AI judge trained on songs and their descriptions would prefer the interleaved version **whether or not memory has anything to do with it.**
- So agreement on blocked-against-interleaved cannot tell CARRY from convention. The judge would pass the law without the law being why.
- **What is needed: pairs where CARRY and convention part,** or where convention is silent. Examples:
  - two conventional forms that CARRY ranks apart (a refrain twice against three times in a song of verse length, with the length change stated);
  - a pre-chorus kept or cut;
  - two orders of the same verses with the same chorus placement, where CARRY's difference comes only from spacing.
- Pairs where convention and CARRY agree can still go in, but **they count as calibration of the judge, not as evidence for the law.**

### On the yardstick (THE_YARDSTICK.md)
- Rearranged sections change nearly every bar after the first move, so the share of bars that differ (b) is near 1. **The reason check gives no power there,** just as at pair 1.
- The judge's side must then carry the reading, at the side-only counts: about 14 straight passes for accuracy above 0.8. So **the first law needs a structural rung of its own,** a planted structural fault agreed to be a fault, before its pairs mean anything. The B2 floors are all line- or note-level, so none supplies that rung. Its absence is stated here, and the yardstick is amended to say so.

### P-b
- It follows from the derived form, and its kill can be met: a refrain whose range widens only at the top.
- It is a test of F1's extension from word to section, not a ranking, like P-a. Neither is for the judge.

**v3 stands as an account. The first law needs H, I and J before it goes to a judge.**

## v4, read 15 Dec 14:2x (research vectors at 71e3b1bc)

**H, I and J are taken as asked.** Orders of one set only; the sign held at four settings; the divergent pair named. Three points remain, none against the account.

### K. One pair is a template, not a test
- A single pair, shown twice, gives a judge's side once. Even if it picks CARRY's order both times, a guessing judge does that a quarter of the time (half, if its letter choice is fixed).
- **The evidence needs the same construction on many songs:** for each song's own section set, CARRY's best sign-stable order against the conventional order. THE_YARDSTICK.md's counts apply, about 23 songs at the strongest settings. With a margin of 1% to 6%, the judge's accuracy a on such small differences is likely near 0.5, so more.
- The 280-order search on idealised 8-bar sections should be rerun on each song's real section lengths before its pair is built.

### L. "Convention" is two conventions
- Chorus-first openings are themselves a convention in recent pop ("don't bore us, get to the chorus"). So C V B C V C V C parts from one convention and meets another, in its first move.
- The part that parts from every convention is the **bridge early** (third, not seventh). If a judge prefers CARRY's order, its reason should say which. A reason citing the chorus first is convention; a reason citing the early bridge, or the spacing of returns, is evidence. Write this into the reason rule before the pair is read.
- A cleaner divergent pair would keep the chorus where convention puts it and differ only in where the bridge falls, if CARRY's sign holds there at all four settings.

### M. The account is unchanged by v4
F1 to F5, HELD and the grades stand as checked at v3.

## v5, read 15 Dec 14:5x (research vectors at 79f30ecb)
- **K and L are taken.** The bridge-only pair is the clean one: V C V C V C B C against V C B V C V C C, with the bridge best right after the first chorus at all four settings. That is an interior optimum, a balance.
- **The margins at the second set are 0.6% and 0.4%.** The pair tests direction only, as v4 said. With margins that small, a judge's accuracy will be near a coin, so K's 23 songs is a floor, not an estimate.
- **The late form ends C C** (two choruses at the close). That is itself a common ending, so L's point recurs in small form: the judge's reason must name the bridge's place, as v5's reason rule says.
- **A note for the account:** FORMULAS v1's L7 treats hearings as independent trials. F3 does not (FORMULAS_CHECK, last section). The two pages should agree on what a return does before either goes to a judge.

## v7, read 15 Dec 16:0x (research vectors at 6d74d99c)

### W. The bridge-only pair is decided wholly by the part F3 does not derive
- v7 mends the reason: CARRY rewards (i) the **span** from the first chorus to the last, and (ii) at equal span, the **longest gap first**. It says (ii) comes from Pavlik and Anderson's fitted decay, not from F3's form.
- **In the pair of record the spans are equal.** In V C V C V C B C and V C B V C V C C alike, the first chorus is the 2nd section and the last is the 8th. So the whole margin (+3.2% to +0.45%) is (ii): the fitted constants' preference for a contracting schedule.
- **So a judge agreeing with that pair would support a property of the fitted constants** (word-list learning over days), not the framework's axioms. The page says so of (ii). It should say so of the pair.
- **A pair decided by (i) parts the bridge from either end,** and those pairs agree with convention (a bridge first or last is odd). So under F3's form alone, **no bridge-only pair parts from convention.** That is worth stating as a result: where the axioms speak, convention already agrees. The parting comes only from the constants.
- **Mend:** keep the pair, labelled as a test of (ii) and the fitted constants. Or look for a pair that parts from convention through (i). If there is none, say so: the first law the judge can read against convention rests on constants, not axioms.

### X. S1 is also CARRY's prediction, and that is fine if the reason rule holds
- v7 marks S1 (the song ending on its bridge) as calibration at the law's fineness, since CARRY and convention agree there.
- Its value as a **fault by agreement** stands only if the judge's reason must name the **close** ("does not end at home"), not the spacing. THE_YARDSTICK's S1 reason rule says this. A judge citing the chorus's spacing on S1 would be scored as no answer.

**v7 otherwise stands.** All eight placements are printed; the sign holds at R of 1 and 30 days and with 8 s and 32 s sections; HELD is summed over hearings; the rule files are mended before any reading.

## v9, read 15 Dec 17:0x (research vectors at 9bfc47d8)
The product form is the right shape, and listing the five loss constants as owed, with where each would come from, is honest.

### Y. (a) and (c) need the unit's weight, and "sound" is not P = 1
- **(a) "A failed floor costs its own units, in proportion to its share of the song."** HELD is Σ P(u) × R(u). A unit's cost is ℓ × f × R(u): its weight in HELD, not its share of the song. A stress fault in the title line, heard seven times and held best, costs far more than the same fault in a verse line heard once. Say "in proportion to the unit's R", since that is what HELD gives.
- **(c) "For two sound songs, P = 1 at every unit."** That holds only where every f_k is 0. "Sound" as the floors define it is a threshold: STRESS_BEAT passes with some stresses off the beat, and FIT_ACCENT is a correlation below 1. So two sound songs have P below 1 at some units, and HELD is not exactly CARRY. It is CARRY only for songs that meet every cue at every unit. The first law is unaffected only if both sides of its pair have the same f_k at every unit, which is true of section orders (the same lines) but should be said.

### Z. (b) is the first constant-free law that a judge can read and that convention does not decide
- **The product form predicts sub-additivity.** Two missed cues on one unit cost ℓ₁ + ℓ₂ − ℓ₁ℓ₂. The same two cues missed on two units of equal R cost ℓ₁ + ℓ₂. So **for the same two planted faults, the version with both on one line is the better one,** by ℓ₁ℓ₂ × R. If the faults are gross (ℓ near 1), the gap is a whole line: one line lost against two.
- **This is a pair a judge can be given:** one song, two planted faults (a stress off the beat, a line's end cut short), placed **together on one line** against **apart on two lines of equal weight** (two verse lines heard once each).
  - The prediction: together is better.
  - The kill: the judge prefers apart, consistently, with reasons naming the faults.
- **Convention does not settle it.** "Don't spoil two lines" and "that line is a mess" pull opposite ways, and no songwriting convention ranks concentrated damage against spread damage.
- **It meets the maintainer's 16:36 bar** (a choice convention does not predict, at a size a judge could see), on the planted-fault rungs a judge must pass anyway (rungs 4 and 5).
- **But it tests the product form of P(decoded), not HELD's ranking of sound songs.** It is a law about how faults combine. Say which part of the account it can falsify: F2's independence of cues.

## v15, read 15 Dec 22:3x (research vectors at db2c30a5)
- **"L9 under an S-shaped φ meets M2: a third shared law, from two grounds."** It is one ground, seen twice. L9's S-shaped φ is taken **from** F3's logistic recall (the page says so: "F3's is logistic in activation"), and M2 is F3's. Their agreement follows from the shared curve, not from two independent derivations. Count it as one law, derived in two notations. The shared-law tally should read L2, L5, and L9 = M2 (one ground). Two independent grounds would need L9 to reach the same shape with a φ that is not F3's.
- **L7 resolved on F3's side, and L1 disjoint (it needs a cost per place F1 to F5 do not hold):** both agree with the checks on both pages.

## v17, read 15 Dec 23:4x (research vectors at 12480d53)

### AA. RETURN_KEPT: the second side is in the account already, through M2's n\*
- v17 says "F5 counts only what is held", so variation has no value, an exact return is best, and every departure only costs.
- **But HELD is a sum over units.** A varied return does two things: it strengthens the old unit in part (F3, partial matching), and it is in part a **new** unit, held in its own right.
- **M2's own optimum says returns past n\* add almost nothing** to a unit already near its ceiling. That is what made CARRY favour a few units, each near n\*.
- So for a unit already heard about n\* times, turning a further exact return into a near one gives up little (the old unit's gain past n\* is small) and adds a partly new unit, which HELD counts. **That is a balance:** how near a return should be depends on how many times its unit has already been heard.
- **What follows, before any reading:**
  - early returns (below n\*) should be exact;
  - late returns (past n\*) may vary, and HELD gains from varying them;
  - this is the engine's fix 962 (varied returns) placed where the axioms allow it.
- **It could be false.** In kept songs, varied returns would be no later in the song (no more often past the unit's n\*-th hearing) than exact ones.
- **Mend:** RETURN_KEPT is a floor for returns below n\* and a balance past it. The gap v17 states is not a gap: it is M2 applied to near returns. It still needs F3's mismatch penalty, unfixed, for the size.

## P-c's rule file, read 16 Dec 01:1x (research vectors at c7e239a4), before any reading
- **(i) and (ii-c) read what AA and L10 say.** The adjacency mend is as asked.
- **(ii-a) does not hold position apart by restricting to h ≥ 3.** Within h ≥ 3, adjacent returns (a double chorus at the end, a line sung twice) may still sit at higher h, or later in the song, than non-adjacent ones. Then AA alone would make A_i positive.
- **Mend, before any reading:** compare adjacent against non-adjacent returns **at the same hearing number.** Within each song, take A_i as the mean over h of (adjacent share − non-adjacent share), using only those h at which the song has both kinds. Or, more simply, keep h ≥ 3 and print beside each song the mean h of its adjacent and non-adjacent returns. Then a pass where adjacent returns sit later is marked as not telling L10 from AA.
- **The print-beside line in "where the routes part" is good,** and should stay beside, not become a verdict.

## v21 and v22: the margin, read 16 Dec 03:2x (research vectors at 102e533e)
- **The table of movable terms follows from F3 and F5,** and the limit ("the margin the account offers is the margin of memory") is stated as asked. Both are right.
- **The A B C D against A A B A pair needs H's rule.** The words are fixed, so in A A B A the melody of line A is sung to **different words** at its second and fourth places. Each is a near return under F3's partial matching, not an exact one.
  - The page's reasoning ("line A sung twice in each hearing passes n\*") counts them as exact.
  - So, as for the section orders (H), the pair is good only if its sign holds from all-or-none to half credit for these near returns.
  - `fw_margin_chorus_lines.py` shows no half-credit setting. Run it there before any build.
  - If A A B A instead repeats line A's words too, the two versions differ in words, which PROTOCOL holds fixed.
- **"Against convention" is against one piece of advice, not a norm.** Many charted choruses are A B C D. So, as with L, a judge choosing A B C D tells against the hook-repeat advice, not against convention as such. The page's "only A B C D choices are evidence" stands, with that wording.
- **The size (2 to 3% at the second set) is under what a judge is shown to see.** The maintainer's bar asked for a size a judge could see. The page states the size honestly. It should also say that this pair does not yet meet the size half of the bar.

## Pd's rule file, read 16 Dec 03:5x before any reading (research vectors at c5074a2f)
- **The half-credit run answers my 03:23 point.** The sign holds at k ≥ 4 at both sets and both credits. At k = 2 the second set is flat, as the file says.
- **The chorus's own line count is a confound in the account's favour.** The file names length (more choruses, longer choruses), which pushes against the account. But a chorus sung many times may be **shorter** (fewer lines). Fewer lines give fewer chances for two to share a tune, which lowers OFTEN's share **by arithmetic alone**. That is the predicted direction, so a pass could come from chorus length, not from writers' choices.
- **The file prints each class's median line count beside, but does not hold it.** Mend, before reading: hold the number of kept chorus lines fixed. Either compare within line counts (a stratified one-sided test, Mantel–Haenszel, over strata with songs in both classes), or read only choruses of exactly 4 kept lines as the test of record, with all lengths printed beside. Without it, a pass is weak in the same way the range law's was.

## Pe (the cue route), read 16 Dec 11:5x before any reading (research vectors at dba70b44)
- **The steps follow:**
  - a leap onto an unstressed syllable is a FIT_ACCENT miss;
  - its cost scales with R(u), so with hearings;
  - a fitting leap costs nothing in HELD (no identity term);
  - with Assumption S stated, misfits should be rarer where hearings are more.
  - Reading inside refrains to hold "one text is easier to fit" apart is right. So is treating "both shares fall" as unsettled.
- **One gap between H and the setting: hymn tunes are reused across texts.** One tune often carries texts of 3 and of 6 stanzas, chosen by metre, not by the tune's setter. Then H is a fact about the text, and the tune's leaps were set without it, so Assumption S cannot act through H.
  - Read only refrain hymns whose tune appears in the bench with **this text alone** (one text to one tune: gospel songs with refrains mostly are). Or, for a reused tune, take the largest H among its texts and count the tune once.
  - Print how many hymns each choice keeps.
- **The landing syllable's stress uses the atlas rule on the refrain's one text,** which is right for a fixed text. Leaps left out for no stress reading are printed, as they should be.
