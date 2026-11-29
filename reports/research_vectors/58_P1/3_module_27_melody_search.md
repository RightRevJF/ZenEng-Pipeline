# Module 27, THE MELODY SEARCH (Luthier_v53.md): every step, table, threshold and gate, in the document's order

Source: `/home/claude/research_notes/P1 the paper's melody procedure/Luthier_v53.md` (18,315 lines). Not edited.
Extraction only. Nothing here judges, corrects or evaluates the document. Paraphrase unless in quotation marks. "L" = line number.

## How to read this file

- **Module 27 range.** Heading at L14558. Module 28's heading is L15906, so Module 27's text is L14558–15905.
- **Amendments that sit before the heading.** Fifteen paragraphs that amend 27.4, plus three that amend Table A, come just before the Module 27 heading, at L14516–14552 (between Module 26's last items and "26.10 Checklist Items" at L14554). They are listed under 27.4 and Table A below.
- **Order inside the module.** The line order is: Principle 25, 27.1–27.10, with 27.10 holding Tables A–BM (L14624–15548). Then four notes and the spec digest (L15550–15556). Then 27.13–27.134 (L15558–15856), with Module 28 paragraphs placed among them. Then 27.11 and 27.12 last (L15896–15904).
- **Module 28 paragraphs inside the range.** These are lyric-search text: 28.5 (L15566), 28.6 (L15568), 28.7 (L15572), 28.8 (L15574), 28.9 (L15858), 28.10 and its revision (L15860, 15862), 28.12 and six amendments (L15864–15876), six Table H amendments (L15878–15888), "28 amended" (L15890), 28.11 (L15892), 28.8a (L15894). They are named here and not extracted step by step.
- **Spec digest.** "Module 27 spec digest: 4ea3538b54276858 (recomputed from the code by scorer/test\_spec.py)" (L15556).
- **Fix-list windows.** Windows 65–210 (about L3369–12426) were grepped for `27\.[0-9]+` and `Module 27`. That gave 90 lines, a few of them only numbers like "27.6%". Nearly every hit restates a fix that Module 27 already carries in its own amendment paragraphs or tables. What the windows add (state markers, "ahead of the code", and the stated tests) is in Section D.

---

## A. The procedure as 27.10 states it (the skeleton)

27.10, "The Search as a Procedure (v64)" (L14604–14622), says it states the search "in the order the program runs it". Its tables are generated from `scorer/search/spec.py`, and a test recomputes the digest (L14606).

1. **Brief** (L14608): type, key, mode, voice, tempo, one chord per bar for verse and hook, the title exactly as sung, and a seed. "Nothing else is input."
2. **Generate** (L14610): the hook is written title-first (27.4) from the stress of the words over the hook chords. The verse comes either from the phrase-form model (forms like a a' b c, Window 22) or from the hook reduced, alternating. With no chords (or on request), eight verse/chorus loop pairs are drawn from the harmony model (Table F), and candidates spread across them. Default n = 3,000; the seed makes the run repeatable.
3. **Filter, hard constraints, Table A** (L14612): each section is measured (tessitura, passaggio, contour, largest leap, range, density, syncopation; for the hook also peak degree, placement and leap). The first broken bound kills the candidate with a certificate (rule, value, bound). "The first death is the one reported."
4. **Reject, Table B** (L14614): survivors are scored with Modules 1, 4 and 7, the surprisal profile and realness. A candidate below the 5th percentile of real choruses (or above the 95th where a ceiling applies) dies with a certificate. No weighing happens before this.
5. **Rank, Table C** (L14616): weighted composite. The order is fixed and fingerprinted, and "nothing downstream ... may reorder it". The top three are presented; a random survivor may be requested for calibration.
6. **Report** (L14618): generated count, survivors, survival rate. The denominator is survivors over BUILT candidates (the warning band reads it: above 20%, below 1%), with the rate over all attempts beside it (v54, fix 8). Also deaths by stage, the ten commonest certificate rules, five nearest-miss certificates, the fingerprint, and every measurement of each presented candidate. "The writer chooses; the engine does not."
7. **Floor, Table G, on the finished song** (L14620): alignment of words to melody (stress on strong beats, reduced vowels on held notes, line peaks, breath), cadence degrees by section, tempo, form (first chorus by bar 13–28, two to four choruses), and the lyric (Table E, with rhyme). "A song under the alignment or breath floor is not finished."
8. **By hand** (L14622): the same steps with the same tables, order fixed "before anyone hears a candidate". "A hand run is slower, not different."

Later amendments to this skeleton are given step by step in Section B, and the latest order the document states is collected in Section B.99.

---

## B. Numbered checklist in Module 27's order

### B.0 Principle 25: The Words Set the Rhythm (L14560–14562)
- The hook's rhythm is the stress pattern of the title, not sampled from statistics.
- Window 25 (646,345 sung syllables): stressed syllables go to the beat but are not held long. The line's high note comes early, on the first stressed syllable that is not a reduced vowel. The title's last stressed syllable takes length, not height, and settles on a stable degree.

### B.1 27.1 Overview (L14564–14566)
- Input: a brief with type, key, mode, voice, tempo, hook line, and one chord per bar for verse and hook.
- The search generates thousands of candidates and keeps those passing the type's Window 19.6–19.7 constraints as hard filters. It scores survivors and returns the top three with playback (Principle 8).

### B.2 27.2 The Phrase-Architecture Generator (L14568–14570)
- A section is built from two-bar cells in a form drawn from Window 22's table.
- Cell a is sampled from an interval model (next interval conditioned on the previous interval class and the scale degree) and a bar-pattern model with rests, both trained on POP909 vocal lines.
- A varied return keeps the cell's rhythm and contour and re-fits its pitches to the new chords.
- Chord tones are weighted onto strong beats; the type's tessitura pulls the register.
- The type's leap ceiling and the congregation ceiling are enforced during sampling.
- **Later:** the generator's calibrated biases are in Table W (L14950): repeat 0.35, step 1.5, chord tone on a strong beat 2.5, on a weak beat 1.2, non-chord tone on a strong beat 0.4. For the cell grammar that replaced line-by-line drawing, see 27.20.

### B.3 27.3 The Surprisal Contour (amended v24) (L14572–14576)
- Scorer: a low floor (≤ 2.5 bits scores full), one spike at the apex (two bits above the floor scores full), and no crowd of stray spikes. Calibrated on 1,519 real pop choruses.
- Blind rounds: listener-called "alive" melodies all scored above 0.71; three of four "wrong" scored below 0.63.
- **Amendment v24, Window 46 (L14576):** IC\_score stays in the rejection tier and the ranking with its weight cut from 0.20 to 0.15. The 0.05 goes to the harmonic-expectation term. Table Y (L14968) states the same.
- **Later:** class surprise bands (27.26, fix 153), a floor flag (27.32, fix 182), and Table B surprisal limits (fix 382). See B.10 Table B and B.26.

### B.4 27.4 Title-First Hook Design (amended v22) (L14578–14582)
Original order (v7, after Window 25):
1. **Prosody.** Dictionary stress and vowel for each syllable; function words unstressed. Two syllables are identified: the PEAK syllable (the first stressed syllable that is not a reduced vowel, AH or IH) and the MONEY syllable (the title's last stressed syllable).
2. **Rhythm.** Eighth notes throughout; stressed syllables pulled onto beats where the walk allows; the money syllable held 1.5–2 beats. The cell is placed so the money note falls on the most tense reachable bar of the hook's first half.
3. **Pitch.** The high note goes on the peak syllable, at the top of the hook tessitura, on a hook degree for the type, approached stepwise or by a leap. The line descends on alternate syllables. The money syllable lands on a stable degree at or below the current pitch. The Window 19.6 §5 leap rule is applied to half the candidates (real lines reach the peak by a leap of a fourth or more 36% of the time, 40% in hits; a forced leap onto a held top note halved realness, 0.22 against 0.47).
4. **The title returns, varied,** in the second half. Generated cells fill the other bars, and the verse is the hook reduced. Module 11.8 governs the key check.
- v8 engineering notes: chord conditioning relative to the tonic; lead-in bars filled from the generator; a sixteenth pickup that fights a swung feel moved to the nearest eighth; the writer may hold the convergence word on the root (a Rule C2 exception, no departure cost).

**Amendment v22, Window 42 (L14582):** per candidate, the designer draws LANDING (the first reachable tonic bar) at 0.55 or TENSING (the most tense reachable bar) at 0.45, recorded as `money_rule`. Other hit figures: money note on a stable degree in 65% of hits; it is the chorus peak in 13%; held 1.5× the median or longer in 43%, "a tendency ... not a law". Table U (L14913–14927) restates these as "Engine rule now".

**Amendments placed before the Module 27 heading (L14516–14546), in line order:**
- L14516, **27.4 amended (v47, fix 3.2):** the title keeps the top of the SONG. On the lyric path every other section is capped a scale step under the title's peak; reaching it is death `title_top`.
- L14518, **amended again (v48, fix 1.4):** the bridge in W, T, A is written in the hook's band and may equal, never exceed, the title's peak.
- L14520, **amended (v53, Window 71, fixes 1.1, 2.1):** N joins the climb types (W, T, A, N). The kernel is set first on every line carrying the title or a locked refrain kernel: its last stressed syllable on the line's last downbeat, its pitches a title cell at the voice's ceiling. "The filter stays as the check."
- L14522, **third (v57, Window 75, fix 11):** survival-band warning per path, `{'melody_first': (0.01, 0.2), 'cell_first': (0.05, 0.7), 'strophic': (0.03, 0.45)}`, plus a GENERATOR warning when under 5% of attempts survive.
- L14524, **fourth (v58, Window 76, fix 9):** compound-metre title cells drawn from ENUMERATED templates (stressed syllables on dotted-quarter beats; title word on the downbeat ending the cell, held one bar; pickups 0–3).
- L14526, **fifth (v58, fix 8):** compound calibration (2,100 tunes; 1,500 Session, 600 Essen), printed beside pop's. Pop major stays the pitch calibration.
- L14528, **sixth (v59, Window 77, fix 9):** every chorus, hook and ending line is AIMED at its own stressed full-vowel slots before the filter. Death `hook:peak_reduced` / `verse:peak_reduced` stays as the guard for those roles.
- L14530, **seventh (v59, fix 11):** NO REFERENCE CORPUS printed where none fits (progressive, odd\_meter, blues\_compound, blues).
- L14532, **eighth (v60, Window 78, fix 1):** the aimed peak is moved to a CHORD TONE of its bar (the nearest at or below that keeps the slot the top and keeps the row's largest leap); "aim, don't filter"; no death added.
- L14534, **ninth (v60, fix 6):** the hook degree is read in the chorus's OWN key, and in a re-harmonized chorus against the chord under the peak (root, third, fifth, seventh, with the Roman numeral).
- L14536, **tenth (v60, fix 9):** rock row: an A, N, P, PR, V or G record in a simple metre with a rock, alt, grunge or punk sound reads pop major, with the row printed.
- L14538, **eleventh (v61, Window 79):** the title cell returns as an exact repeat when the title's words recur; a line sharing only its rhythm takes new pitches. The answered pair's close stays at or under the title's top, and a designed title or refrain cell keeps its money note.
- L14540, **twelfth (v62, Window 80, fix 3):** added tones (add9/add2, add11/add4, 6, 69) count as chord tones in the one shared parser.
- L14542, **thirteenth (v62, fix 4):** soul / R&B ballad row: pop major for melody, the compound corpus for rhythm in compound metre, flagged.
- L14544, **fourteenth (v62, fix 5):** the contrast term costs nothing when the chorus median is ≥ 1 semitone above the verse's. M\_horizon reads motif return and rewards rhythmic uniformity (0.79 in straight eighths against 0.29 varied). It stays a floor (0.42) and does not rank paths.
- L14546, **amended again (v54, Window 72, fixes 7, 8):** the sung tritone is a death outside B and jazz-inflected briefs. Measured rates: 0.59 per 1,000 intervals in POP909, 0.99 in the Open Hymnal, 2.51 in Essen. Locked lines are exempt. The survival denominator is BUILT, with attempts printed beside it.

**Other later words on the title and hook:**
- The money note and title: Table U (L14917–14921).
- The refrain kernel from the title's words: 27.20 third amendment (L15602).
- Title stresses pulled to the beat twice as hard: fix 840 (L15784). A build with fewer than half of the title's stressed syllables on a beat dies: fix 850 (L15786).
- The title in pop (fix 232, L15670): its stress lands on beat 1 or 3 by default; it is held at least twice the median syllable.
- `"title_stress": true` refuses a build whose title line's longest note is on an unstressed syllable: fix 961 (L15844).

### B.5 27.5 Ranking (L14584–14586)
- Two tiers (v9, revised v10). REJECTION first: Table B bounds, with a certificate. Then WEIGHTED: composite = 0.15 × S\_spectral + 0.15 × CMP (scaled to 0.6) + 0.10 × M\_horizon + 0.15 × constraint fit + 0.20 × surprisal + 0.25 × realness, with realness capped at the real median of 0.29.
- The order is fixed and fingerprinted. "The weights remain the least settled numbers in the document."
- **Later word on ranking and the pick (in line order):**
  - Table C (L14658–14668): surprisal 0.15 and expectation 0.05 replace the 0.20 above.
  - 27.22 (fix 112, L15622): register plan, then key-word landing, then vitality, then composite. Amended by fix 117/118 (L15624): the register plan is a GATE, and the composite ranks the gate's survivors.
  - Fix 211 (L15662): the composite is "the rank of record"; it claims nothing more.
  - Fix 255 (L15682): shortlist (upper half by the judges' combined score); pick = the composite's first on the shortlist.
  - Fix 352 (L15706): "THE PICK IS THE JUDGE'S FIRST". Fix 362 (L15708): the judge's first among survivors with no soft break.
  - Fix 472 (L15728): the refit judge's first. Fix 607/630 (L15752, 15754): gain-under-couplings threshold.
  - Fix 700 (L15760), replaced by fix 715 (L15762): least charge. Fix 730 (L15764): repeats by window. Fix 752 (L15766): eligibility tests.
  - Fixes 859–863 (L15790), then 872–874 (L15792).
  - Words' gate: fixes 881, 908, 913. Page floor: fix 922. Pick by range: fixes 951 and 954. Pitch ceiling: fix 956.
  - The latest pick rule is in B.99.

### B.6 27.6 The Blind Listening Protocol (L14588–14590)
- Candidates are presented with chords and bass, unlabeled, shuffled, with a sealed key. The listener marks each alive, competent but dead, or wrong for the type.
- Generator changes are tested against the previous generator in the same round.

### B.7 27.7 Drift Patterns in Generated Melody (L14592–14594)
- AVERAGE\_MELODY (raise the apex spike); CELL\_AMNESIA (a form with a varied return); WORDLESS\_HOOK (write from the title); REGISTER\_COMPROMISE (Module 11.8); SYNTH\_VERDICT (judge with chords and bass).

### B.8 27.8 The Discriminator and the Realness Measure (L14596–14598)
- A classifier reached AUC 1.0 (3,019 real choruses against 2,773 generated hooks). It was replaced by a graded measure: distance to the ten nearest real choruses on 37 features, as a percentile against real-to-real distances (1.0 typical, 0.0 farther than any).
- v7: reference cloud 3,310 choruses; rest and sustain features removed.
- Realness is a quarter of the composite.
- **Later:**
  - Table C (L14667): 4,159 real choruses (Window 44), capped, full credit at 0.29.
  - L15552: "a floor against the unreal ... not a target".
  - **Fix 300 (v109, L15694): realness is "A READING, NOT A LIMIT"; it leaves fix 277's count and is printed.**

### B.9 27.9 What the Search Now Optimizes (L14600–14602)
- In order of evidence: closeness to real choruses (27.8); craft variables predicting chart longevity (Window 23: density, range, within-chorus repetition, a hook returning in the last eight bars); the surprisal profile; the type's constraints; the computational modules as a floor.

### B.10 27.10 The Search as a Procedure (v64): the tables (L14624–15548)

**Table A, hard constraints** (L14624–14640). Tessitura is the section median's fraction of the voice's comfortable range (band ± 0.08). Passaggio is the peak's relation to the register break. Placement is the beat of the hook's first note, or of the money note. Pop density bands apply by default.

| Type | Verse tess · pass · contour | Hook tess · pass · contour | Hook degree | Max leap | Hook leap | Title placement | Density (lead-sheet / pop) | Syncopation (lead-sheet / pop) | Phrase bars · mono run |
|---|---|---|---|---|---|---|---|---|---|
| G (L14628) | (0.2, 0.5) · below · flat, wave | (0.2, 0.5) · below · flat, wave | 1, 5, 8 | 4 | none | 1.0, 1.5 | 2.0–7.0 / 2.0–10.0 | 0.3–0.6 / 0.05–0.45 | 4–8 · ≤ 3 |
| L (L14629) | (0.35, 0.65) · below · desc, wave | (0.35, 0.65) · approach · desc, wave | 6, 7 | 5 | none | 0.0, 1.0 | 0.5–4.0 / 2.0–10.0 | 0.0–0.15 / 0.05–0.45 | 4–8 · ≤ 3 |
| B (L14630) | (0.35, 0.65) · below · flat, wave | (0.5, 0.8) · cross · arch, wave | 1, 3, 5, 6 | 9 | ≥ 7 | 0.0 | 1.0–6.0 / 2.0–10.0 | 0.2–0.5 / 0.05–0.45 | 4–4 · ≤ 3 |
| A (L14631) | (0.2, 0.5) · below · arch, wave | (0.65, 0.95) · cross · arch | 1, 5, 8 | 12 | ≥ 7 | 0.0 | 1.0–6.0 / 2.0–10.0 | 0.0–0.15 / 0.05–0.45 | 4–8 · ≤ 3 |
| N (L14632) | (0.35, 0.65) · below · wave | (0.5, 0.8) · approach · arch | 6, 7 | 9 | ≥ 5 | 0.0 | 1.0–5.0 / 2.0–10.0 | 0.05–0.3 / 0.05–0.45 | 4–8 · ≤ 3 |
| V (L14633) | (0.35, 0.65) · below · wave | (0.5, 0.8) · approach · arch, wave | 3, 5 | 7 | none | 1.5, 3.0 | 1.0–5.0 / 2.0–10.0 | 0.05–0.3 / 0.05–0.45 | 4–8 · ≤ 3 |
| W-praise (L14634) | (0.35, 0.65) · approach · wave | (0.65, 0.95) · cross · arch | 5, 8 | 12 | ≥ 7 | 0.0 | 1.5–5.0 / 2.0–10.0 | 0.1–0.3 / 0.05–0.45 | 4–4 · congregation · ≤ 3 |
| W-enthronement (L14635) | (0.65, 0.95) · above · arch, flat | same | 1, 5, 8 | 12 | none | 0.0 | 1.5–4.0 / 2.0–10.0 | 0.0–0.1 / 0.05–0.45 | 4–8 · congregation · ≤ 3 |
| W-contemplative (L14636) | (0.2, 0.5) · below · desc, flat | same | 1, 3 | 4 | none | 2.0, 2.5 | 0.25–3.0 / 2.0–10.0 | 0.0–0.1 / 0.05–0.45 | 8–16 · congregation · ≤ 4 |
| T (L14637) | (0.2, 0.5) · below · wave | (0.65, 0.95) · cross · arch | 5, 8 | 12 | ≥ 7 | 0.0 | 1.0–7.0 / 2.0–10.0 | 0.25–0.55 / 0.05–0.45 | 4–8 · ≤ 3 |
| P (L14638) | (0.35, 0.65) · approach · flat, wave | same | 2, 7 | 5 | none | 1.5, 3.0 | 1.5–5.0 / 2.0–10.0 | 0.1–0.3 / 0.05–0.45 | 4–8 · ≤ 4 |
| PR (L14639) | (0.2, 0.5) · below · desc, flat | (0.65, 0.95) · cross · arch | 1, 5, 8 | 12 | ≥ 7 | 0.0 | 1.0–5.0 / 2.0–10.0 | 0.05–0.3 / 0.05–0.45 | 4–4 · ≤ 3 |

- Notes row (v43, L14640): pop band for pop types, lead-sheet band for hymn and folk (fix 3.7); contour read at any length (fix 3.2). Monotony floor (fix 1.2): no more than mono\_run notes on one pitch in a phrase, and ≥ 3 distinct pitches in a phrase of 7+ notes.
- Known interaction (L15550): types with hook max leap 4 (G, W-contemplative) lose the leap-template half on `hook:leap` by construction; survival near 40% is expected there.

**Amendments to Table A:**
- L14548, v57 W75 fix 4 (also Table BF row 4, L15439): placement names POSITIONS (0.0 strong beat; 1.0 second beat; 1.5 anticipating the secondary strong beat; 3.0 secondary strong beat), with values in 4, 3, 2 and 6; downbeat fallback. "The search itself still writes four-beat cells."
- L14550, v58 W76 fix 6 (Table BG row 6, L15458): row A's FIRST-PERSON sub-row "A (first person)". Same melody rules, a leap ≥ 7 semitones to degree 1, 5 or 8, pronoun requirement off.
- L14552, v54 W72 fix 2 (Table BC row 2, L15389): "arch to summit". With a title-last chorus the contour is read on the notes before the title cell. The title keeps its section's top. A crossing row whose hook degrees sit under the break takes an unstable degree past it.
- Table BC row 1 (v54, L15388): after a hybrid routing, a Table A MELODY row per section (the chorus's from the HY-5 primary); a crossing conflict is ONE question with three options.
- Table AW 1.2 (v48, L15303), the voice rows (MIDI): male 52–66 (break 64, final 67); female 57–71 (69, 72); male\_worship 52–67 (64, 69); female\_worship 57–72 (69, 74); male\_gospel 52–69 (64, 71); female\_gospel 57–74 (69, 76); anthemic 52–67 (64, 69); congregational 48–64 (64, 64, does not cross); bass 47–60 (57, 62); second\_low 52–59 (64, 59, does not cross). Rows renamed apart: Table BF 7 (L15442), BH 5 (L15472).
- Table AW 3.2 (L15310), type to corpus: G, A, V, N, P, PR read pop\_major / pop\_minor by mode (N and L read folk when routed folk); L pop\_minor; B pop\_major FLAGGED; T pop\_major; F folk; H hymn; W-praise pop\_major with hymn bands beside; W-enthronement and W-contemplative hymn. 27.18 amended (L15586): this corpus is "a column of Table A (Table AW)".
- Table AW 3.3 (L15311), the aimed hook: drawn up to 6 times until contour, median and peak fit; the closest draw is kept otherwise.
- **Monotony / run of one pitch, latest:**
  - Fix 196 (L15656): pop, rock and country floor "no pitch more than three times running"; notated classes keep the 3-pitch clause.
  - Fix 270 (L15686): pop, no sung line holds one pitch ten times or more.
  - Fix 276 (L15688): a limit, soft under ten, hard fifteen.
  - Fixes 926 / 928 (L15814, 15816): the cap comes from the aimed song (3–10); the hymn engine and a song with no aim use three.
  - Fix 944 (L15828): the longest run is "the kept middle".
  - Fix 752 (L15766): pick eligibility, longest run ≤ kept 90th (10 notes).
- **Leaps, latest:**
  - Tritone: v54 fix 7.
  - Fix 197 (L15656): after a move past a fifth, the next is a step or third the other way.
  - Fix 215 (L15664): no sung note a tritone from its chord's root on a beat or held a quarter or more.
  - Fix 276 (L15688): tritone leaps soft 1.7% / hard 3.8%; leaps past an octave 1.8% / 4.2%; notes a tritone from the root 3.5% / 13%.
  - Fix 959 (L15844): 4/4 builds with a leap past an octave inside a line are refused (OCTAVE\_GATE).

**Table B, rejection tier** (L14642–14656). Floors and ceilings are the 5th/95th percentiles of 862 real POP909 verse/chorus pairs.
- beta\_pitch < 0.58 or > 1.88 (median 1.196).
- CMP < 0.28 (0.398).
- IC\_score < 0.39 (0.65).
- mean\_bits < 2.39 or > 3.73 (2.93).
- stray\_spikes > 7 (2.0).
- realness < 0.055 (0.287).
- M\_horizon < 0.42 (0.788).
- Corpus calibrations:
  - pop\_major n 519: beta 0.556–1.867; CMP ≥ 0.283; IC ≥ 0.37; bits 2.34–3.582; spikes ≤ 8; realness ≥ 0.052; M ≥ 0.484.
  - pop\_minor n 343: 0.685–1.908; 0.265; 0.354; 2.531–4.157; ≤ 7; 0.053; 0.378.
  - hymn n 288: 0.744–2.228; 0.35; 0.313; 2.734–4.377; ≤ 5; 0.053; 0.546.
  - folk n 1500: 0.513–2.411; 0.338; 0.412; 2.42–4.131; ≤ 4; 0.051; 0.321.
- Module 4 note (L15554): four-note motif detector; real median 0.79; weight 0.10; floor 0.42.

**Amendments to Table B:**
- Table BC 9 (L15396): every corpus's calibration ships in `calibrations.json['_ships']`.
- 27.20 seventh amendment (v70, L15610): each section read in its own key (fix 4); a mode in its parent major (fix 49); calibration read over every sung section that is not designed, with designed lines left out of the survival band and composite (fix 40).
- 27.26 fix 153 (L15640): class surprise bands, a gate. 27.28 fix 163 (L15644): rhythm band, a gate. Fix 185 (L15654): the bands gate what comes from elsewhere and are "a reading for the class's own walk".
- Fix 280 (L15688): Table B's five readings, the rhythm band and the sequence-legs gate are unaudited until their pass rates are printed.
- Fix 286 (L15692): the seven gates of 280 join fix 277's count as soft limits, hard at the 1st/99th. Spectral soft 0.09–1.63, hard -0.10–1.77.
- Fix 300 (L15694): realness leaves the count (a reading).
- Fix 367 (L15710): rhythm band kept quartiles 2.20, 2.45, 2.94.
- Fix 373 (L15710): rhythm band soft 1.81 / 3.71, hard 1.57 / 4.09; with the pooled kept table, soft 1.62 / 3.38, hard 1.43 / 3.61. Memory soft 0.12, no hard. CMP stands (94% pass soft). "Surprisal is the last of the seven still read on POP909 only."
- **Fix 382 (L15712): surprisal soft limit 0.24, hard 0.08.**

**Table C, weights** (L14658–14668): S\_spectral 0.15; CMP 0.15 (capped at 0.6 → 1.0); M\_horizon 0.10; fit 0.15; IC\_score 0.15; realness 0.25 (4,159 choruses, capped at 0.29); expectation 0.05 (Cheung loop score: 1.0 / 0.7 / 0.5 / 0; varies only when harmony is searched).
- **Amendments to Table C:**
  - 27.11 (L15898): the fit term carries section contrast. A chorus median ≥ 1 semitone above the verse pays nothing, level pays half a point, below a full point.
  - 27.16 (L15576): opening originality penalty weighted 0.03 outside the band. Latest is v82, fix 155 (L15580): in hymn and carol, a one-sided flag; elsewhere printed and "weighs nothing, the 0.03 tie-break included".
  - Fix 296 (L15692): the fit term no longer gives full marks to a chorus 4+ semitones over its verse.
  - Fix 211 (L15662): the composite "claims nothing more" than one reproducible first pick.

**Table D, death certificates** (L14670–14687): rule, value, bound, stage, and for a line the slot's role.
- Constraint stage: verse/hook tessitura (±0.08), passaggio, leap, range (wider than 14 semitones), density, monotony, syncopation (±0.10; a pickup eighth is not syncopation), congregation\_interval / \_syncopation / \_16ths (Window 19.7 §5), verse:length (fewer than four notes).
- Rejection stage: spectral, cmp, surprisal, realness, memory (Module 4 floor 0.42).
- Deaths added later in the text:
  - `title_top` (L14516; bridge, L15305).
  - `join` and `breath` (a phrase over 13 syllables) (27.18, L15584; Table AV 1.5, 2.8).
  - Sung tritone (L14546).
  - `peak_reduced` (L14528, L15476).
  - `verse:peak_stanza` (Table BF 3, L15438).
  - `kernel` (Table K, L14801).
  - Register gate (fix 117, L15624).
  - Doubled onset or a note of no length (fix 751, L15766).
  - A build whose chorus median stands more than 2 semitones from the plan (fix 838, L15784).
  - A build with fewer than half the title's stresses on a beat (fix 850, L15786).

**Table F, harmony and section contrast** (L14704–14718). Window 28 facts. Chorus loop differs from verse loop: 0.955 (POP909) / 0.836 (McGill). Chorus median +3.0 semitones over the verse in 0.794 of songs. Commonest loops listed.

**Table G, the floor on the finished song** (L14720–14741):
- Form: intro 4; first chorus 13–28; choruses 2–4; pre-chorus "yes for 2010s+"; bridge optional; section bars 8.
- Alignment: P(stressed | strong beat) ≥ 0.444.
- Breath: syllables per phrase ≤ 15.0 (p95); phrase length ≤ 9.49 beats.
- Melisma generator: 0.17 at line ends, 0.12 inside; two notes, 75% a step down.
- Cadence degrees reported.
- Rhyme ≥ ~0.25 or loose rhyme present.
- Tempo unusual outside 60–160.
- Later: Table AZ (L15349–15361) amends alignment (anticipation credited), phrase-final lengthening (a line below 1.5× named), and form (bridge = verse length; a ratio outside 0.64–1.25 named).

**Table J, convergence matrix** (L14783–14790): T (bar peak within 1 semitone of the section's peak), D (degree 2, 4, 6, 7), H (chord\_tension: I 0 · vi, iii 1 · IV, ii 2 · V, vii 3 · +1 borrowed), ★ / ○ reported. Fix 175 (L15646) renames the tension table PULL, with ii below IV, read by class.

**Table K, Module 29's Lyric-First path, rows the melody uses** (L14792–14803):
- Rhythm from the words: eighths; last syllable held 0.5–2 beats; pickups up to 1.5 beats; the placement with most stresses on 1 and 3 wins.
- Kernel kept or death "kernel".
- Search: the title line designed as the hook; other hook lines two semitones lower.

**Table U, money note** (L14913–14927); **Table W, generator biases** (L14943–14951); **Table X, convergence and arousal** (L14953–14962); **Table Y, expectation** (L14964–14971), all as summarized above.

**Table AE, type bands and invariants** (L15025–15042): range, density, bar repetition, syncopation and repeat share gated by type; tessitura, step share, leap share, gap fill, contour commonness and scale share invariant (pooled bands given); hymn soprano C4–E5.

**Table AF, chill design inputs** (L15044–15052): title land / lean / offer; turn diatonic / unprepared; lift none / drop; plant none / colour / motif. No weight.

**Table AH, development** (L15065–15078): cell of 4 notes; a varied statement within ±2 semitones per interval; return road repeat / sequence / inversion; no weight.

**Table AS, selection** (L15209–15215) and **Table AT, originality as a band** (L15217–15228): see 27.15–27.17.

**Fix-list tables inside 27.10 that amend the melody path** (each row is a rule, a setting and where it lives):
- **Table AV (v47, L15277–15296):**
  - 1.5 one timeline (death `join`).
  - 1.6 the blues (BLUE\_CHORD [3, 10]).
  - 2.8 commas are breaths (an eighth's rest; a phrase over 13 syllables is a death).
  - 3.1 the feminine hold.
  - 3.2 the title keeps the top (death `title_top`).
  - 3.3 the type's feel (B push 0.8; V lean 0.5; W lean 0.45; A lean 0.4; T push 0.6; G push 0.7; PR lean 0.4).
  - 3.4 the percentile.
- **Table AW (v48, L15298–15312):**
  - 1.1 phrase stress (also "27.4's title").
  - 1.2 voice rows.
  - 1.4 the bridge's peak (W, T, A, N may equal the title's peak).
  - 3.1 a feel per type.
  - 3.2 type to corpus.
  - 3.3 the aimed hook.
- **Table BB (v53, L15373–15382):**
  - 1.1 N joins the climb types.
  - 1.2 the hook of a form with no chorus (chorus-block, refrain-quatrain, refrain-couplet, last-couplet).
  - 1.3 the refrain kernel.
  - 2.1 the kernel placed first.
- **Table BC (v54, L15384–15398):**
  - 1 Table A row per hybrid section.
  - 2 row A arch to summit.
  - 6 one reduced rule on the line's peak.
  - 7 the sung tritone.
  - 8 the survival denominator ("built N · unbuildable M · survived S (x% of built; y% of attempts)").
  - 9 calibrations ship.
- **Table BF (v57, L15432–15447):**
  - 1 a long line gets room (with less than 1.5 beats for a pickup it borrows half a bar or is reported CROWDED; later stanzas SPLIT or TIE notes).
  - 2 the cell reserves the next section's pickup.
  - 3 a strophic tune aimed at every stanza.
  - 4 placement per metre.
  - 11 survival band per path, and a generator warning under 5% of attempts.
- **Table BG (v58, L15449–15462):**
  - 1 the metre as a function.
  - 2 each line's span from tempo and metre (0.6–2.1 notes a second; 2 or 4 bars).
  - 3 joins and the breath in compound metre.
  - 6 row A first person.
  - 7 a second singer checked against its own row.
  - 8 compound calibration.
  - 9 compound title cells.
- **Table BH (v59, L15464–15479):**
  - 6 additive metres (defaults 5/8 3+2, 7/8 2+2+3, 7/4 2+2+3, 5/4 3+2, 8/8 3+3+2).
  - 7 suites (metre, tempo, key per section).
  - 9 a reduced syllable on the hook's peak (aimed; the guard stays).
  - 11 no reference corpus.
- **Table BI (v60, L15481–15493):**
  - 1 aim at a chord tone.
  - 2 a copied cell under new chords repaired (27.13).
  - 6 the degree under the peak.
  - 7 the feminine tail before a pickup.
  - 8 a held final hook fills its span.
  - 9 the rock row.
- **Table BJ, cell grammar (v61, L15495–15509):** see 27.20.
- **Table BK (v62, L15511–15521):**
  - 1 the hold in compound time.
  - 2 a falsetto note (ceiling default 74 = D5 male, 81 = A5 female).
  - 3 added tones.
  - 4 soul / R&B row.
  - 5 lift and memory read right.
  - 6 a line and its answer (`answer_bar`).
- **Table BL (v63, L15523–15535):**
  - 1 the fitted cell (by stress).
  - 2 survival band.
  - 3 the title's words inside a line.
  - 4 the hook that ends the chorus.
  - 5 the energy arc of a build (BUILD\_SLOPE = 0.2).
- **Table BM (v64, L15537–15548):**
  - 1 the instrumental line (27.21).
  - 2 the kernel's prefix room.
  - 3 A′ the variant letter.
  - 6 a flat arc reads flat.
  - 7 by construction (survival dict lists certificates satisfied before the filter).

**Tables inside 27.10 that their own captions place elsewhere** (one line each, for completeness):
- E, the lyric (L14689); H, Module 28 the lyric search (L14743); I, rubato (Module 9.7, L14771); L, tessitura fatigue (Module 11.13, L14805); M, density against the groove (L14817); N, grid breaks (L14827); O, the L row weights (L14842); P, energy arc (Module 9.12, L14852); Q, register collision (Module 9.13, L14866); R, vowels (Module 10.7, L14874); S, modern form (L14883); T, audio by decade, "never a score" (L14901); V, the modern chart, "never a score" (L14929); Z, groove (L14973); AA, voice leading in the demo (Module 9.14, L14982).
- AB, earworm profile, "reported, not weighted" (L14994); AC, chill map, "not scored" (L15003); AD, 1/f in the performance, "no weight" (L15015); AG, the moved moment, "never scored" (L15054); AI, modulation, "no weight" (L15080); AJ, harmony beyond the loop (L15089); AK and AL, the hymnal setting and inner voices (Module 11.19, L15099, 15113).
- AM, the lyric's craft (L15125); AN, the demo as sound, "Weight none" (L15143); AO, what memory keeps (L15152); AP, meaning, "never weighted" (L15165); AQ, the blend (L15178); AR, survival and compression (L15190); AU, the correction (L15230).
- AX, attentional ledger (Module 11.23, L15314); AY, transmission (L15332); AZ, setting and form (L15345); BA, the v49–v50 review (L15364); BD, the quotable line (L15400); BE, music that means the words (L15416).

### B.11 27.13 The Variant-Chord Scan (v43) (L15558)
- Every melody note under a chord differing from its section's loop is checked against the new chord: the old chord's third against the new one is a clash; a semitone over a chord tone on a strong beat or a hold is a rub. Each is named with the nearest chord tone; the floor reports it.
- **Amended v60, Window 78, fix 2 (L15560):** a form item copying a section's lines under its own chords is scanned and then REPAIRED. A stressed, strong-beat or held note off the new chord is nudged to the nearest chord tone (down on a tie); a note off its chord in the source too is carried, not moved; nudges are logged; the floor prints before and after.
- **Later:**
  - Fix 966 (L15856): in metre\_engine, a copied line's last note, or a note a beat or more from the next onset, that is off a changed chord, a semitone from a chord tone and not a blue note, moves to the nearest chord tone within four semitones (spec.copy\_clash, 4/4).
  - Fix 386 (L15714): the clash of 375 is read on returning and copied lines.
  - Fixes 833 / 851 (L15782, 15786): no clash on a held note.

### B.12 27.14 The Key from the Contract (v43) (L15562)
- When the writer names no key, the engine lists, for each key, the pitches where the hook's required degrees land inside the approach window for the voice. It ranks the keys by count and offers two to hear; a one-option key is said in a sentence. A writer's key stands: "this is information."
- **Also amended (fixes 3.3, 3.5, L15564):** title rhythms generated from the title's stress and Table A's placement; the card shows the money syllable's bar. Strophic rule: ONE tune per section, a mapping per stanza by syllable index.
- **Latest:**
  - Fix 804 (Window 170, L15776, "amends 27.14"): the tonics that put the whole melody inside the voice, nearest its middle, with the lead instrument's kept keys first (guitar open-string keys or capo; piano, strings, synth flat keys and C).
  - Fix 907 (L15804): the key is the instrument's key among those that put the verse's median within three semitones of the voice's middle.

### B.13 27.15 The Spread (v45) (L15570)
- The three candidates shown are the best by the blind ranking, then greedily the most unlike survivors among the top 12 on: verse and hook contour, peak degree, density, syncopation, range, chill road (turn, title, plant), title placement.
- The blind ranking is untouched and reported. Table AS (L15213) gives the axes.

### B.14 27.16 Originality as a Band (v46) (L15576–15580)
- The opening's originality (Simonton, interval form, first 6 notes, against the Lakh hits' table) costs nothing inside 0.726–0.861. Outside, a penalty proportional to distance at weight 0.03. Whole-chorus originality, contour commonness and gradient are reported.
- **v50 (L15578):** typicality distance from the type's median is reported beside it; nothing beyond the 0.03 tie-break.
- **v82, Window 100, fix 155 (L15580, latest):** HYMN AND CAROL class one-sided (an opening in the most original fifth of kept tunes is flagged). Every other class: printed, "weighs nothing, the 0.03 tie-break included".
- Fix 189 (L15654): the hymn flag does not run until the hymn tunes' quintile edges and table are exported, and the report says so.

### B.15 27.17 The Archive and the Novelty Curve (v46) (L15582)
- MAP-Elites archive keyed by contour × turn × hook degree × plant; the spread draws from the top 12 and the elites.
- Novelty curve per batch of 250; a brief may stop when two batches fail to rise, never before 1,000. The blind ranking is untouched.

### B.16 27.18 One Timeline, the Breath, the Feel, the Blues (v47) (L15584–15586)
- Lyric path: hook first, then the verse with the chorus's pickup known. Its last note ends at least a breath (0.5 beat) plus that pickup before the bar line; a run-in is death `join`.
- A comma is an eighth's rest; a phrase over 13 syllables with no rest is death `breath`.
- The blues is flagged; the blue third and seventh are in-scale for surprisal and weighted as chord tones.
- **Amended v48 (L15586):** feels per type (B push 0.8 verse/hook; V lean 0.5; W lean 0.45 verse; A lean 0.4 verse; T push 0.6; G push 0.7; PR lean 0.4). Straight walks for N, L, P, folk ballad, hymn (band a tolerance). The congregation ceiling binds the hook. The hook AIMED (6 draws).
- **Latest breath rules:**
  - Fix 770 (L15770): a least breath of 18 twelfths is the floor.
  - Fix 844 (L15786): a line's last note is at least an eighth and is followed by at least a quarter's rest.
  - Fix 899 (L15800, replaces 887): the last syllable and its rest drawn as a pair; a line may begin a beat after the last line's last syllable began.
  - Fix 909 (L15804): a phrase past eight beats ends in half a beat of rest.
  - Fix 915 (L15806): if the phrase to the end of the next line would pass twelve beats, half a beat of rest at least.

### B.17 27.19 The Hook's Ledger (v49, Window 67) (L15588–15590)
- Every candidate carries the attentional ledger: the loop scored on its second pass; IC, trailing entropy, precision and registered surprise per chord; the melody's largest registered surprise and mean precision; syllable load; flags 'wasted' and 'ceiling'. The composite is untouched.
- **Amended v52, fix 1.1 (L15590):** "The ledger moves no rank"; the ceiling flag fires on nominal spend. Table AX "The governing rule" (L15330) and Table BA 1.1 (L15368) say the same.

### B.18 27.20 The Cell Grammar (v61, Window 79) (L15592–15610)
- **Findings (L15592):**
  - Sections are built from RHYTHM cells.
  - Pop four-line forms: ABCD 27%, ABAC 0.105, AAAA 0.100, AABC 0.096, AAAB 0.088, ABAB 0.084.
  - A repeated cell takes NEW PITCHES (96.6% pop).
  - The FOURTH LINE CLOSES (pop 34% vs 22%).
  - Persistence null, so "the grammar carries no weight".
- **§2 the plan (L15594):**
  - A four-letter FORM per candidate, the writer's `cell_form` or drawn from the family's priors.
  - Each letter's first line is walked; later lines with that letter take its rhythm cell fitted to their syllables, with new pitches (the opening's first two intervals' direction kept). Exact repeat only for the title's own words.
  - RHYTHM VOCABULARY: the walk plus four placements (long–short, anticipation, late start, held middle).
  - ANSWERED PAIR: the line before the midpoint ends open (degrees 2, 5, 7); the last line of a closing role ends on the nearest tonic at or under the title's top, within a fifth, never on a designed cell.
  - `'cell_grammar': false` restores the walk.
- **§3 (L15596):** before and after on songs 16, 11, 12, 300 candidates each.
- **Amendments:**
  - 1st (v63, W81, fix 1, L15598): the cell is fitted BY STRESS. Refused when stress counts differ by more than one; then re-walked with the contour kept. The DRAWN form and the SUNG forms (surface and STRESS SKELETON) are logged.
  - 2nd (v63, fixes 2, 4, L15600): the band reads BUILT; aimed redraws are named. The hook that ends a chorus is read as "closed (the hook's own ...)".
  - 3rd (v63, fix 3, L15602): the refrain kernel is DETECTED when the title's words end two or more chorus lines. Its rhythm AND pitch are copied from the title cell; the words before it walked strictly under the kernel's top.
  - 4th (v64, W82, fixes 2, 3, 7, L15604): the TITLE CELL leaves room for the kernel's LONGEST PREFIX (half a beat a syllable), printed. A′ variant letter (one anchor added or dropped). The survival dict lists certificates satisfied by construction.
  - 5th (v66, W84, fixes 59, 74, 99, 85, 75, 89, 102, L15606):
    - REFIT by stress for a repeated section with new words; merge or split before refusing (74); refit by scale degree in the parallel key (99).
    - EVOLVING CHORUS (85), FORESHADOWED hook (75), the refrain's SEED (89).
    - Refrain lines take centres from the designed title's top, about a fourth below (102).
  - 6th (v67, W85, fix 15, L15608): title not sung means build from the refrain line, else the chorus's first line, printed.
  - 7th (v70, W88, fixes 4, 49, 40, 28, L15610): each section in its own key; mode in its parent major; calibration over every undesigned sung section, designed lines out of the band and composite. The band's upper edge for a mostly-designed song "is not settled".
- **Later amendments elsewhere:**
  - Fix 181 (27.32, L15652): a returning unit keeps rhythm and CONTOUR; with no form given, at least one section carries a return in pop, standard, hymn and folk.
  - Fix 205 (L15658): AABC / AAAB drawn about one section in five.
  - Fix 228 (L15668): verse 2 sung again, not copied.
  - Fix 239 (L15676): the varied return.
  - Fix 605 (L15752): the section's template.
  - Fix 818 (L15778): a fresh line may sing the line two before it again, six times in ten; raised to 0.8 by fix 919 (L15810).
  - Fix 882 (L15794): a line sung again scored by the words' table.

### B.19 27.21 The Instrumental Line (v64, W82, fix 1) (L15612–15620)
- An instrumental item takes a LINE: its MOTIF is the title cell's first four notes. Per 4-bar phrase the motif is stated under Window 54's transformations, with the rest filled from chord tones by step.
  - A riff or solo runs repeat · tonal · inverted · varied · tonal · repeat.
  - A BUILD runs by thirds: augmented with 2-beat fills, then tonal with 1-beat, then diminished with 0.5-beat.
  - Ten instruments are named; lead guitar is the default.
- FLOOR: chord tones on ≥ 80% of strong beats; ≥ 3 distinct pitches a phrase; the peak in the last third of a build (0.67–1.0), past the first third otherwise; density non-decreasing through a build; every note in range. No corpus percentile. Notation is a cue voice.
- **Amendments:**
  - v65 fix 5 (L15614): additive metres count fills in the smallest unit (4, 2, 1 eighths); fills start on group boundaries.
  - v69 fixes 22, 23, 6 (L15616): the MOTIF from the title's own words (the kernel, else the stressed notes through the peak). A one-phrase line puts its peak in the second half or on its last strong beat. MOTION ROW: each phrase spans at least a fifth, and no more than 40% of its notes repeat the note before.
  - v69 fixes 10, 21, 35, 91, 90, 101 (L15618): RIFF (motion row on span alone), QUOTE (chord tones only), TEXTURE (chord tones only). A RESTATEMENT changes exactly ONE pitch to a chord tone. An ANSWER figure is fitted to the room.
  - v78 fix 144 (L15620): a riff off the tonic says TRANSPOSE, PEDAL or REST; no intro bar left silent unless designed.
- **Later:**
  - Fix 209 (L15660): the instrumental hook of one or two bars, unrelated to the vocal hook.
  - Fix 235 (L15672): intro tune, fills of two to three beats, optional countermelody.
  - Fix 319 (L15696): the solo stays on its instrument.
- **State markers:** see Section C.

### B.20 27.22 Ranking the Survivors (v72, W90, fixes 109–113) (L15622–15630)
- Original rules:
  - KEY-WORD LANDING (109): on a beat, at least the line's median length, on a chord tone.
  - REGISTER PLAN (110): chorus or refrain above its verse; refrains rising; summit once.
  - LINE VITALITY (111): two pitches or fewer, or the top more than a fifth under the section's top.
  - ORDER (112): register plan, then landing, then vitality, then composite.
  - CANDIDATES KEPT (113): top twenty saved.
- **Amended v74, fixes 117–121 (L15624):** the register plan is a GATE (a lifted verse reaches the refrains' top). The composite ranks the gate's survivors (118); landing and dull lines are FLAGS. A key word that starts off the beat and is held across counts as landed (119). The two-pitch flag applies only to refrain or title lines (120). Commit and library versions recorded (121).
- **Amended again v76, fixes 132–134 (L15626):**
  - THE RULE FOR GATES (132): a universal gate only if kept songs obey it (floor at the kept 5th percentile); otherwise a DESIGN CLAUSE.
  - Register gate rewritten (133): universal is "the refrain's top is not below its verse's" (76% of charting songs). Design clauses (off unless declared): refrain strictly above; each refrain at or above the last; the lifted verse; THE SUMMIT ONCE.
  - Key word on a chord tone (134): fewer than 40% of lines means the candidate does not survive.
- **Third v78, fixes 143, 145 (L15628):** gate deaths name the clause and cause; the plan lowers the ceiling under a capping aim before the walk. The rerun record names PYTHONHASHSEED.
- **Fourth v86, fix 165 (L15630):** a declared summit is placed as ONE DESIGNATED NOTE, the rest of its phrase capped a step below.
- **Later:**
  - Fix 202 / 244 (summit at intake with kept positions).
  - Fix 216 (summit's chord and beat).
  - Fix 276 (L15688): the chorus-against-verse register checks become limits: top no more than 6 semitones under the verse's (hard 11); median no more than 5 under (hard 8); lowest no more than 5 under (hard 7).
  - Fix 278: what kept songs mostly do is an AIM, and a design gate only when chosen.
  - Fix 838 (L15784): the register plan from kept lifts.

### B.21 27.23 The Outer Voices and the Cadence (v77, W95, fixes 135–138) (L15632)
- Unit: the BASS MOVE.
- Reading (135) printed for every song.
- GATES (136) for hymn and concert classes: contrary plus oblique outweighs similar plus parallel; parallel fifths and octaves ≤ 10% of bass moves; imperfect consonances ≥ 25%. Pop, rock and metal: no outer-voice gate.
- Bass as a line (137) in hymn and concert classes; tune and bass drawn jointly.
- CADENCE ARRIVALS (138): full close 1 over I; weaker 3 over I; half close 2, 7 or 5 over V.
- Tested and not adopted: a late high note; chords speeding toward a section's end.
- **Later:**
  - Fix 183 (L15652): like for like (implied-bass bands for chord-root basses).
  - Fix 192 (L15654): the joint draw completes its chords; bass at least a fifth below the tune.
  - Fix 193: contrary perfects printed.
  - Fix 203 (L15656): 192 applies only to classes whose bass is drawn with the tune.
  - Fix 234 (L15672): outer voices printed twice for band songs.
  - Fix 443 (L15722): "NO RULE OF CONTRARY MOTION" (printed, neither aimed nor forbidden).

### B.22 27.24 Repetition by Class (v79, W97, fixes 146–148) (L15634–15636)
- Reading (146).
- RHYTHM FLOOR (147), a gate at the kept 5th percentile: a bar's rhythm heard earlier in ≥ 38% of bars (hymns and carols), 38% (standards and ballads), 22% (art song and concert solo), 13% (pop, rock and metal vocals).
- Sequences (148): two legs; a third only by design; four not written.
- "None of this ranks candidates (118)."
- **Amended v83, fix 157 (L15636):** the rhythm floor is WITHDRAWN for pop, rock and metal (reading only). It stands for the notated classes and folk. The two-leg rule stands in every class.

### B.23 27.25 Words and Notes by Class (v80, W98, fixes 149–151) (L15638)
- Reading (149).
- Set by class (150):
  - Length: art and concert, the stressed syllable longer (1.20×); standards, ballads and pop, the last syllable held, the stressed one shorter (0.77, 0.84).
  - Melisma: standards 0%; art song ~9% inside phrases; pop ~16%, a third at phrase end.
- Summit (151): the open-vowel rule only in the concert classes.
- A late summit was "TESTED AND NOT ADOPTED, a second time".
- Fix 188 (L15654): the hymn class has no text-setting row (reading only).

### B.24 27.26 Class Priors and the Surprise Band (v81, W99, fixes 152–153) (L15640)
- CLASS PRIORS (152): range (12 semitones hymn and folk, 15 standards, 17 pop and Lied); steps (55% hymns, 49% standards, 46% Lied, 43% pop); repeats (28% pop, 17% standards); leaps beyond a fifth (1.2% hymns, 4.5% Lied); Table CG degrees.
- SURPRISE BAND (153), a gate, bits per note at the kept 5th–95th: hymns and carols 2.02–3.11; folk 2.3–3.32; pop, rock and country 2.39–3.97; standards and ballads 2.58–3.87; art song and concert solo 2.76–3.81. Inside the band it ranks nothing. Metal has no band.
- **Later:**
  - Fix 182 (L15652): walk aimed at the middle of the band; a flag below the class's 25th percentile; the 5th stays the gate.
  - Fix 185 (L15654): bands gate what comes from elsewhere and are a reading for the class's own walk.
  - Fix 198 (L15656): shares met by the finished melody (within two points).
  - Fix 199: a chord-tone term in the walk (pop on a grid 72% on, 62% off).
  - Fix 214 (L15664): the chord term as one draw.

### B.25 27.27 Rhythm by Class (v84, W102, fixes 158–160) (L15642)
- Reading (158).
- The walk draws bar rhythms from the class vocabulary first (159). PUSHED NOTES are a gate at the kept 95th percentile: ≤ 1.3% hymns, ≤ 2.3% art and concert, none in folk, ≤ 22% standards and ballads, ≤ 42% pop, rock and country. Pop DENSITY band 1.1–4.9 notes a second.
- A pushed note is read against the chord it anticipates (160).
- **Later:**
  - Fix 187 (L15654): figures by metre (hymn 3/4 and 4/4 bands given).
  - Fix 201 (L15656): a line's span from its syllables (about four to five a bar at ♩ = 118).
  - Fix 206 (L15658): at most five note lengths a section.
  - Fix 218 (L15664): line-end holds of a quarter, dotted quarter or half.
  - Fix 372 (L15710): the gap table fitted on kept chart songs by density band.

### B.26 27.28 The Line's Rhythm and the Rhythm Band (v85, W103, fixes 161–163) (L15644)
- DECLAMATION READING (161). The last stress on a strong beat is a gate in hymn and carol (at least two lines in three) and a reading elsewhere.
- SCHEMAS BY CLASS (162).
- RHYTHM BAND (163), a gate at the kept 5th–95th in 4/4: hymns and carols 0.63–2.27; folk 1.08–2.11; art and concert 1.28–2.53; standards and ballads 1.46–3.01; pop, rock and country 1.33–3.57.
- **Later:**
  - Fix 186 (L15654): hymn 3/4 declamation, provisional; gate "the last stress on the downbeat".
  - Fix 231 (L15670): amends 161 for pop (landing shares; the hymn rule is not pop's). Fix 289 (L15692) refits the landing shares: beat 1 26%, beat 3 10%, beats 2 and 4 8% each, off-beat 49%.
  - Fix 373 (B.10): band limits.

### B.27 27.29 Harmony by Class (v87, W105, fixes 173–175) (L15646)
- Harmony reading (173). Class defaults for the chord engine (174). The engine "does not force step resolution on a pop melody".
- PULL and DISTANCE (175): the tension table is renamed PULL, with ii below IV, read from Table CO by class. "Neither ranks candidates."
- Fix 190 (L15654): the hymn class reads the four-part hymnal (chords a bar 3/4 1.06–2.49, 4/4 1.94–3.74; inversions given).

### B.28 27.30 Harmony by Section (v88, W106, fixes 176–177) (L15648)
- Section reading (176). SECTION JOBS (177) as defaults:
  - The verse is home (opens on the tonic 80%).
  - The pre-chorus leaves (ends off the tonic 84%).
  - The chorus arrives (opens on the tonic 59% or IV 15%; a new chord 65%).
  - The bridge goes furthest (ends on V 46%).
- "None is a gate."

### B.29 27.31 Phrase Design at Two Scales (v89, W107, fixes 178–180) (L15650)
- RELATED = onset Jaccard ≥ 0.6 and transposition-free contour correlation ≥ 0.6. Four units are labelled SENTENCE, PERIOD, REPEATED IDEA or CONTRASTING.
- Reading (178) ranks nothing.
- 16-bar design by class (179), a default, never a gate.
- RHYMED ENDS (180).
- **Later:**
  - Fix 181 (gate on named returns).
  - Fix 195 (L15656): the reading stays on bar windows; the gate is read on lines.
  - Fix 219 (L15664): the line unit is anchored at its first downbeat.
  - Fix 248 / 267 (return gate on shared events; a 239-built return is related on its first three-quarters).

### B.30 27.32 The Back-test (v90, W108, fixes 181–183) (L15652)
- THE BACK-TEST (standing): reread songs on file after any change to a class reading.
- 181 a returning unit keeps its contour. 182 a floor under pitch surprise (aim at the middle, flag below the 25th). 183 outer voices like for like.

### B.31 27.33 What Song 35 Found (v91, W109, fixes 184–193) (L15654)
- 184 control run for gates met by construction.
- 185 bands and the class's own walk.
- 186 hymn 3/4 declamation (provisional).
- 187 rhythm figures by metre.
- 188 text-setting classes.
- 189 hymn originality flag does not run yet.
- 190 hymn harmony from the hymnal.
- 191 double stresses take the first.
- 192 the joint draw completes its chords.
- 193 contrary perfects printed.

### B.32 27.34 What Song 36 Found (v92, W110, fixes 194–203) (L15656)
- 194 secondary stresses.
- 195 the return test, two uses.
- 196 three pitches a line (pop floor "no pitch more than three times running").
- 197 a turn back after a wide leap.
- 198 shares on the finished melody.
- 199 the chord in the walk.
- 200 ♭3 / ♭7 in major only with no chord tone a semitone away and not a tritone from the root.
- 201 a line's span from its syllables.
- 202 summit position shown at intake (chart pop median 31%).
- 203 scope of 192.

### B.33 27.35 The Discriminator (v93, W111, fixes 204–207) (L15658)
- 204 discriminator: a DIFFERENCE when outside the middle half of both kept corpora.
- 205 say it twice (AABC, AAAB about one section in five).
- 206 at most five note lengths a section.
- 207 even filling, a reading.

### B.34 27.36 The Bridge's Job and the Instrumental Hook (v94, W112, fixes 208–209) (L15660)
- 208: the bridge's opening is related to neither the verse's nor the chorus's (a gate, pop, rock and country). Its median above the verse's is a default. Its pace is a reading.
- 209: the instrumental hook. "None of this enters Table C."

### B.35 27.37 Distance from the Centre and the Rank of Record (v95, W113, fixes 210–211) (L15662)
- 210: distance from the centre (chart songs 0.086–0.351, median 0.176); flags TOO CENTRAL and FAR; "It gates nothing and ranks nothing".
- 211: the composite is the rank of record. "No further ranker is to be built from note measures without a test that it separates something first."

### B.36 27.38 What Version 3 of Song 36 Found (v96, W114, fixes 212–224) (L15664)
- 224 aim at a drawn point from the kept middle half (test: median distance in 0.133–0.228; under one build in ten too central).
- 212 line ends before copies.
- 213 say it twice at the lyric (not a gate).
- 214 chord term as one draw.
- 215 no tone a tritone from the root.
- 216 summit's chord and beat.
- 217 copies count from the end.
- 218 variety in note lengths.
- 219 line reading's anchor.
- 220 regular spans by default.
- 221 tables file.
- 222 even filling a reading.
- 223 compounds of two monosyllables.

### B.37 27.39 The Axes of Character (v97, W115, fixes 225–226) (L15666)
- Eight axes: REACH, CHORD-BOUND, SIXTEENTH MOTION, STEPWISE, RECITING, OFF-BEAT, UNEVEN LENGTHS, LATE PEAK.
- 225: intake asks for one or two ends, or "nothing in particular"; the build aims at 1.4–2.1 SD on a chosen axis.
- 226: targets drawn as a place on the axes.

### B.38 27.40 Melodic Section Jobs (v98, W116, fixes 227–229) (L15668)
- 227: the chorus opening is not related to the verse's (a gate); its median not below the verse's; the floor lifts (a default); "NO OTHER JOB".
- 228: verse 2 sung again, not copied; the last chorus is the first's tune, two bars longer by default.
- 229: bridge readings.

### B.39 27.41 Words Against the Beat in Pop (v99, W117, fixes 230–232) (L15670)
- 230: slot from syllables. 3–5 syllables: one or two bars. 6–8: two bars. 9+: four bars, or split. 3.2–6.15 syllables a bar; slots sum to a multiple of four bars.
- 231: pop line starts and landing drawn from shares.
- 232: the title (stress on beat 1 or 3 by default; held ≥ 2× the median syllable).

### B.40 27.42 The Bass as a Line and the Instrumental Figure (v100, W118, fixes 233–235) (L15672)
- 233: the pop bass built from kept shares.
- 234: outer voices twice.
- 235: the instrumental figure (intro tune, fills, an optional countermelody off by default).

### B.41 27.43 The Rest of the Band (v101, W119, fixes 236–238) (L15674)
- Drums, chordal part, parts playing (band, not melody).

### B.42 27.44 The Varied Return (v101, W120, fixes 239–240) (L15676)
- 239 rules (a)–(g): same level, same first note, change in the last quarter, shared notes keep pitch, notes added more than dropped, the top note stays or rises, the last note most often differs. An exact return is allowed.
- 240: a return does not close; no steering to the tonic; no sequencing by default.

### B.43 27.45 The Rules After 1991 (v101, W121, fixes 241–242) (L15678)
- 241: the rules hold.
- 242: era setting CLASSIC (to 1979) or MODERN (1995 on) moves five pop bands; MODERN includes a pre-chorus.

### B.44 27.46 What Song 37 Found (v102, W122, fixes 243–251) (L15680)
- 243: targets from a whole kept window.
- 244: summit and window.
- 245: density from the lyric (sixteenth pairs allowed at ≥ 4.25 a bar).
- 246: an added note moves.
- 247: align the copy first.
- 248: return gate on shared events.
- 249: calibrate on the song.
- 250: the outside count's yardstick (under 8 too ordinary).
- 251: widen the aim, "a proposal from the count; it has not run".

### B.45 27.47 The Selector, Again (v103, W123, fixes 252–256) (L15682)
- 252: content judge.
- 253: order reading.
- 254: THE JUDGE'S FLOOR, a gate: combined score under the kept 5th percentile (-0.06) is rejected.
- 255: shortlist; the pick is the composite's first on the shortlist.
- 256: record of what did not hold.

### B.46 27.48 The Line in Time (v104, W124, fixes 257–262) (L15684)
- 257: line contour (arched or falling in two lines of three).
- 258: a small start and a wider end.
- 259: a line starts afresh.
- 260: entry places.
- 261: last note, a reading.
- 262: section endings (last chorus on the tonic). Amended by 295 / 302 / 632.

### B.47 27.49 What Song 38 Found (v105, W125, fixes 263–275) (L15686)
- 264: era gate (four of five bands inside the era's 5th–95th).
- 270: pop run clause, ten.
- 271: aims not followed are dropped.
- 275: A GATE SHOWS ITS PASS RATE; under nine kept songs in ten passing, it is not used as a gate.
- Others: 263, 265–269, 272–274.

### B.48 27.50 The Gate Audit (v106, W126, fixes 276–280) (L15688)
- 276: LIMITS, NOT BANS (eight limits with soft and hard values, listed in B.10 / B.20).
- 277: THREE BREAKS, OR ONE HARD, means a build is rejected.
- 278: aims.
- 279: gates sound as they stand.
- 280: Table B gates unaudited until read.

### B.49 27.51 What Song 39 Found (v107, W127, fixes 281–285) (L15690)
- 281: a chosen character over designed notes.
- 282: said twice, moved whole.
- 283: the shuffle read on the straight grid.
- 284: record.
- 285: an aim is dropped only after it fails two songs running.

### B.50 27.52 Song 38 Again (v108, W128, fixes 286–297) (L15692)
- 286: spectral limits.
- 287: return left alone.
- 288: generator writes what the limits allow (chorus median over verse drawn, 0 to 3 semitones in the middle half).
- 289: landing refitted.
- 290: aims.
- 291: judges refitted.
- 293: axis calibration.
- 294: era and character.
- 295: endings drawn, not moved.
- 296: composite fit term no longer rewards the lift.
- 297: adopted readings.

### B.51 27.53 What Song 40 Found (v109, W129, fixes 298–309) (L15694)
- 298: default path (no lift gate).
- 299 / 308: the judge's floor stands; a long line's fullest bar holds no more than 57% of its notes.
- 300: realness a reading.
- 301: families of limits.
- 302: the last note drawn first.
- 303: verse 2 copy.
- 304: turns per move dropped in the chorus.
- 305: arch over the span.
- 306: last note length 1.18–1.71.
- 307: top note a reading.
- 309: files in the repo.

### B.52 27.54 The v109 Port and Song 41 (v110, W130, fixes 310–321) (L15696)
- 310: partner's rhythm and unit's breath.
- 311: last chorus tonic redrawn.
- 312 / 315: amplitude cap 7; leaps past a fifth at or under 3.6%.
- 313: verse 2.
- 314: the song in the singer's row (range 17 semitones median, 14.5–22, centred).
- 316: long lines.
- 317: design gates outside fix 275, aimed so that nine in ten pass.
- 318: swing deferred.
- 319: solo on its instrument.
- 320, 321.

### B.53 27.55 The v110 Port and Song 42 (v111, W131, fixes 322–329) (L15698)
- 322–327: partner stresses, copy, tonic on the drawn register, design read at register draw, unit end and join.
- 328: sixteenths and tempo, a reading only.
- 329: the drawn range is sung.

### B.54 27.56 Songs 40 and 42 Again (v112, W132, fixes 330–336) (L15700)
- 330–333: fallbacks, verse 2 rate 50%, knob freeze, range within the row less two semitones.
- 334: tempo bands for sixteenth onsets.
- 335: tests ask no more than kept songs meet.
- 336: the floor's share is a reading.

### B.55 27.57 The Debugging Closed (v113, W133, fixes 337–339) (L15702)
- 337: a count read with its spread (a difference under two spreads is no difference).
- 338: verse 2 rate on unaimed builds.
- 339: debugging closed; questions carried forward.

### B.56 27.58 The Distance, Read (v114, W134, fixes 340–347) (L15704)
- 341: sixteenths are pushes.
- 342: lyric density printed at intake.
- 343: four note lengths.
- 344: notes outside the scale.
- 345: long notes on chord tones at 72%.
- 346: smaller three aimed.
- 347: no measure costs more than half a point.

### B.57 27.59 Blue Movie (v115, W135, fixes 348–354) (L15706)
- 348: a sixteenth only as a push.
- 349: placed out-of-scale share.
- 350: unit 3 returns unit 1 at 31.5%.
- 351: a failed bar left out.
- 352: THE PICK IS THE JUDGE'S FIRST.
- 353: a minor song read on its tonic.
- 354: gap shares aimed by density band.

### B.58 27.60 The Same Songs Again (v116, W136, fixes 355–364) (L15708)
- 355: sixteenth runs and pushes.
- 356: stop on rhythm limits.
- 357: gap knobs.
- 358: chromatic passing note allowed.
- 359: minor kept means.
- 360, 361.
- 362: the pick is the judge's first among survivors with no soft break.
- 363: rate with spread.
- 364: progress by separability.

### B.59 27.61 A Yardstick, and the Rhythm Table (v117, W137, fixes 365–374) (L15710)
- 365, 366 (shares set by draws, not weights).
- 367: rhythm band kept quartiles.
- 368–371.
- 372: the rhythm table is the kept songs'.
- 373: limits read on kept songs.
- 374: the yardstick (0.57; 0.63).

### B.60 27.62 Songs 44 and 45 (v118, W138, fixes 375–383) (L15712)
- 375: a chord's own tones are chord tones.
- 376, 377.
- 378: a line fills its slot (43–75% for 3–5 notes, 53–80% for 6–8, 66–88% for 9–12, 78–94% for more).
- 379: accompaniment.
- 380: the writer's lift is built.
- 381: passing notes from the song.
- 382: surprisal limits soft 0.24, hard 0.08.
- 383: hand edits recorded.

### B.61 27.63 What Still Separates, by Family (v119, W139, fixes 384–401) (L15714)
- 384–395 adopted as written.
- 387: stop a reading.
- 388.
- 393: verse 2.
- 396–397: separation by family.
- 398: chord tones at 64% overall, 67% on a beat, 72% on a downbeat; non-chord left by step 50%.
- 399: a section opens on its downbeat (69%).
- 400: turns per move aimed at 0.58.
- 401: four note lengths again.

### B.62 27.64 A Second Kept Collection (v120, W140, fixes 420–425) (L15716)
- 420: measures the collections disagree on are readings (listed).
- 421: 399 and 401 WITHDRAWN; 343 a reading.
- 422: separation on the 30 agreed measures (0.56; 0.75).
- 423: density in syllables a second (1.4–2.3 for 1958–1991; 2.1–3.4 for 2000–2022).
- 424: aims that hold (leaps of a fourth or fifth 8%; last note on the tonic 30%; empty bars one in sixteen; out-of-scale 4–7%).
- 425: judge refit.

### B.63 27.65 What the Judge Cannot See (v121, W141, fixes 426–430) (L15718)
- 426: six measures.
- 427: aims (equal gaps 40%; zigzag 32%; shared entry 55%).
- 428: empty bars not aimed.
- 429: a measure enters on two collections.
- 430: the writer's edit read measure by measure.

### B.64 27.66 Chord Tones on Two Collections (v122, W142, fixes 431–437) (L15720)
- 431: chord tones are agreed measures.
- 432: the bar's first beat is a chord tone at 72%.
- 433: every sung section read.
- 434, 435: the second verse.
- 436: bridge.
- 437: chorus return, a reading.

### B.65 27.67 The Bass at the Chord (v123, W143, fixes 438–443) (L15722)
- 438: chart bars.
- 439, 440: bass by rule; root the norm.
- 441: melody on beat one (root 24%, third 26%).
- 442: a step above a chord tone 24%; a second or seventh from the bass 19%.
- 443: no rule of contrary motion.

### B.66 27.68 The Bass between the Chords (v124, W144, fixes 444–449) (L15724)
- Bass bands from the Lucerne patterns; a two-bar unit; more than the root; motion; kick; "NOTHING IS AIMED AT THE RATINGS".

### B.67 27.69 The v119 Port Taken In (v125, W145, fixes 402–419 ruled, 450–454) (L15726)
- 402–419 ruled (404 not adopted; 406 and 408 adopted for the next step).
- 450: chord tones after 398 (chorus first-beat third aimed at 27%).
- 451: the second verse first.
- 452: the even stream aimed (equal gaps 38%; zigzag 32%).
- 453: the window's range.
- 454: separation per family.

### B.68 27.70 The Judge Refitted (v126, W146, fixes 470–474) (L15728)
- 470: content judge refit (37 measures).
- 471: the floor stays on the v108 judge.
- 472: the pick is the refit's first among survivors with no soft break.
- 473: second verse not judged.
- 474: refit after each port.

### B.69 27.71 Run 1 Taken In (v127, W147; 455–468 ruled; fix 475) (L15730)
- 455–468 ruled.
- 475: a refit replaces the judge only when held-out separation moves by 0.03 or the top three costs change.

### B.70 27.72 Run 2 Taken In (v128, W148; 480–496; fixes 476–479) (L15732)
- 476: judge refitted.
- 477: pick score is the mean of content and order per window.
- 478: second verse repeats and steps.
- 479: a change is real beyond twice the draws' difference.

### B.71 27.73 Run 3 Taken In (v129, W149; 500–518; fixes 519–522) (L15734)
- 519: the engine's reading is the reading of record.
- 520: knobs 455 and 408 withdrawn; range not aimed.
- 521: tuning on these five songs closed.
- 522: the next song.

### B.72 27.74 The Last Port on Songs 40 to 45 (v130, W150; fixes 523, 524) (L15736)
- 523: five songs closed, regression only.
- 524: a line of 9+ syllables given a slot of three or more bars where the lyric allows.

### B.73 27.75 Song 46 (v131, W151; fixes 525–527) (L15738)
- 525: kept endings by slot bars.
- 526: a new song read first by an unseen judge.
- 527: the form is an aim.

### B.74 27.76 Song 47 (v132, W152; fixes 528, 529, 547–549) (L15740)
- 528: ending classes corrected (Table EQ).
- 529: the 9-syllable / 3-bar rule withdrawn; a line flagged when under a tenth of kept lines take its slot (Table ER).
- 547: unseen judge specified (L2 0.3, eight splits).
- 548: 39 measures.
- 549: measure entry.

### B.75 27.77 Song 47 under v132 (v133, W153; fixes 557–559) (L15742)
- 557: judge beside density peers (bands under 3.5; 3.5–4.5; 4.5–5.5; 5.5+).
- 558: runs from kept lengths.
- 559: Window 152 corrected.

### B.76 27.78 Song 47 closed (v134, W154; fix 571) (L15744)
- 566 and 569 adopted; 571 the song closed.

### B.77 27.79 Song 47 at its orders of record (v135, W155; fix 577) (L15746)
- Orders f3aef1d9679f (main), f3d6f6d9cfbe (control).
- 573: fall back to a fresh line.
- 577: join deaths under two in a thousand; the source may be redrawn twice.

### B.78 27.80 Song 48, The Ratios Hold (v136, W156; fixes 578, 579, 589) (L15748)
- 578: gaps by the slot's rate.
- 579: ending class of the longest lines (class 0: 65%, 51%, 34%).
- 589: the window's last note printed.

### B.79 27.81 Song 48 under v136 (v137, W157; fixes 600–604) (L15750)
- 600: the span first.
- 601: class after span.
- 602: last note by its chord (tonic 39% / 19%).
- 603: leaps in dense lines held to 2%.
- 604: whose cost.

### B.80 27.82 Luthier v1: the model changed (W158; fixes 605–609) (L15752)
- "From this version the paper is Luthier."
- 605: THE SECTION'S TEMPLATE (a bar and the bar four on the same in 20% of pairs, eight on 25%; six onset places in ten shared in 38% / 42%).
- 606: THE SONG'S PALETTE (seven parts kept song to three parts table).
- 607: layout read; the pick is the judge's first among those whose gain is at or over the kept lower quartile.
- 608: baselines.
- 609: NOT ADOPTED (three aims).

### B.81 27.83 (Luthier v2, W159; fixes 630–637) (L15754)
- 630: pick threshold at the median (0.14 bits a bar).
- 631: where a dense line may end (breath medians 21, 18, 12 twelfths).
- 632: the 262 first-verse rule withdrawn for the last note.
- 633–637.

### B.82 27.84 (Luthier v3, W160; fixes 650–660) (L15756)
- 650: THE RIGHT NOTE (ease-probability weight raised to a calibrated power; 89% / 73% targets).
- 651: the song's figures (49%).
- 652: bars whole (81%).
- 653: A LINE WHOLE (entry, span, breath from one kept line).
- 654–660 (660: models printed "they do not yet pick").

### B.83 27.85 (Luthier v4, W161; fixes 680–686) (L15758)
- 680: EVERY BAR WHOLE.
- 681: breath before a copy ≥ 18 twelfths.
- 682: the template exactly.
- 683: repeats held at the kept share; mean ease 3.3–4.3 bits.
- 684, 685 (a fix tested on its kept-only reading; the judge still picks), 686.

### B.84 27.86 A judge from kept songs alone (Luthier v5, W162; fixes 700–705) (L15760)
- 700: pick by the reference reader (13 readings, all within the kept 5th–95th; ease and repeats in the middle half).
- 701–705 (705: "it does not say ... that it is good").

### B.85 27.87 (Luthier v6, W163; fixes 710–718) (L15762)
- 710–714.
- 715: least summed charge; ties within 0.02 broken by nearest the medians.
- 716: a judge is tried before it picks.
- 717: figures whole (56% ± 15).
- 718: the ruler.

### B.86 27.88 (W164; fixes 730–739) (L15764)
- 730: repeats by window (eligibility 0.55–0.93 place).
- 731: entries by stress.
- 732–738.
- 739: nineteen readings printed, not charged.

### B.87 27.89 (W165; fixes 750–755) (L15766)
- 750: kept-bar table.
- 751: DOUBLED ONSET IS A DEATH.
- 752: pick eligibility (run ≤ 10; steps 35–51%; leaps 7–14%; runs of four or more ≤ 12%).
- 753 lexicon; 754 bridge optional; 755 seven stages.

### B.88 27.90 Stage 2a, placement (W166; fixes 760–766) (L15768)
- 760: weighted placement where the draw fails (stressed and unstressed place weights given); death only when the syllables cannot fit on the sixteenth grid.
- 761: no gap of three beats in a short line.
- 762: printed.
- 763: SLOTS IN SECONDS.
- 764, 765.
- 766: placement uncovers the join (212) and chorus-above-verse gates.

### B.89 27.91 Stage 2b (W167; fixes 770–777) (L15770)
- 770: least breath 18 twelfths the floor.
- 771: first onset by stress (stressed 20/42/38; unstressed 43/10/47).
- 772, 773.
- 774: long-note band 0.43–0.65, a reading.
- 775–777.

### B.90 27.92 Stage 2c, the joins (W168; fixes 780–786) (L15772)
- 780: join before a line fitted ahead (least breath; fixed-fixed down to 12 twelfths).
- 781–785.
- 786: stage 2 closed except 744 and 763.

### B.91 27.93 Stage 3, metre as a setting; hymn mode (W169; fixes 790–796) (L15774)
- 790: the engine holds no metre (spec file plus atlas table; the rules listed in bar units).
- 791–792: HYMN MODE (one tune for all stanzas, at most two slurs a line).
- 793–796.

### B.92 27.94 Stage 4, the chord writer (W170; fixes 800–809) (L15776)
- 800–803.
- 804: THE KEY (amends 27.14).
- 805: chromatic setting.
- 807: several chord drafts, the melody engine on each.
- 808: clash rule.
- 809: pick among drafts (a stopgap until stage 7).

### B.93 27.95 Stage 5a, a song from its lyric (W171; fixes 810–820) (L15778)
- 812: kept 4/4 pop table (159 songs).
- 813: bass.
- 814: registers on the tonic (verse tonic to a sixth; chorus a third to a ninth). Replaced by 838.
- 815: checks.
- 816, 817.
- 818: re-singing the line two before it, six in ten (later 0.8, fix 919).
- 819.
- **820: THE SONG FROM ITS LYRIC:** "syllables, slots (763), form, returns, chord drafts and their pick (800-809), melody, key (804), bass, the record and a MIDI file; the same lyric and seed give the same song."

### B.94 27.96 Stage 5b, the band (W172; fixes 821–832) (L15780)
- 821–831 (band, edges, drums, chordal part, harmony voice, break).
- 832: a line's last note leaves the least breath.

### B.95 27.97 Stage 5c (W173; fixes 833–837) (L15782)
- 833: no clash on a held note.
- 834: stressed opening before the bar line one in five.
- 835–837 (836 roughness: "not a test").

### B.96 27.98 Stage 6a, the song's plan (W174; fixes 838–843) (L15784)
- 838: LIFT AND REGISTERS (kept lifts −3, 0, 1, 4, 7 semitones at the 10th–90th; verse floor on the tonic, centre a major third, top a major sixth). A build more than 2 semitones off the plan's chorus-over-verse dies.
- 839: returns lift the longest stressed note.
- 840: title stresses pulled.
- 841: rest, no rule.
- 842: length.
- 843: readings.

### B.97 27.99 Stage 6b (W175; fixes 844–851) (L15786)
- 844: line end (an eighth note at least plus a quarter's rest).
- 846: degree weights by family; blue notes.
- 847: stressed syllable higher.
- 848: melismas after the pick.
- 849.
- 850: title stresses death.
- 851.

### B.98 27.100 to 27.134 (L15788–15856)
- **27.100, Stage 6c (W176; 852–857, L15788):** four parts; a descant (summit ≤ A5 once); one timeline; the lifted note is a held one (856).
- **27.101, Stage 7, the judge (W177; 858–866, L15790):**
  - 858: THE BENCH.
  - 859: the old judge is a gate.
  - 860: THE GATE, joint distance with shrinkage 0.3, nine kept songs in ten within.
  - 861: where kept songs stand.
  - 862.
  - 863: directed readings (low surprise; sure endings).
  - 864, 865.
  - 866: NOT BUILT.
- **27.102 (W178; 867–878, L15792):**
  - 867, 868: DFA scaling.
  - 869: bars a line.
  - 870, 871.
  - **872–874: THE PICK, "the old charge gates first, its least half; then the joint gate; there is no band; ... the pick is the first build past both gates in the order built"** (amends 861 and 863).
  - 875–878.
- **27.103 (W179; 879–884, L15794):** 879 place by weight; 880 step direction; 881 THE WORDS' GATE (under the kept 10th, 0.092, passed over, after the old charge's gate and the joint gate); 882 line sung again; 883, 884. "Outside 4/4 no kept table stands."
- **27.104 (W180; 885–889, L15796):** 885 time by weight (power 2); 886 melismas at line ends (2.9 to 1); 887 last note (later replaced by 899); 888 length; 889 harmony voice fitted.
- **27.105 (W181; 890–898, L15798):** 890 a weak ending, any word; 891 stressed sixteenth charge; 892, 893; 894 one length; 895–898 (898: ONE FIT on the notes as sung).
- **27.106 (W182; 899–903, L15800):** 899 last syllable and rest as a pair; 900; 901 the weak-ending rule retired where kept line ends stand; 902; 903.
- **27.107 (W183; 904–906, L15802):** tables rebuilt; a breath at half a beat.
- **27.108 (W184; 907–912, L15804):** 907 lift within the voice's room, and the key; 908 THE WORDS' FIT GATES AT THE BETTER HALF (at least the median of its song's builds, whole and by length, and no worse than the kept tenth); 909; 910, 911 (876's share 0.09); 912 every kept rhythm.
- **27.109 (W185; 913–915, L15806):** 913 place power 0.75; the words' gate holds a build to its song's median by length and by height, the whole fit only to the kept tenth; 914 the gate reads the song as sung (melismas first); 915.
- **27.110 (W186; 916–917, L15808):** 916 turns stay; **917 THE STANDING TEST** (23 checks on three 4/4 records; sound when no check has all three beyond the kept 10th/90th on one side and no more than two have all three beyond the 25th/75th).
- **27.111 (W187; 918–921, L15810):** 918 turns 62/38; 919 returns keep melismas, re-singing at 0.8; 920 a song aimed at a kept song (later replaced by 944); **921 the rule read on the pools (≥ 90 in 100).**
- **27.112 (W188; 922–923, L15812):** **922 THE PAGE FLOOR** (plainness under the kept 10th, -0.64, passed over; waived if none left; "a floor and not an aim"); 923 figures sung again favoured eightfold.
- **27.113 (W189; 924–927, L15814):** page floor as sung; lift, run and range from the aimed song (superseded by 944).
- **27.114 (W190; 928–930, L15816):** 928 run cap the engine's own; 929 one test on every path; 930 moves fitted (step weight 0.3–6, leap weight 0.3–5, up to six rounds of 80).
- **27.115 (W191; 931–933, L15818):** counts; melismas from the aimed song; the fit bounded by the kept 10th–90th.
- **27.116 (W192; 934–936, L15820):** hold-out song 59; 934 forty builds a round; 935 a line gives way to a short line; 936 the repeated-note weight (0.2–5).
- **27.117 (W193; 937–939, L15822):** two pool figures; 938 a limit; 939 the repeat weight in a line sung again, and the fit as a bisection.
- **27.118 (W194; 940–942, L15824):** ranges by resampling; each weight on its own; melismas carried.
- **27.119 (W195; 943, L15826):** the borrows' fit is "switched off" (pools fall under the soundness standard).
- **27.120 (W196; 944, L15828):** NO SONG IS DRAWN. The range from the words by a ridge regression (twelve predictors), held in the kept 10th–90th. The movement at the kept middle; `movement` may be smooth, leaping or chant. The lift is the kept middle. Repetition "not yet acted on"; borrows 0.8 and 0.
- **27.121 (W197; 945, L15830):** THE LYRIC ROOM check, run when a lyric is locked, with the mouth tests and before any music. Forty quick tunes, no pick. Room (0.12, 0.19, 0.28), contrast (0.34, 0.42, 0.56), rhythm scaling (0.61, 0.66, 0.72). "It advises; it does not refuse a lyric."
- **27.122 (W198; 946–949, L15832):** 947 repeated notes by family (soul and R&B 0.207, country 0.335, others 0.319); 948 room for a copy (twelve redraws at most).
- **27.123 (W199; 950–953, L15834):** **950 THE PEAK planted** (sixty draws at most per chorus line); **951 THE CHOICE** (pick within 2 semitones of the asked range; 872 among those); 952 family middles (k = 5.61); 953 room-file hashes.
- **27.124 (W200; 954–956, L15836):** **954 THE FLOOR** (amends 951): quantiles -6.5, -3.36, -0.3, 3.58, 7.0; the pick is the first in the order built whose range is at least the asking plus the 25th, else the widest. **956 THE CEILING:** commonest-pitch share, kept 90th 0.44 (verses) and 0.474 (choruses); after the page gate a build over either is passed over, waived if none passes. 955 stamps.
- **27.125 (W201; 957, L15838):** part by name. THE VERSE SUNG CLOSER is "not built; LUTHIER\_VERSE\_CLOSER=apart, for trials".
- **27.126 (W202; 958, L15840):** the verse sung closer built (toward 4.59 syllables a bar); can be switched off; second hold-out song 49.
- **27.127 (W203, L15842):** the verse sung closer "off by default" from Luthier v46, used only where the lyric asks; the trial "shares" "is not built".
- **27.128 (W204; 959–963, L15844):** 959 OCTAVE\_GATE; 962 vary\_returns; 960 `loop_less`; 961 `title_stress`; 963 `blue_notes: false`.
- **27.129 (W205, L15846):** "builds nothing into the engine"; three trial switches off and marked failed; rule for trials of a gate (749.179).
- **27.130 (W206, L15848):** "builds nothing"; LUTHIER\_PEAK\_CLIMB trial forms "not built".
- **27.131 (W207; 964, L15850):** OCTAVE\_TAIL shares the ±12 bin (0.611 up, 0.684 down); trial switches off.
- **27.132 (W208, L15852):** "NOTHING BUILT"; all trial switches off.
- **27.133 (W209; 965, L15854):** loop\_less "chance" (loop\_chance table), "Not a default".
- **27.134 (W210; 966–967, L15856):** 966 COPY\_CLASH; 967 MELISMA\_CLEAR "after". "The chosen build is the one v52 would choose from the same builds."

### B.98a 27.11 Harmony Search and Section Contrast (v11) (L15896–15898), placed at the end of the module
- With no chords, eight loop pairs (Window 28; POP909 and McGill pooled), transposed, preferring a chorus loop unlike the verse's. Each candidate reports its loops in Roman numerals.
- Fit term contrast: a chorus ≥ 1 semitone above the verse pays 0, level 0.5, below 1.
- The writer's chords, when given, are used unchanged.
- **Later:** 27.94 chord writer (fix 800 replaces writers/chords.py). Fix 965 (loop\_less chance).

### B.98b 27.12 Form Proposal and Melisma (v12) (L15900–15904)
- Form: intro 4, verse, pre-chorus (default for a modern brief), chorus, verse, pre-chorus, chorus, bridge (optional), final chorus, tag. Checked against bands: first chorus by bar 13–28, two to four choruses, intro four to eight.
- Melisma: after the hook is written one note per syllable, held notes at a cell's end get a two-note turn at Table G rates, more often a step down. "Melisma belongs to the hook."
- **Amended v51, Window 69 (L15904):** the bridge is the verse's length (a ratio outside 0.64–1.25 named); chorus 8 bars; final-chorus kinds; "The bands are descriptive; no timing rule claims a hit."
- **Later melisma:** fix 848 (drawn after the pick from kept quartiles; on a word's last syllable, a note a quarter or more, second note a step below); fix 886 (line-end odds 2.9 to 1); fix 914 (drawn before the words' gate); fixes 919 and 942 (carried on returns); fix 932 (later 944: kept middle); fix 967 (second-note clash, MELISMA\_CLEAR).

### B.99 The latest order the document states (the last words, with lines)
These are the latest statements, quoted or paraphrased from the lines given. Where the document gives no order between two steps, that is said.

1. **Before any music.** 27.121 fix 945 (L15830): when a lyric is locked, "with the mouth tests and before any music", the lyric-room check runs (advisory).
2. **Build.** 27.95 fix 820 (L15778): syllables, slots (763), form, returns, chord drafts and their pick (800–809), melody, key (804), bass, record, MIDI. Same lyric and seed give the same song. 27.94 fix 807: several chord drafts, the melody engine on each.
   - Inside the melody build (rules carried in bar units, 27.93 fix 790, L15774): 653/680 a line in a kept window; 731 stresses on the metre's beats; 771 entry class; 760 weighted placement; 761; 770 least breath; 712/772 a line sung again; 780 a copied line; 751 the deaths; 650 pitch by kept intervals with chord tones on the beats; 730 the pick.
   - Later in 4/4: 879/885/913 place and time by weight; 899/909/915 line ends and breath; 838 register plan and lift; 944 range and movement from the words (with 930/936/941 weight fits); 950 the planted peak; 966 copy clash; 962 vary\_returns; 848/914 melismas drawn before the words' gate; 967 melisma clearance.
3. **Gates, in the order stated:**
   - Old charge's least half (872), then the joint gate (860, 872) (L15792).
   - Then the words' gate (881, 908, 913; L15794, 15804, 15806).
   - Then the page floor (922, L15812).
   - Then the commonest-pitch ceiling "after the page gate" (956, L15836).
   - Also "gates()" refuses an octave leap inside a line in 4/4 (959, L15844); its place in this order is not stated there.
   - `title_stress` refusal when set (961).
   - Plan-deviation death (838) and title-stress death (850) are in the build.
4. **Pick.** 27.124 fix 954 (L15836, amends 951): among builds past every gate, the first in the order built whose range is at least the asking plus the 25th quantile (-3.36); where none is, the widest. (951's rule that "872 decides among builds that meet the asking" is in L15834.)
5. **Standing soundness test after every version.** 917 / 921 (L15808, 15810), with the hold-outs named in 27.116–27.134.

---

## C. Steps the document marks "not built", "ahead", "information only", or switched off

Inside Module 27 (L14558–15905):
- L15329, Table AX "Not built": skip-rate curve, Gauvin 2018 Study 2, a 60 bpm rule, a mind-wandering score, an attention-network parameter.
- L15330 / L15368, Table AX and BA 1.1: registered DU, ledgers, load and flags "print beside it as information"; harmonic precision weighting "report-only".
- L15342–15343, Table AY: the attractor signature "not built"; prestige, conformity, survival/threat, MCI "Not built".
- L15362, Table AZ "Not built": pitch-accent-to-peak, isochrony, "chorus by 30 seconds", chorus-count fatigue penalty, rhyme and diphthong penalties, male and belt vowel tables, a mix threshold.
- L15371, Table BA 2.2: the catalogue flag "information only".
- L15236–15273, Table AU: many lyric yardsticks "nothing — information only".
- L15414, Table BD Parts C and D: "shipped, not run".
- L15632, 27.23: late high-note rule and chord-speeding rule "TESTED AND NOT ADOPTED".
- L15636, 27.24 v83: rhythm floor "WITHDRAWN" for pop, rock and metal.
- L15638, 27.25: late summit "TESTED AND NOT ADOPTED, a second time".
- L15640, 27.26: chorus more predictable than verse "TESTED AND NOT ADOPTED"; metal has no band.
- L15654, 27.33 fix 189: the hymn originality flag "does not run" until exported.
- L15680, 27.46 fix 251: "a proposal from the count; it has not run".
- L15688, 27.50 fix 280: Table B gates "unaudited" until pass rates are printed.
- L15694, 27.53 fix 300: realness "A READING, NOT A LIMIT".
- L15696, 27.54 fix 318: swing "nothing can be counted now".
- L15698, 27.55 fix 328: sixteenths and tempo "a reading only".
- L15716, 27.64 fix 421: fixes 399 and 401 "WITHDRAWN", 343 "a reading".
- L15734, 27.73 fix 520: knobs 455 and 408 "withdrawn".
- L15740, 27.76 fix 529: the 9-syllable / 3-bar rule "withdrawn".
- L15752, 27.82 fix 609: three aims "NOT ADOPTED".
- L15756, 27.84 fix 660: the models "do not yet pick".
- L15790, 27.101 fix 866 "NOT BUILT": a chord judge beyond 809, a kept pop corpus outside 4/4, lyric rules, a second channel for musicians.
- L15826, 27.119 fix 943: borrow fit "switched off" (withdrawn).
- L15828, 27.120: repetition from the words "not yet acted on".
- L15838, 27.125: verse sung closer "not built" (trial).
- L15842, 27.127: verse sung closer "off by default"; the "shares" form "not built".
- L15846, 27.129: "builds nothing"; LUTHIER\_OCTAVE=one, LUTHIER\_TITLE=inside, LUTHIER\_LOOP=gentle off and failed.
- L15848, 27.130: "builds nothing"; LUTHIER\_PEAK\_CLIMB forms "not built".
- L15850, 27.131: LUTHIER\_PEAK\_CLIMB and LUTHIER\_PEAK\_TRIES trial switches off.
- L15852, 27.132: "NOTHING BUILT"; LUTHIER\_BORROW\_KEPT, LUTHIER\_JOIN\_MOVES, LUTHIER\_CHORD\_TIE, LUTHIER\_LINE\_HEIGHTS all off.
- L15854, 27.133: loop chance "Not a default"; LUTHIER\_LOOP=median and =gentle failed.
- L15856, 27.134: LUTHIER\_MELISMA\_CLEAR=1 (the form of 749.224) failed.

In the fix-list windows:
- L4430, Table BT (Window 89), fix 22 "the motif from the title's words", 27.21 (v69): "AHEAD — later songs set the motif by hand".
- L4431, fix 23 "a one-phrase peak", 27.21: "AHEAD — the port waives it; the paper is stricter".
- L4478, fix 74 "merge or split before refusing a refit", 27.20 (5th): "AHEAD — song 30 ran with the refusals".
- L4505, fix 101 "the answer fitted to the room", 27.21 (3rd): "AHEAD — the four answers used fix 90's window unchanged".
- L4506, fix 102 "centres from a designed title", 27.20 (5th): "AHEAD — a hand-picked variant".
- L4403: the definition. "AHEAD means the paper states the rule ahead of the code."
- L4578, Window 90: "Fixes 109–113 are ahead of the code."
- L3779, Window 76: "Module 27's melody search still writes four-beat cells"; the compound path "does not rerun the search's spectral and surprisal pipeline or its archive and spread". Rule V1 as a death is "a switch, off by default".

---

## D. What the fix-list windows add (grep of L3369–12426)

Most hits restate fixes Module 27 already carries. These passages add a status or a stated test:
- L3393 (Window 65): the fixture runs male, and "Module 27.14's key choice is the writer's road".
- L3559 (Window 71, fix 2.1): the kernel placed first, "now does what 27.4 does for a title"; 3,000 candidates needed 27,899 unbuildable attempts before.
- L3603 (Window 72, fix 7): the sung tritone (27.4 amended). Test: B3 → F4 dies in a P song and lives when allowed.
- L3779 (Window 76): see Section C.
- L3893 / 3895 (Window 79): the findings and the build of 27.20 (cells.py; lyric\_section's plan; best\_rhythm).
- L4013 (Window 82 §1): the instrumental line (27.21).
- L4321 (Window 87): "no corpus of instrumental lines stands behind any of 27.21".
- L4327 / L4383 (Window 88): song 20 corrections C1–C6 made in place in 27.20, 27.21 and others, "marked 'corrected in v70'. They change no rule."
- L4405–4506 (Table BT): state per fix. RAN for 27.20 fixes 4, 15, 28 (answered by 40; the upper edge open), 40, 49, 59, 75 (a hand kernel), 85, 89, 99, and for 27.21 fixes 5, 6, 10, 21, 35, 90, 91. AHEAD as listed in Section C.
- L4539 / L4572–4578 (Window 90): fixes 109–113 carried by 27.22; "ahead of the code".
- L4814 (Window 94, fix 132), Test: "every pass-or-fail clause in Module 27 names either the corpus share that obeys it and its fifth-percentile floor, or the design field that declares it; no clause is universal on the engine's say-so."
- L4957–4959 (Window 96): fixes 143 and 145 (27.22, 3rd); fix 144 (27.21, 4th).
- L5162 (Window 100, fix 155), Test: a hymn opening in the most original fifth prints a flag, a plain one none; in pop it weighs nothing in the composite.
- L5408 (Window 104): fix 165 carried by 27.22 amended a fourth time.
- L5633 (Window 108, fix 181), Test: a named return is related by 27.31's test (0.6 / 0.6); stock-span share rises from 9% toward the class figure.
- L5774 (Window 110, fix 195), Test: song 36 rerun, no build dies at 181 where its construction was used; the 8-bar stock share stays at or above 39%.
- L5910 / L6271 (Windows 112, 118), Tests: the instrumental figure unrelated to the vocal hook by 27.31's test; fills two to three beats.
- L7347 (Window 131): tempo-band quartiles moved into 27.56 (fix 334).
- L8752 (Window 152): read with 27.76.
- L9621 (Window 164): the staging rule is in 27.89.
- No passage in these windows was found that amends a Module 27 subsection without that amendment also appearing in Module 27's own text or tables, other than the Table BT state column, the "ahead of the code" note at L4578, and the stated Test lines above.
