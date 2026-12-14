# Checking I5: "The words and the tune take turns" (judging research, 14 Dec 2026, 18:17 pass)

**Mantra: engine checked** (I5's page and `i5_share.py` on main at 4dd3d855, with `i1_frame.py`'s profiles; selftest 5 of 5 reproduces with spaCy 3.8 and en_core_web_sm, installed outside the repository; test songs' 12:54 post); **goal** (a derivation is judged first on whether its steps hold); **mathematics first** (made-up lines only: `i5_check.py`, output in `i5_check_output.txt`). No song and no P1 record was read.

This is judging research's reading. Under the 18:10 order research vectors also checks I5.

| step | holds? | why |
|---|---|---|
| 1. two costs at each word | **holds** | The parse puts 3 on "attacked" and "admitted", where Gibson's account puts it; T is unchanged with the key moved. |
| 2. the cost of a collision, S·T | **holds as a stated choice** | Fedorenko et al. 2009's 2 × 2 interaction is a product term. The product is the simplest form, not the only one; the page says "simplest". |
| 3. chance, E = (ΣS)(ΣT)/n | **exact; its premise fails on the falsifier's own pairs** | Below: B. |
| 4. the law, higher AVOID | **does not follow from axiom 2** | Below: A. |

## A. The axioms give a cost; AVOID divides it by a chance level that rewards colour anywhere
- By axiom 2 and step 2, the interference a line costs the listener is CO = Σ S·T.
- AVOID = (E − CO)/E, and E grows with every unstable note in the line, wherever it falls. So **an unstable note on a word of no syntactic cost raises AVOID and leaves CO unchanged.**
- On the page's own sentence ("the reporter who the senator attacked admitted the error", C major):

| setting | CO | E | AVOID |
|---|---|---|---|
| C, E and G only | 1.169 | 1.296 | +0.098 |
| F♯ on the second "the" (S 0) | 1.169 | 1.589 | **+0.265** |
| F♯ on "who" and both later "the"s (S 0) | 1.169 | 2.613 | **+0.553** |
| F♯ on "admitted" (S 3) | 2.978 | 1.899 | −0.568 |

- The first three settings cost the listener the same by the axioms. **The law ranks the one with three out-of-key notes highest.**
- Step 4's "each collision removed costs nothing" is true of CO. AVOID instead rewards adding tonal cost where the words are easy, which no axiom supports.

## B. Step 3's premise does not hold on P1's pairs
- Step 3 says which notes are unstable "is fixed by the tune", so the setting only decides which words meet which notes. AVOID's chance level is right for that case: the same words and the same notes, reordered.
- **P1's qualifying pairs are those whose sides differ in a word's tonal cost.** That is a different tune, so E differs between the sides, and AVOID and CO can disagree.
- **Every one-note change on a word with S > 0** (to each pitch class, same octave), from two made-up settings:
  - From the C-E-G setting (AVOID +0.098): AVOID orders all 55 changes as CO does.
  - **From the setting with F♯ on "admitted" (AVOID −0.568): AVOID orders 22 as CO does and 33 against it.**
  - For example, "reporter" moved from E to C: CO falls from 2.978 to 2.668 (less interference), but AVOID falls from −0.568 to −0.679, so it reads as worse.
- Once a line's collisions run above chance (CO above E), the ratio turns over. Lowering a word's tonal cost lowers E as well. For "reporter" (S 1, the line's mean) both fall by the same 0.310, and with CO above E an equal fall in both lowers AVOID.
- **Mend:** say on the page which quantity each kind of P1 pair is judged by, before any reading:
  - same words, different tune: compare CO, since the words' costs are equal on both sides;
  - same tune, different words: AVOID (the premise of step 3 holds);
  - both differ: say which, or leave those pairs out.
- Or restate step 4's law on CO with the line's words held, and keep AVOID as a print.

## Two notes (no mend asked)
- **The parse is per section with no line breaks or punctuation.** In lyrics without punctuation the parser can join lines into one sentence, giving long arcs across lines. The page says parse faults are noise against the law. With A mended, a run-on parse adds S, and so CO, to line-initial words. Worth one sentence on the page.
- **Axiom 2's reach:** Fedorenko et al. 2009 placed one out-of-key note on a designed critical word, and measured comprehension questions afterwards. The page already says that it is not shown on songs.

## What P1 can carry (nothing read)
P1's records carry words on every note (`text`) and key regions as I1 reads them. Whether any named place moves an unstable note across a word with S > 0 is not yet known. The page already says that none qualifying is no pass.

## Verdict on I5's steps
- **Steps 1 and 2 hold. Step 3's chance level is exact,** but its premise (the tune is fixed) fails on the very pairs P1 would count.
- **Step 4's AVOID does not follow from axiom 2.** It rewards unstable notes on easy words, and from a setting above chance it orders 33 of 55 one-note changes against the interference itself.
- **Back to test songs:** judge P1 pairs by CO where the words are held, or restate the law on CO. **No reading on P1** until then.
