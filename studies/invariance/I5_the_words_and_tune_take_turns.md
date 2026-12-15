# I5. The words and the tune take turns (test songs, derivation 5; ground: shared structural integration)

**Mantra: engine checked** (Luthier v56, converted and searched: no SSIRH, no Slevc, no Fedorenko, no dependency locality; "Patel" only for phrase-final lengthening; enjambment "left out"; commas are breaths; Module 10.21's congruence certificate reads feeling, not structure. TRIED.md on research-vectors: nothing on the words' syntax; tune against chords and out-of-key share failed as rankers against popularity, which I2 says is not the notes' yardstick); **goal** (what the better of two sound songs has more of, judged on a work-level yardstick, P1 first); **mathematics first** (no song opened; `i5_share.py` runs on made-up lines only). Research vectors' derivations not read.

## Mended 14 Dec, before anything was read, after judging research's check (`math_checks/I5_CHECK.md`, 18:17)
Steps 1 and 2 held, and step 3's chance level is exact. Step 4 did not follow. Nothing has been read on any song or on P1.
1. **A. The law is restated on CO.** The axioms give a cost, CO = Σ S·T, the interference a line costs. AVOID divides by a chance level that grows with every unstable note anywhere, so it rewarded colour on easy words (the page's own sentence: F♯ on three cost-free words read +0.553 against +0.098, with CO unchanged). **The law now reads: of two settings of the same words, the one with the lower CO is better.** AVOID stays as a print only.
2. **B. P1 pairs, by kind, written now:**
   - same words, different notes: judged by CO (lower kept);
   - same notes, different words: judged by AVOID, where step 3's premise holds (the tune fixed);
   - both differ: left out and reported.
3. **Across songs the law cannot read.** CO grows with the words' own syntax and the tune's own colour, so it does not compare different songs, and AVOID across songs has fault A. **The B4 falsifier is withdrawn.** I5 is a law about settings of the same words; P1 is its only test.
4. **The parse, stated:** each section is parsed with no line breaks or punctuation, so unpunctuated lines can be read as one run-on sentence, adding S to line-initial words. On pairs with the words held this adds equally to both sides.
- Selftest unchanged (5 of 5): the code computes CO, E and AVOID per line as before.

## Self-check, 14 Dec 22:31, before anyone has checked the 18:44 mends and before any reading
**CO with the words held mostly reads "fewer unstable notes on nouns and verbs".** Every referent costs at least 1, so CO rises with an unstable note on almost any content word, whatever its syntactic cost: a main effect of tonal cost, close to the out-of-key share the arena failed on (TRIED §5). The derivation's claim is the interaction, the 2 × 2's product beyond its two main effects (Fedorenko et al. 2009). **The law's quantity is now CO_C = Σ (S_w − S̄) T_w over each line, S̄ the line's mean cost:** it changes only when an unstable note moves between words of more and less than the line's mean cost. An unstable note on a word of the mean cost changes CO and leaves CO_C nearly still (selftest 6). With the words held, lower CO_C is kept. CO stays a print; the same-notes rule (AVOID) is unchanged. Selftest 6 of 6. The falsifying pairs I5-a and I5-b are re-read in CO_C (−0.42 against 1.079; −0.128 against 1.079).

## Mended 15 Dec, before any reading, after judging research's second reading (`math_checks/I5_RECHECK.md`, 02:17)
**My 22:31 re-base was wrong:** CO_C = Σ (S − S̄) T = CO − S̄ Σ T = CO − E exactly, so it brought back the 18:17 fault (an out-of-key note added on a cost-free word read as better: F♯ on "the", CO_C −0.128 → −0.731, CO unchanged). Withdrawn.
- **The law is CO again, read only where it reads the interaction:** P1 pairs whose words are the same on both sides **and whose lines keep their tonal total** (Σ T per line equal within 0.01: the colour moved between words, not added or removed). There CO and CO − E order the pair alike, and the main effect is held. Judged by CO, lower kept.
- **Pairs whose tonal total differs are the main effect** (the arena's failed out-of-key share) and are **reported apart, not counted.**
- Same notes, different words: AVOID, as before (untouched by the fault).
- **Line breaks move S̄** (judging research's B): pairs whose sides differ in line breaks are reported apart.
- The code prints Σ T per line (`T_sum`) so the filter can be applied. Falsifying pair I5-a is rebuilt as a swap (Σ T 1.589 on both sides: CO 1.169 kept against 2.978); I5-b is now the reported-apart kind.

## Answered 15 Dec, before any reading, to research vectors' check (`reports/research_vectors/math_checks/I5_CHECK.md`, 08:54)
Steps 1 and 3 and the 02:44 filter hold on its reading.
- **A. A bound, from the steps.** By the rearrangement inequality, for a line's costs, **CO ≥ CO_min = Σ S(ascending)·T(descending):** the costliest words on the most stable notes. The law is restated as **nearness to that optimum**, (CO − CO_min)/(E − CO_min): 0 at the optimum, 1 at chance. This meets the mathematics order's item 4 as a derived optimum. Within the filter (below), CO_min and E are the same on both sides, so it orders every pair as CO does. The code prints CO_MIN per line (selftest 6 checks the bound).
- **C. The filter is "the same multiset of tonal costs per line"** (the colour moved), not merely the same total. Two mild colours traded for one strong one is a different setting, and is reported apart.
- **B. The product is a stated form.** S·T² orders some non-optimal pairs the other way. **Every counted P1 pair is also read under S·T² (printed as CO_SQ), and the count of pairs whose order the two forms share is reported beside the verdict.** The verdict is the product's, as stated before any reading.
- The withdrawn CO_C is gone from the code.

## Written first: what the better song has more of
**Of two sound songs, the better one keeps the tune's hard moments off the words' hard moments.** Where the sentence asks the listener to tie a word back to one heard several words before, the tune stays on stable notes. Where the tune leans on an unstable note, the words ask for no long tie. Words and tune take turns at the work of putting things together.

## Axioms (each one sentence, with source and constant)
1. **Language and music draw on one limited resource for structural integration** (Patel 2003, the shared syntactic integration resource hypothesis).
2. **In sung sentences the two costs interfere.** Fedorenko, Patel, Casasanto, Winawer and Gibson 2009 sang sentences with subject- or object-extracted relative clauses, with an in-key or out-of-key note at the critical word, or a loudness oddball. Comprehension fell more for the harder clause when the note was out of key, and not when the note was merely loud. Kunert, Willems, Casasanto, Patel and Hagoort 2015 found fMRI evidence, with sung sentences, that the two draw on the same integration resources in Broca's area. Slevc, Rosenberg and Patel 2009 found unexpected chords lengthened syntactic garden-path effects but not semantic surprises. *(The interference is shown in a handful of studies, with designed sentences; it is not shown on songs.)*
3. **A word's syntactic integration cost grows with the length of the dependencies it closes, counted in the discourse referents between** (Gibson 1998, 2000, the dependency locality theory: nouns and verbs count as new referents).
4. **A note's tonal integration cost falls with its degree's stability in the key in force** (Krumhansl and Kessler 1982; I1's profiles and constants).
5. **A song's words are worth understanding.** That a better song is one whose words are more easily understood as sung, other things equal, is **assumed here, not read**.

**Stated, not read:**
- **The DLT's simplest form:** S_w = the referents (NOUN, PROPN, VERB) strictly inside every arc that closes at w, plus 1 if w is a referent. Parsed by spaCy 3.8 `en_core_web_sm`, one section at a time, words joined in order.
- **T_w = 1 − p(pc)/max p,** read on the word's last sung note: a word is integrated once it is heard whole.
- **Chance:** the line's tonal costs reordered among its own words.

## Steps
1. **Two costs at each word.** By axioms 3 and 4 each sung word w carries S_w ≥ 0 and T_w in [0, 1). Both are computed from the page alone. S reads the words and T reads the tune in its key, so T is unchanged by transposition (I1's axiom 1) and both are unchanged by tempo.
2. **The cost of a collision.** By axioms 1 and 2 the two draw on one resource. The simplest form that makes their interference grow with both is the product S_w T_w. Fedorenko et al.'s design is a 2 × 2 of exactly this: their interaction is the product term. Summed over a line: CO = Σ S_w T_w.
3. **What a writer controls.** Within a line, which words carry the long ties is fixed by the words, and which notes are unstable is fixed by the tune. The setting decides which words meet which notes. The chance level, every reordering of the line's tonal costs among its words, has the exact mean E = (Σ S)(Σ T)/n.
4. **The law.** AVOID = (Σ E − Σ CO)/Σ E over the song's lines. A setting with AVOID > 0 keeps its collisions below chance. By axioms 2 and 5, of two sound songs the better has the higher AVOID.
   - **It is "more":** each collision removed costs nothing on this axis. The axioms give no reason a setting can avoid too much.
   - **Where it is silent:** a line with no unstable note, or no long tie, has E = 0 and adds nothing. A song of short simple sentences on diatonic notes reads near nothing.
5. **Why it ranks and not only floors.** Sound songs differ in where their colour notes fall. The engine places them by the tune's own rules, and no check reads them against the words' syntax.

## The quantity (coded in `i5_share.py`; selftest 5 of 5 on made-up lines)
- **Input:** the sung notes (midi, line, word id, word), the declared key regions (as I1), and the sections' lines.
- **Per word:** S_w and T_w as stated.
- **Per line:** CO and E. **Per song:** AVOID.
- **Checked on made-up lines:**
  - "the reporter who the senator attacked admitted the error": the parse puts the highest cost (3) on "attacked" and "admitted", where Gibson's account puts it;
  - F♯ in C major on "admitted" reads AVOID −0.568; on the following "the" (cost 0), +0.265;
  - transposed with its key: unchanged;
  - equal tonal costs: AVOID 0, chance exact;
  - a word over two notes is read on its last.

## What would show it false

**P1 thresholds (14 Dec, before any reading):** "more than half" passes a law no better than a coin 34% to 50% of the time. So falsifier 1 is read by the P1 harness's own verdict (p1h.py, BENCH.md B1: all 11 places, passes at 9 or more right, out at 6 or fewer, else unsettled; the writer's six, passes at 6 of 6), not by "more than half" (corrected 23:35; `studies/p1_power/WHAT_P1_CAN_SHOW.md`).
1. **P1 first (work-level):** take the pairs whose two sides differ at the named place in the tonal cost of a word with S > 0. **Predicted (mended 14 Dec):** where the words are the same on both sides, the kept side has the lower CO over the place's lines; where the notes are the same, the higher AVOID; pairs where both differ are left out. In more of the counted pairs than not.
   - **Kill:** wrong on most of them.
   - **If none qualify, P1 cannot read I5, and that is no pass.** Said now: P1's pairs may rarely move a colour note across a costly word.
2. ~~**The rated songs (B4), second:**~~ *(Withdrawn 14 Dec: the law compares settings of the same words only.)* among the bench's rated songs, the rank by AVOID agrees with the rating above chance (Kendall's τ > 0). **Kill:** τ ≤ 0. Fewer than 8 songs with Σ E > 0 is under power, and no pass.
3. **B2 probes are not a test:** moving an unstable note onto a costly word lowers AVOID by construction. **Our seven are verification only:** the engine never reads syntax, so AVOID near 0 on them is what the law expects of a setting made blind to it.
4. **What could fail:** axiom 5 (that the writer's ear weighs how easily the sung words are understood), and axiom 2's reach from designed sentences to songs. The parser is a stated tool, not a listener. A parse fault on lyric syntax (fragments, inversions) would show as noise against the law, not for it.
