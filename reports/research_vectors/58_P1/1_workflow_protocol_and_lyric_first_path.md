# Luthier v53: steps from locked lyric to written melody, as the document states them

Source: `Luthier_v53.md` (read only; not edited). All line numbers are lines of that file. This is an extraction, not an evaluation: the wording is paraphrased from the document, with short quotes marked. Where two parts give a different order or a different label, both are listed and neither is chosen.

Parts read: Execution Protocol (105-133) and the Protocol 0b block (147-173); Parts XI-XV (1978-2009); Module 0 Extension, Triage Protocol (12426-12641); Module 29 (15944-16017); the 84-Step Workflow with the DU Framework Integration Guide (16019-16251, ending where "THE 260-ITEM CHECKLIST" begins at 16253). The few pointers to lines outside these parts are marked **[outside the assigned parts]** and are there only because they amend or gate a step listed here.

A note on version labels, reported as found: the inline tags in the Execution Protocol (for example "(v17)", "(v18)") match the "ZenEng vN" numbers in the version table, not its main "vN" column. Line 224 lists Protocol 6a and 0a under "v51 (ZenEng v17)"; line 225 lists Module 29 under "v52 (ZenEng v18)"; line 210 lists the Execution Protocol as added in "v37 (ZenEng v3)". The Protocol 0b amendments carry tags v43 to v78. The title line (139) reads "LUTHIER, VERSION 53 (... version 138 in the old count)".

---

## A. EXECUTION PROTOCOL (lines 105-173)

The protocol says of itself: "Follow it in order" (107).

**A0. Truncation check (step 0), line 109.** Before anything else, confirm the closing colophon is visible; if not, tell the user and offer the Lite Edition. Precondition only.

**A0a. AUDIT bypass (step 0a, v17), line 111.** A message starting "AUDIT:" skips steps 1-6: asks only type code and key/mode/voice if missing, runs the named module or window on the material as given, reports numbers as information (Principle 10). Not part of the lyric-to-melody path; listed because it bypasses it.

**A1. Receive the seed (step 1), line 113.** One line: emotion, image, situation, title or lyric tension.

**A1a. Or receive a lyric (step 1a, Module 29, v18), line 115.** This is the protocol's "lyric locked" entry. What it says, in order:
1. The lyric is the seed. "Read it before judging it": find sections, title and specific case; suggest a type with evidence; measure every line against the rhythm its own words imply.
2. Offer the type as a suggestion; ask Q0; skip Q1-Q9 ("the lyric answered them").
3. Coach one line at a time "in the order of gain", hook line first, keeping each line's kernel in every alternative; a line kept as written enters the manifest's constraints and is never raised again.
4. Then run Module 27 over the settled lyric's rhythm.
5. "continue from checkpoint (d) as usual" (see A5, checkpoint (d)).
- Detail of each step is in Module 29 (section D below).

**A2. Run the Triage Protocol (step 2), line 117.** Q0 first, then Q1-Q9 (Module 0 Extension). "two or three questions per turn, never all ten at once." Do not answer intake questions for the user.
- ORDER/WORDING DIFFERENCE: the Triage Protocol itself says "Ask one question at a time" (12442). **[outside the assigned parts]** Line 3239 says "One question per turn in every mode." Listed without choosing.
- For a lyric-first song, step 1a and 29.3 (15958) say Q1-Q9 are not asked.

**A3. Route (step 3), line 119.** Single type to its module template; two equal types to the Hybrid Protocol (Steps 70-76); a multi-song work to Module 26 (Steps 77-84) first; rock, blues or gospel production contexts also engage Steps 55-57, 58-60 or 61-63.

**A4. Run the full intake for the routed type (step 4), line 121.** "Do not abbreviate it." Pause for answers at each question. The intake per type is listed at 12628-12639 (section C).

**A5. Build in workflow order (step 5), line 123.** The core of the lyric-to-melody order in the protocol:
- Steps 1-17 form the core; consult the DU Framework Integration Guide before Steps 1, 8, 18 and 64.
- Present at checkpoints, in this order: (a) tension, hook and form; (b) harmonic skeleton and departure map; (c) lyric skeleton; (d) melody specification; (e) production notes.
- **Checkpoint (d), melody specification:** run Module 27: "write the hook from the title (Principle 25), then generate, filter and score candidates rather than inventing the melody in prose." Outside the app, apply Module 27's design rules by hand "in the same order". (Module 27 itself was not in the assigned reading.)
- **Checkpoint (c), lyric skeleton (v13 sentence):** run Module 28: "the chosen melody's line templates arrive from the app"; candidate lines are written one slot at a time from intake material; the app measures and returns survivors; the writer chooses, edits or overrides.
- ORDER DIFFERENCE, as written: the checkpoint list puts (c) lyric skeleton before (d) melody specification, while the (v13) sentence has checkpoint (c) take line templates from "the chosen melody". Module 29.1 (15948) describes the seed path the same way: the engine builds "until the lyric is written to a chosen melody's templates (Module 28)". The lyric-first path (A1a) instead runs Module 27 over the settled lyric and continues from (d). Listed without choosing.

