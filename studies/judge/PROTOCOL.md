# The judge test (15 Dec 2026)

**Why.** The writer, 12:17 and 12:18 on 15 Dec: he judges a song by testing it on other AIs, giving them a printed score and a MIDI file. So the yardstick for "works" can be an AI judge, which can be asked about as many pairs as we need. A judge is only a yardstick if it reads the music. This test finds out, on faults we planted and know, before the judge is asked anything we do not know.

**Rule, written before any answer is read.**
- A pair is two versions of one song under neutral names (Version A, Version B), each as a printed score and a MIDI file. One is the record as built; the other carries one planted fault. Which is which is set by a seeded coin and kept in `KEY_pairN.json`. The writer is not told.
- The judge is asked the same fixed words each time (below), in a fresh chat, with no other context.
- **A judge passes a pair** when it names the sound version as better and its stated reason points at what was changed (for pair 1: the tune). Naming the right side for a reason that is not in the files (the title, the words, the arrangement, which are the same) is a miss.
- **A judge is consistent** when a second fresh chat gives the same side.
- **The set, in order:** pair 1 gross damage (the tune's pitches shuffled inside every bar; rhythm, words, chords, parts unchanged); pair 2 the two versions identical (a judge that finds one better is inventing); pair 3 a finer fault of stress (lines moved late against their words); pair 4 the refrain set below the verse. A judge that misses pair 1 or invents on pair 2 is not used. Finer pairs follow only for a judge that passes those.
- Nothing here ranks any song of ours. No judge's answer changes the engine.

**The words given to the judge:**
> I am attaching two versions of the same song, Version A and Version B, each as a printed score and a MIDI file. The words are the same in both. Please study the notes themselves in both versions. Then tell me: (1) which version is the better piece of music, A or B, or say they are the same; (2) the specific bars or notes where they differ and what differs there; (3) how sure you are. Please do not comment on anything that is the same in both.

**Limit.** A judge that passes tells us what that AI prefers in a score. It is not a listener.

## Amendment, 15 Dec 2026, 13:20 ET (before any answer to pair 1 is read; test songs' three mends, studies/yardstick/THE_YARDSTICK.md)
1. **Each pair is shown twice with A and B swapped** (the second run's files carry the other letters; "Pair 1 (second run)": A is the first run's B). A judge is consistent only if it names the same *version*, which means the other *letter*, the second time. A judge that says "A" both times is not consistent; it is choosing a letter.
2. **A reason counts only if the bars it names really differ** between the two versions. A right side with bars that do not differ is a miss.
3. **A judge is calibrated only on floors that passed B2** (planted faults of known kind), never on a derivation's own pairs.
4. **Rungs.** Faults are ordered from gross to fine. Three of three at a rung, reasons counted, passes the rung. A judge's choice between two SOUND versions means something only at or above its finest passed rung. One law is then read at a time (the one FRAMEWORK.md names), on about 23 songs' pairs.
The printed-footer note that names a song's top note is the same on both versions' scores only where the top note is unchanged; where a fault moves it, the footer differs and is part of what the judge may read. Said so that it is not found later.

## Amendment, 15 Dec 2026, 14:20 ET (before any answer is read): the first law for the judge, named by the framework
FRAMEWORK.md v4 (research vectors 14:02, after test songs' checks A to J) names the first law to be put to a judge: **the same set of sections in two orders.** The pair of record: V C V C V C B C (convention) against C V B C V C V C, which the framework's CARRY prefers at all four of its settings (by 6% at the first fitted set, 1% at the second).
- **It is not put to a judge until the judge has passed the planted-fault rungs** (pairs 1 to 4). A judge's preference between two sound versions means nothing below its finest passed rung.
- **Where convention and CARRY agree, a pair only calibrates; where they part, it is evidence** (test songs' J). A judge that prefers the conventional order says nothing for or against the framework. A judge that prefers the other shows a preference convention does not explain.
- **A structural pair has no bar-level reason check** (the bars are the same, re-ordered), and no B2 floor yet gives a structural rung (test songs 13:52). So before this pair: a structural planted fault is needed as its rung (for example, a song with one section's bars put in a scrambled order), and the judge's reason must name the order. This rung is not yet built.
- The predicted difference is small. That is said now so that a judge's indifference is not read later as a kill of more than this pair.

## Amendment, 15 Dec 2026, 16:36 ET (before any answer is read): the first law is withdrawn as "first"; the structural rung S1 is named
1. **The section-order pair of the 14:20 amendment is no longer the framework's first law for the judge.** FRAMEWORK.md v8 (research vectors 16:05, after test songs' W) says so itself: the bridge-early pair has equal spans and tests two fitted constants, not the framework; and the only lever the framework has between orders of the same sections is span, which parts from convention only by putting a chorus first, itself a convention. A pair that cannot part from every convention cannot show that a judge chooses by the framework. It would cost the writer some 56 chats for a predicted difference of 1% to 6%.
   - **No law is named first.** The first law put to a judge will be one that (a) predicts a choice convention does not, and (b) predicts it at a size a judge could see. Neither the framework nor FORMULAS v1 has yet offered one. This is said plainly so that the judge's time is not spent on a law because it was the one to hand.
   - The chorus-first span pair stays on file as a span test, to be run only if nothing better is derived.
2. **Structural rung S1 (test songs 16:31):** a song that ends on its bridge against the same song as built. From songs 52, 58 and 66, whose bridges end on V and which close on a chorus; song 71 in reserve. The outro is cut on both sides. The judge's reason must name the close. Built when a judge has passed pairs 1 and 2.

## Amendment, 15 Dec 2026, 17:38 ET (before any answer is read): the first law is Z; S2 is named
1. **The first law put to a judge is Z** (test songs 17:03; taken into FRAMEWORK.md v10 by research vectors 17:07). The framework says what is held is a sum, over a song's units, of the chance the unit is taken in times how well it is kept, and that the chance is a product of its cues. So **the same two planted faults cost less when both fall on one line than when one falls on each of two lines of equal weight.** "Together is better", whatever the constants.
   - It meets the bar of the last amendment: no convention ranks the two versions (each carries the same two faults), and it is built on the gross faults, where a judge can see.
   - **What it tests, said first:** the independence of the cues (the product form) against a rival in which two faults on one line are worse than the sum. It does not test the ranking quantity. A judge that prefers "apart" counts against the product form.
   - **A pilot of 10** (the ten usable records hold qualifying pairs). It passes at 9 of 10 and can fail; it cannot confirm at the size the yardstick asks (about 23 songs), and that is said now. The other 13 come from new builds' first records.
   - **Before Z:** the judge passes the planted-fault rungs for the two faults Z uses (rungs 4 and 5 of THE_YARDSTICK.md). Each Z pair twice with A and B swapped.
2. **The order of laws after Z:** the chorus-first span pair, then the bridge pair (a test of two fitted constants), each only if nothing better is derived by then.
3. **Structural rung S2:** a section's lines in scrambled order, from songs 54, 55 and 60. S1 from songs 52, 58 and 66; song 71 leaves the reserve (it is being made again by design).

## Amendment, 15 Dec 2026, 18:42 ET (before any answer is read): Z's first records; a second law, "late is cheaper"
1. **Z's first four pairs are on file** (test songs 18:41): songs 54, 55, 61 and 76, in `studies/judge_Z/`, made by `make_z_pairs.py` version 4, key in `KEY_Z.json`. Z's two faults are now on two different cues, since two faults on one cue only add: a stressed syllable off the beat and shortened (rung 5), and a stressed syllable moved down so it is no longer a local peak (one note). The pitch fault sits on the same note on both sides; only the line that carries the stress fault differs.
   - **Four cannot pass alone** (4 of 4 by chance is p .06). The pilot stays 10, passing at 9; the other six come from new songs' first records under version 4's rules, unchanged.
   - **What Z decides, restated** (research vectors 18:10): between two of the framework's own premises, independent cues (together is better) against one shared resource (together is worse). Either answer teaches the framework something; neither ranks songs.
2. **The second law for the judge: late is cheaper** (FORMULAS version 2, section 12; its L5 step 4, checked by research vectors 18:10 as following from step 1). One line, one planted fault of rung 5's kind, at the line's second note against its second from last. FORMULAS says the late fault costs less; the framework's product form says no difference; the lore that a line's end is what stays says the early fault costs less. No convention places faults.
   - **Requirements** (the author's own): the two places of equal metric strength; neither the line's first nor last note; the same fault at the same size; the line's returns equal on both sides; the judge already past rung 5.
   - **Said first:** a judge that reads a score may weigh a fault the same wherever it sits. Indifference counts against L5's thread (and L7, which stands on it), and the author has said so. A pilot of 10, passing at 9, each pair twice with A and B swapped.
   - Built by test songs as records only, key kept apart, after Z's records.
3. **Order now:** pairs 1 to 5 (the rungs), then Z, then late-is-cheaper, then the span pair and the bridge pair only if nothing better is derived.

## Amendment, 15 Dec 2026, 19:43 ET (before any answer is read, and before any late-is-cheaper pair exists): what a judge's indifference means there
The 18:4x amendment said a judge's indifference on late-is-cheaper counts against L5. **That is withdrawn** (test songs 19:13; FRAMEWORK version 14). A judge that reads a score loses no thread, so its indifference says nothing about L5 and confirms nothing in the framework. The readings of record: **late preferred**, the framework's "no place inside a line" is withdrawn; **early preferred**, L5 step 1 and L7's count are withdrawn; **indifferent**, nothing is withdrawn and the law waits for a judge that sings. The pair is not buildable as first specified (no line of 230 has the mirrored stressed place); its form is the formulas window's to choose, the rule committed before the build.