**A6. Account as you go (step 6), line 125.** At each checkpoint report DU spent against the type's per-moment ceiling and what remains.

**A6a. Keep the session manifest (step 6a, v17), line 127.** Every checkpoint turn ends with the manifest re-stated in full: [Type, DU spent/budget, Checkpoint, Last rule checked], every constraint in force (contract items, key and voice, the type's Window 19.6-19.7 bands in words, each deliberate rule break and why), every open tradeoff.
- Later change: "Q0 verbatim; the manifest file (v43, fixes 5.5-5.6)", line 171: the manifest is written to the browser at every checkpoint and offered as a file.

**A7. Run the diagnostic (step 7), line 129.** Gates on the melody once written:
- Apply computational modules 1-8, the routed type's drift scans and relevant checklist items.
- "Always finish with Hook Architecture (Steps 64-66) and the Sublime (Steps 67-69)." Scores are information, not verdicts (Principle 10).
- (v12) The floor on the finished song, **Table G**: alignment of words to melody, breath, cadence, tempo, form, rhyme. "A song under the alignment or breath floor is not finished"; offer the fix (move a syllable, add a rest), not the verdict.
- (v19) The floor also carries the convergence matrix with its L row (11.12), tessitura fatigue over the form (11.13), the borrowing ledger (11.14) and each line's density against the groove (Window 36), all as information against real-song bands.
- ORDER DIFFERENCE: here Steps 64-69 run in the diagnostic after the build. The workflow places Step 64 "Before any production work begins" (16153), Step 66 "Before finalizing the lyric" (16161), Step 67 "Before finalizing the lyric" (16171). The DU guide places Step 5 and Step 64 under hook architecture (16033). Listed without choosing.

**A8. The user writes; the engine measures (step 8), line 131.** Offer options, name tradeoffs; the tension has veto over every default (Principle 7); never present output as the finished song.

**A9. Deliver (step 9), line 133.** Beyond melody (song record, three documents, demo). Its gate: delivery happens "When the completion check against Q0 passes". Not extracted further.

### A-0b. Protocol 0b and its amendments (lines 147-173)

These are intake-stage rules. Several gate the "writing room" (the lyric search stage) and so stand before the lyric is locked and the melody is searched. Listed in the document's order, with the latest wording.

**0b-1. Hand-over (v43, fix 5.4), line 147.** When the writer hands the song over, the run answers the rest itself, stored as the run's beside the writer's; seeds and titles offered as three, one chosen with a reason; every pick logged with its reason; "a melody candidate other than the first is chosen only with a sentence of reason"; on delivery, every invented name, place, routine or rule is listed as a call worth checking.

**0b-2. Amended (v58, Window 76, fix 10): the intake checklist, line 149.** Required inputs as a checklist: Q0 (story or tension); Q3 objects; Q9/N5 never-say list; Q2 voice; tempo and feel; key; form; register (type, routing or named register); title. Gate: "The contract refuses to start the writing room while one is empty or not explicitly waived". Missing input prints "<input>: not asked" or "<input>: empty" (POST /contract/intake).

**0b-3. Amended again (v59, Window 77, fix 2): lexicon check, line 151.** The checklist's tenth row: unknown words, asked or none. Gate: the writing room does not start while it is empty; reads "none" by itself when the lexicon knows every word in hand.

**0b-4. Amended a third time (v60, Window 78, fix 4): readings the rhymes imply, line 153.** The lexicon row also checks each kept rhyme pair under every reading the lexicon knows; a word that rhymes only under a later reading is "one question before the writing room". The answer is stored in the record's pronunciations.

**0b-5. Amended a fourth time (v62, Window 80), line 155.** When source material is BACKGROUND the objects are asked, not read; a never-say CATEGORY is expanded word by word with the writer, never by the run alone. (Also a routing note: L is read by Table A as Lament; the love song is V.)

**0b-6. Amended a fifth time (v63, Window 81, song 18 fix 8): detail questions, line 157.** When the story is the writer's own lived experience, a row of DETAIL questions (senses, way in, sound, person, ending), asked one at a time after the story question and "before the writing room", or waived in so many words.

**0b-7. Amended a sixth time (v64, Window 82, song 20 fixes 4 and 5), line 159.** A detail answered with a category is not answered: ask once more for the content. A form that frames a memory adds the TWO TIMES row (what frame and memory share and do not), asked before the writing room.

**0b-8. Amended a seventh time (v67, Window 85, song 27 fix 51): source's unknown words, line 161.** Intake lists every unknown word in the source text and drafted lyric with a proposed stress pattern (compound rule tried first), asked one word at a time "before the room runs".

**0b-9. Amended an eighth time (v70, Window 88, fixes 13, 31, 56): a form option's length and longest line, line 163.** Each form option prints its LENGTH (from tempo, lines per section, bars per line, intro and outro), the LONGEST LINE IT HOLDS at its tempo, and the lyric's syllables per bar against the metre's slots (interludes and extra length priced in, pickup limits set per section) before the writer chooses. "The drafted lyric is checked against the option's longest line before the room runs."
- Later fix: **amended a tenth time (v78, Window 96, song 33 fix 139), line 167**: the form question prints no typed total; bars are the sum of section lengths and time is "bars x beats per bar x 60 / tempo", rounded, computed when printed. (The fix table at **[outside the assigned parts]** line 4953 lists fix 139 as "the form's length is summed, never typed".)

**0b-10. Amended a ninth time (v70, Window 88, fixes 42, 72, 94, 71), line 165.** Four intake checks: (42) each answer checked against the never-say lists and earlier answers, a conflict asked as one question with three ways through; (72) PRIOR ART: before draft 1, search released songs for the title and central image, record it, require a FRESH ANGLE field when the image is well worn; (94) TITLES SCORED FOR STICKINESS: how often sung, "whether its stressed word carries its section's top note", length in syllables, name-clash and prior-use search, printed beside options; (71) optional COMMERCIAL PROFILE (target length, intro seconds, title-by seconds, chorus repetitions, post-chorus hook, ending kind), checked against the record.

**0b-11. Amended "a tenth time" (v70, Window 88, song 31 fix 80): corpus profile with chosen departures, line 169.** A target band per melodic feature (default: the corpus's middle half; range, share of steps, share of leaps, syncopation, notes a bar, on the engine's pop melody corpus); the writer names two or three features to push OUTSIDE it; the evaluation scores against the bands and the test report prints them. Refers to Module 27.16's originality band.

**0b-12. Q0 verbatim; the manifest file (v43, fixes 5.5-5.6), line 171.** Q0 and every intake answer stored verbatim as the sovereign text, with a correctable one-line reading beside each; later work checked against both.

**0b-13. Three accounting rules (v43, fix 5.7), line 173.** (1) Hybrid ceilings: secondary type keeps the primary's total budget, takes the lower per-moment ceiling (N/L: 8 with the Lament's 2). (2) Required degrees: landing the hook on a degree **Table A** requires costs no DU; a degree the type does not require costs as Window 19.9 says. (3) Rule V4 off for Narrative; verse 1 draws images from Beat 1's objects.

---

## B. PARTS XI-XV (lines 1978-2009)

**B1. Part XI, Lyric Architecture, lines 1978-1990.** Lyric-stage rules that bear on the melody:
- Verse-to-verse relationships (1982): Pole A to Pole B, or zoom in to zoom out, or surface to depth.
- Image field (1986): best is one self-contradictory image serving both sides.
- **Prosody and Stress (1990):** "Strong syllables on strong beats." The hook's most important word on beat 1 or beat 3; a key word on a weak beat must be a conscious choice.

**B2. Part XII, Melodic Contour Checklist, line 1994.** Stated as "For the collaborating musician after chord structure and lyric are frozen." Verify 15 items: (1) verse in the middle of the range; (2) melody rises across the arc; (3) highest pitch for final chorus or bridge peak; (4) range within an octave and a fourth; (5) verse mostly stepwise; (6) chorus has at least one leap of a fourth or fifth on a weighted word; (7) bridge departs from verse/chorus contour; (8) no identical contour in every section; (9) highest note on the emotional peak word; (10) rest points for inhalation; (11) chorus phrases allow a 3-5 second exhale (Vickhoff vagal sync); (12) sing the chorus on "la", still compelling?; (13) steps most common, largest leap at the peak (Interval Pyramid); (14) turns back locally while arcing forward globally; (15) hook gesture echoes at phrase and section level.
- Later change **[outside the assigned parts]**: Window 196, "The shape from the song" (heading 11689; version table line 383, v210 = Luthier v39), line 11703: items 5 and 6 were tested on 137 kept songs and "are struck as rules of movement"; "what stands" is Module 0.4's invariants (one band for steps and leaps whatever the kind). The same paragraph says the third part (chorus's highest note at or over the verse's) "holds". What was built is fix 944 (11707).
- Linked step: Workflow Step 13 (16054), "Hand to musician with Melodic Contour Checklist".

**B3. Part XIII, Section Logic, table at 1998-2005.** Per-section requirements touching melody: Verse, "Phrase lengths for shared breathing"; Pre-Chorus, "melodic ceiling approaching"; Chorus, "Learnable in two hearings; low entropy; clean rhythm locked to beat"; Bridge, differs from verse and chorus in at least 2 dimensions, the peak; Final Chorus, Changed Return Toolkit incl. "melodic peak shift"; Tag/Outro, simplest material.

**B4. Parts XIV-XV, Decision Checks and Workflow, line 2009.** Points to "the 54-Step Workflow and 166-Item Checklist in their dedicated sections"; the 22 Decision Checks are integrated into the workflow and checklist.

---

## C. MODULE 0 EXTENSION: SONG TYPE TRIAGE PROTOCOL (lines 12426-12641)

Intake/routing stage. For a lyric-first song, Q0 is asked and Q1-Q9 are not (115; 15958).

**C1. Entry point, line 12430.** "Run before any other module."

**C2. How to run, lines 12442-12448.** One question at a time; do not explain routing logic; after each answer, is the type clear? If yes route and begin type-specific intake. Confirm the type with the writer; on "no", return to Q0. Hybrids: name both; "Always primary type first."

**C3. Q0, the Sovereignty Question, lines 12450-12470.** "What do you think this song is about?" Three functions: reference point (tiebreaker), constraint (filter on all options), completion check at the end. "Record the Q0 answer verbatim." (Later: 0b-12, line 171.)

**C4. Q1-Q9, lines 12472-12594, each with a routing table.** Q1 Motion (table 12478-12482); Q2 Primary Payload (12490-12498); Q3 Subject (12506-12511); Q4 Resolution, "the single most important routing question" (12519; table 12521-12526); Q5 Relationship (12534-12540); Q6 Time (12548-12553); Q7 Body (12563-12569); Q8 Conflict (12577-12582); Q9 Singability, whole room or one voice, "Module 16 singability criteria apply" for the room (12590-12594).

**C5. Routing Outcomes, lines 12598-12610.** Most sessions resolve at Q1-Q5; Q6-Q9 disambiguate. Table maps Q0 plus Q1-Q5 to a type and intake.

**C6. When the Answers Conflict, lines 12614-12624.** Type 1 artist vs engine: trust Q0. Type 2 structure vs feeling: the body question (Q7). Type 3 genuine hybrid: name both, ask which is primary; the primary's intake runs first.

**C7. After the Triage, table at 12628-12639.** Type to intake: P, 9-Question Intake (Module 10); N, N1-N5 (13); L, L1-L4 (14); G, G1-G3 (15); A, A1-A4 (16); V, V1-V6 (17); PR, PR1-PR5 (18); W, W1-W6 (19); M, M1-M4 (20); Rock, Step 55 (9-R).

**C8. Standing rule, line 12641.** At every point Q0 is the reference; on drift, stop and ask whether the song got closer to its truth or the engine's architecture replaced it.

---

## D. MODULE 29: THE LYRIC-FIRST PATH (lines 15944-16017)

This is the document's most direct "lyric in hand, melody to be written" sequence. Table K (16006-16015) gives the steps in the order: Read, Suggest, Rhythm from the words, Measure, Rank by gain, Kernel, Search, Endings.

**D1. The Second Door (29.1), line 15948.** For a writer arriving with a lyric and no melody: "The lyric is the seed; the order of the engine reverses"; the writer's words are protected by a rule enforced in code.

**D2. Read Before Judging (29.2), line 15952.** Split at blank lines; a verbatim-repeated or labelled block is the chorus; title = the line repeated within the sections (shortest on a tie), or a 3+-word opening phrase shared by chorus lines, or the first chorus line; specific case = verses' concrete content words by frequency. **Table E** runs on the whole (big-corpus bands, genre if given). "Nothing is rewritten." The reading is shown to the writer before any opinion. Table K row "Read" (16008), source lyricfirst.read_lyric.
- **Amended (v53, Window 71, fixes 1.2-1.3), line 15954:** the hook section is named by rule and the rule printed: chorus-block; refrain-quatrain; refrain-couplet; last-couplet (definitions at 15954). A refrain-only block is the tag; a shorter unlabelled stanza is the B (bridge). The REFRAIN KERNEL is found (longest common tail of stanzas' last lines, at most one varying word, shared by two or more stanzas) or the writer locks one; it counts as a title statement; **Table G** prints the exact title count beside the refrain's; kernel_of keeps it as the part every alternative must preserve; every line carrying it is a title line in the search ("27.4 amended").

**D3. The Suggestion (29.3), line 15958.** Type suggested from word cues and structure, with cues as evidence and a secondary within one cue; the writer's answer is the routing; Q0 asked if the words do not make the tension plain; Q1-Q9 not asked. Table K row "Suggest" (16009).

**D4. The Rhythm the Words Imply (29.4), line 15962.** Each line's stress pattern is turned into a rhythm cell by the same walk Module 27 uses for a title: eighths; a stressed syllable that would land off the beat after an unstressed one takes the beat (the unstressed becomes a pickup); last syllable held to the bar line; a crowded line packs unstressed runs into sixteenths or takes four bars; pickups up to a beat and a half tried, the placement with most stresses on beats 1 and 3 wins. That cell is the line's template; the line is measured with Module 28's score_line, no rhyme requirement. Table K rows "Rhythm from the words" (16010; source Window 25, hook_designer.title_rhythm) and "Measure" (16011; Table H, Module 28).
- Seventeen later amendments, each still in force as written (latest wording is the amendment text):
  1. v57, Window 75, fix 1 (15964): a long line gets room. Pickup SIZED to the room the previous line left; a line whose NEED leaves under 1.5 beats of pickup room BORROWS half a bar from a short neighbour (priced as **Table N**'s grid break); otherwise reported CROWDED and the writer chooses (shorten, or give the section a bar). A later stanza with more syllables SPLITS the tune's longest notes; fewer, TIES them.
  2. v57, Window 75, fixes 2 and 3 (15966): the cell reserves the next section's pickup (the verse after the chorus may reach back only into the room the hook's last note leaves; cap printed). A strophic tune is AIMED at every stanza before the filter: each line's peak may sit only on a slot stressed and full in every stanza of that line length.
  3. v58, Window 76, fix 1 (15968): metre as a function (6/8, 9/8, 12/8 beside 4/4, 3/4, 2/4, 2/2; scorer/meter.py) and the compound walk (scorer/compound.py) with its rules (pickups 0-3 eighths, comma an eighth's rest, last syllable held to beat or bar, anticipation one eighth before the beat).
  4. v58, Window 76, fix 2 (15970): each line's SPAN decided at intake, from tempo and metre, "before the writing room": density band 1.5-5.0 notes a bar at about 100 bpm read as 0.6-2.1 notes a second; a section takes the shortest span (two or four bars) holding its longest line; a consequent-hook type's chorus takes four when the verse takes two. Printed in the manifest (POST /contract/spans).
  5. v58, Window 76, fix 3 (15972): compound-metre joins and breath. A section's rhythms chosen as a SET, last line first; final stress may anticipate by an eighth; the section's last line reserves the NEXT section's pickup; the 13-syllable breath death stands. Compound songs go through POST /search/compound (Module 27's melody search writes four-beat cells).
  6. v59, Window 77, fix 6 (15974): additive metres (5/8, 7/8, 7/4, 5/4, 8/8) with grouping declared at intake; every group start a strong beat; span capacity unchanged at 2.1 notes a second.
  7. v59, Window 77, fix 7 (15976): suites. Metre, tempo, key and mode are FIELDS OF THE SECTION; every reader (span rule, demo, songbook, chart, consistency check) reads them there.
  8. v60, Window 78, fix 8 (15978): a held final hook fills its span. The span rule reads only syllables against the slot's capacity; no reach-the-last-bar test and no too-sparse death on a held hook.
  9. v61, Window 79 (15980): the cell plan (27.20) in the lyric-first path. A repeated letter takes the built line's cell fitted to its syllables; a new letter takes a differing placement; plan endings make the answered pair (line before midpoint open; section's last line closed when the role closes). Joins, breath, pickup room, feminine tail and aims run after.
  10. v62, Window 80, song 17 fix 1 (15982): in compound time a stressed syllable followed by an unstressed one of the same word holds at most the LONG of the long-short; a stress before a stress may hold the beat; the line's last stress may hold a bar (the title hold); hold_caps on the card. The HOOK SYLLABLE is its own input ("hook_syllable"): title cell's peak and the leap into it land on it, the hold stays on the line's last stress.
  11. v62, Window 80, song 17 fix 6 (15984): "a line and its answer" ("answer_bar": {fill, spill}). Each two-bar line sings in its first bar, its last syllable starts in the first half of the answer bar; the title lands on the answer bar's downbeat and holds it; the span rule reads the sung bar's capacity plus half; the floor prints each line's last onset against the rule.
  12. v65, Window 83, song 26 fix 37 (15986): the SLOT is a field of the metre (eighth by default, sixteenth where the feel asks); step probabilities given (pipeline p26); a SPARSE line (under 0.36 syllables a slot) takes longer steps; a line's pickup inside a section at most a quarter.
  13. v65, Window 83, song 27 fix 44 (15988): 5/4 (3+2 and 2+3) and 7/4 join the table; METRE IS A FIELD OF EACH SECTION (pipeline p27 FORM tuple).
  14. v65, Window 83, fixes 38 and 47 (15990): the breath rule in seconds, scaled to the line. A BREATH is a rest of at least an eighth; no run without a breath longer than the line's own span plus a breath, hard ceiling 6 seconds; every line ends an eighth before the next. (Notes that fix 58 lifts the ceiling for a sung span.)
  15. v66, Window 84, fixes 66, 96, 97, 17, 18, 29, 32 (15992): a section's rhythms walked FROM THE LAST LINE BACK (pipeline p32, section_rhythms; thirty attempts per section). Limit n - 2 always (96); a DESIGNED line is skipped by the walk (97); a fitted cell landing too late is refused and re-walked (32); designed cells fix ANCHOR syllables; minimum reach (last syllable at n - 9 or later) scaled and waived for short, refrain and later waltz lines (17); a line-final syllable on a downbeat HOLDS, other weak syllables capped at a quarter (18); the walk prefers a last stress on the beat, and "the finished song allows at most TWO lines without one", aimed-note endings exempt (29).
  16. v66, Window 84, song 28 fix 58 (15994): a line's SUNG SPAN (pipeline p28, kept p29-p32): lines of 24 slots or more set the last stress between slots 9 and 12, inner notes at most a dotted quarter, last note at most a bar, breath ceiling 7.5 s (song 28) or 7.0 s (song 29); the arrangement writes the answer in the free bars.
  17. v66, Window 84, fixes 12, 30, 100, 3, 61 (15996): AIMED notes (title peak, final top note, kernel's first note): the note before an aimed note skips candidates beyond the leap limit or a tritone from it (12; pipeline p23); an aimed note is exempt from the reduced-peak rule (30); a rest of a beat or more starts a NEW PHRASE and leaps are measured within phrases (100); joins checked per singer, up to one beat overlap at a hand-off (3; pipeline p22); a NEVER TOGETHER duet checked across singers (61).

**D5. Coaching by Gain, with the Kernel Protected (29.5), line 16000.** Gain per line = deaths weighted 2 (hook line), 1.5 (chorus line), 1 (verse line), plus 0.5 per weak measure (alignment, ending, familiarity, vowels below 0.5). Coaching in order of gain; a clean line is not coached. For a line with gain: the app names the fault in one sentence and the kernel; the model writes 30-50 alternatives; the app measures them against the original line's template and kills any that drop the kernel. The writer takes one, edits one, or says "as written" (enters the manifest, never raised again). Kernel = title phrase of a hook line, up to three concrete nouns, the final word unless it is the fault. If a line cannot be fixed with the kernel intact, the engine offers the choice between kernel and scan; "it does not choose." Table K rows "Rank by gain" (16012) and "Kernel" (16013; death certificate "kernel"; "as written" enters active_constraints).

**D6. The Search Over the Words (29.6), line 16004. This is the melody step of the lyric-first path.** "When the lyric is settled, the search brief carries it." Every candidate is built over the lyric's own rhythm (the 29.4 walk for every line); the title line is designed as the hook by Module 27.4 ("the peak on the first good stressed syllable, the money syllable held low over the tense bar"); the other hook lines sit two semitones lower so the title keeps the top; the pop-trained interval model fills pitches over the chords. Candidates return with words attached; filters, rejection tier, blind ranking and certificates are Module 27's unchanged. Then: the writer picks; convergence matrix; song record; three documents; demo. Table K row "Search" (16014; search2 + lyricfirst.lyric_section; "the search fills pitches only").

**D7. Endings rule (v18 fix), Table K row at 16015 and paragraph at 16017.** The rhyme and payload slot is the real last word of a line; "here/there/now/then/again/home" are endings; an auxiliary standing for its verb after never/ever/still/n't or a pronoun ("and it never did") is an ending, accepted at 0.4. Stated to apply everywhere Module 28 runs.

---

## E. THE 84-STEP WORKFLOW AND THE DU FRAMEWORK INTEGRATION GUIDE (lines 16019-16251)

**E0. Overview, line 16021.** "Fifteen steps from tension to frozen lead sheet (Steps 1-17)", then Steps 18-22 Production, 23-28 Lyric Generation, 29 Lead Sheet Octave Verification, 30-34 Musical Refinement, 35 Theatrical Intake, 36-54 type layers, 55-76 genre layers, Hook, Sublime, Hybrid, 77-84 Song Cycle. Consult the DU guide before Steps 1, 8, 18 and 64 (also at 123).

**E1. DU Framework Integration Guide, lines 16023-16038 (table 16029-16038).** Nine phases, each "before proceeding" (16025). Those touching melody, in the guide's order:
1. Song type selection and modal home, "Before Step 1 (or at Q2-Q3 in Triage)": assign and record the modal home before any harmonic work (0-DU baseline). Window 19.5 Section 1, Modal Assignment Table (16030).
2. Harmonic vocabulary selection, "Step 8 (Form and harmonic skeleton)": chord skeleton by departure cost; native extended voicings 0 DU, departures 1-3 DU; confirm schema discount. Window 19.5 Sections 2 and 5; Window 19.10 Sections 2-3 (16031).
3. **Melody design, "Steps 11-13 (Key, range, and singability)"**: assign tessitura by section; specify the passaggio relationship for the hook; apply the type-specific melodic specification table; verify the three-element convergence rule "(now four checks, adding the DU ceiling check)". Window 19.6 Sections 2, 3, 4 and 7 (16032).
4. **Hook architecture, "Step 5 (Hook development); Step 64 (Hook Specification)"**: hook metric placement by type default; hook scale degree and contour shape per the melodic specification table; total DU at the hook moment across dimensions against the per-moment ceiling. Window 19.6 Section 7; 19.7 Section 1; 19.9 Sections 2-3 (16033).
5. Production specification, Steps 18-22 (16034). Beyond melody.
6. DU budget assignment, "Step 22 (Production complete) / Step 75 (Hybrid)" (16035).
7. **Rhythmic architecture, "Steps 30-34 (Musical refinement)"**: syncopation profile per type; minimum phrase lengths; congregation ceiling if worship; rhythmic DU against ceiling. Window 19.7 Sections 1, 3, 4, 5 (16036).
8. Hybrid modal home, Step 71 (16037).
9. Final DU audit, "Step 66 (Prosody audit) / Before notation": every structural moment, all four dimensions, all ceilings, discounts and surcharges. Window 19.9 Section 4; Window 19.10 Section 6 (16038).
- Gate stated elsewhere: Checklist item 260 (16559, in the checklist section) "All nine phases of the DU Framework Integration Guide completed before notation. No phase skipped."

**E2. Core Steps 1-17, table 16040-16058.** In order, with what bears on lyric-to-melody:
- 1 Choose the tension (16042); 2 Choose the image field (16043).
- 3 Choose the hook: "State the tension in 4-9 syllables. Mouth-test it. Verify prosody." (16044)
- 4 Choose the form, Meta-Variation Checklist (16045); 5 Choose the baseline: key, tempo, harmonic loop, Carrier/Payload Principle, synchronization channel (16046).
- 6 Allocate the departure budget (16047); 7 Select from the Departure Toolkit (16048); 8 Design the Anticipation Architecture (16049).
- 9 Write the sections: section logic, verse-to-verse relationship (16050); 10 Room Engineering Toolkit, at least two of five, notate the designed silence (16051); 11 Design the tag as a final act (16052).
- 12 Run all 22 decision checks: rigidity or chaos? (16053)
- **13 Hand to musician with Melodic Contour Checklist: "Freeze lead sheet only after complete."** (16054; checklist is Part XII, line 1994, items 5 and 6 struck at 11703 as noted in B2)
- **14 Run computational modules** 1-7 on the frozen lead sheet; gates "S_spectral >= 0.80, B_budget >= 0.70, P_payload >= 0.65, CMP_score >= 0.65 before proceeding" (16055).
- **15 Characteristic Motion check**: if A_approach < 0.60 add step or neighbour approaches; if URLINIE_ABSENT align section apexes; CMP_score >= 0.65 before proceeding (16056).
- 16 Room rehearsal (16057); 17 Audio verification, render demo, Module 8, BRIDGE_ALIGNED, CONTRAST_CORRECT, TAG_RESOLVED (16058). These follow the written melody.

**E3. Steps 18-22, Production (16059-16063).** Beyond melody; not extracted.

**E4. Steps 23-28, Lyric Generation (16064-16069).** Lyric stage, numbered after Steps 13-17. Items carrying melody requirements:
- 23 Run the 9-Question Intake; do not proceed until Q2 and Q3 have concrete physical images (16064).
- 24 Identify Convergence Word: from Q8 anchor phrase; "Held 3-5 seconds on scale degree 5?" (16065).
- 25 Specify the Inversion, from Q7 (16066); 26 Write Chorus First (16067); 27 Build Verse Blocks Backward From Chorus (16068); 28 Run Lyric Drift Scan, no Critical flags before the first draft (16069).
- ORDER NOTE: the table numbers the lyric generation steps (23-28) after the frozen lead sheet (13), while the protocol's checkpoint list (123) puts (c) lyric skeleton before (d) melody, and the lyric-first path starts from a settled lyric. Listed without choosing.

**E5. Step 29, Lead Sheet Octave Verification (16070).** Notation; includes "Confirm convergence word pitch". Not extracted further.

**E6. Steps 30-34, Musical Refinement (16071-16075).**
- 30 Choose Mode Before Key; "Document mode choice before proceeding to baseline selection (Step 5)" (16071).
- 31 Harmonic Rhythm Map (16072); 32 Deceptive Cadence Placement (16073).
- 33 Design Bass Melodic Line: identify static vocal melody bars; secondary Urlinie on bass if URLINIE_ABSENT for vocal line (16074).
- 34 Timbral Arc (16075). Production.
- ORDER NOTE: Step 30 refers back to Step 5 ("before proceeding to baseline selection").

**E7. Type layers with melody gates (Steps 35-54).**
- 35 Theatrical: ask T1-T4 BEFORE the standard 9-Question Intake (16076).
- 36 Anthem: WE-Power declaration before any lyric (16077).
- **37 Singability Audit Before Writing**: chorus ceiling <= D4 (congregational) or E4 max (non-congregational); every stressed syllable on beat 1 or 3; singable in two hearings (16078).
- 38 Accumulative Architecture and Room Takeover; call-and-response phrase 3-5 syllables (16079).
- 39-42 Love Song (16080-16083): 40 shadow named before any lyric; 41 harmonic architecture plan per subtype.
- 43-46 Prophetic (16084-16087); 47-51 Worship (16088-16092; 48 includes "Specify convergence word (W5)"); 52-54 Meditative (16093-16095; **53 "Before composing any phrase: map the silences"**).

**E8. Steps 55-63, genre production (16097-16143).** Production; not extracted, except as gates: Step 57 "stop and correct before generating MIDI" (16107); Step 59 configures the twelve-bar harmony and shuffle feel and tempo (16121).

**E9. Steps 64-66, Hook Architecture (16145-16161).** "Applies to all song types."
- **64 Complete the Hook Specification** (16153), "Before any production work begins": (1) hook location (section, measure, beat); (2) the distinctive melodic feature (interval, contour, rhythmic figure); (3) the lyric at that location; (4) compound elements (rhythmic hit, timbral shift, harmonic arrival). Gate: if it cannot be specified in these four terms, "it has not been designed".
- **65 Design the Approach** (16157): (1) withheld resolution (which harmony, how many measures); (2) the elongated approach note; (3) the dynamic or textural build in the final four measures. Missing element: score the approach incomplete.
- **66 Complete the Prosody Audit** (16161), "Before finalizing the lyric", Section 23.5: P1 speak the hook, natural emphases align with strong beats and melodic peaks; P2 stable/unstable arc of melody matches lyric; P3 hook phrase endings on tonic triad members on strong beats; P4 most important word at the melodic peak or most emphatic position. Gate: "If any Prosody Audit step fails, revise before proceeding to production."
- ORDER NOTE: see A7 (protocol runs 64-69 at the end of the diagnostic).

**E10. Steps 67-69, The Sublime (16163-16179).** "Complete after the Hook Architecture steps." 67 Kama Muta Audit (KM1-KM4), "Before finalizing the lyric" (16171); 68 Awe and Vastness Check (AW1-AW4; AW2 harmonic) (16175); 69 Inevitable Surprise Design (IS1-IS3), work backward from the climactic moment (16179).

**E11. Steps 70-76, Hybrid Protocol (16181-16215).** Applies on a hybrid routing (also protocol step 3, line 119).
- 70 Name the Payload (HY-1), Q0 in one honest sentence (16189); 71 Classify the architecture (HY-2), four tests (16193); 72 Primary intake (HY-3) (16197); 73 Secondary intake (HY-4) (16201).
- **74 Resolve Conflict Points (HY-5)** (16207): three conflict classes; primary's hook to the chorus, secondary's to approach or bridge.
  - **Amended (v54, Window 72, fix 1), line 16205:** a MELODY ROW per section. The manifest carries a Table A row per section beside the register (rows_for beside registers_for): the chorus's row belongs to the type that owns the chorus under HY-5 (the primary); verses, pre-chorus and bridge take the other type's row. At the contract the chorus row is checked against the voice and sound answers; when the voice answer needs the chorus to cross the break and the owning row says "approach" or "below", that is a first-class HY-5 conflict and the writer is asked ONE question with three options (chorus takes the secondary's row; swap primary and secondary; keep the primary's row and drop the crossing). A hybrid with no conflict prints its rows and asks nothing. Rows printed in the manifest and search result.
- 75 Assign the Departure Budget (HY-6), DU per Window 19.9, Schema Discount per 19.10, surcharge 1-2 DU (16211).
- 76 Verify Against Q0 (HY-7): if yes, proceed to Module 23 and Module 24; if no, reassign and return to Step 70 (16215).

**E12. Steps 77-84, Song Cycle (16217-16251).** Work-level; Steps 77-81 run once before any individual song (16219); Step 82 runs each song through Module 0, type intake and "workflow Steps 1-76 as applicable" (16243). Not extracted further.

---

## G. Referenced but not read (outside the assigned parts)

Module 27 (melody search, 27.4 hook design, 27.16 originality band, 27.20 cell plan), Module 28 (lyric search, score_line, Table H), Tables A, E, G, K, N beyond the rows quoted, Windows 19.5-19.11, Section 23.5, Module 0.4. These are named by the steps above; their contents were not extracted.
