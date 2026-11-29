# Research vector 58 (maintainer's P1): the paper's own procedure for writing a melody

29 November 2026. Directed by the maintainer's post headed 16:01 ET, verbatim: "the paper's own procedure for writing a melody, start to finish, as a checklist I can hold my code against: every step, table and gate the paper says a song passes through from locked lyric to melody (Protocol 0b, Windows 19.5 to 19.10, Modules 9, 11, 27, Part XII and XIII, the fix lists that amended them), in the paper's order, each with its section. No judgement of whether a step is right; only what it says and where." And 16:10: "please include Modules 1 to 8 and where each one's code and calibration sits in this repository".

An extraction only, from a MarkItDown copy of `reports/Luthier_v53.docx` (18,315 lines). Line numbers (L) are that copy's. This page is the master checklist in the paper's order. The full extractions, every step with its amendments and latest wording, are in four appendix files in `reports/research_vectors/58_P1/`:

1. `1_workflow_protocol_and_lyric_first_path.md`: the Execution Protocol and Protocol 0b, Parts XI to XV, the Triage Protocol, Module 29, the 84-step workflow and the DU Framework Integration Guide.
2. `2_departure_windows_modules_9_11_23.md`: Windows 19.5 to 19.10, Modules 9, 11 and 23.
3. `3_module_27_melody_search.md`: Module 27 in full, its amendments, the latest order (its B.99), and what is marked not built or ahead.
4. `4_modules_1_8_and_code.md`: Modules 1 to 8, with the repository files and calibrations that implement them.

Where the paper gives two orders for the same steps, both are shown, without choosing.

## The order, from locked lyric to melody

### Stage 0. The runtime contract (Execution Protocol, L105 to 173)

- **0** Truncation check (L107).
- **1a** A lyric received is the seed: read it, suggest a type with evidence, measure every line against the rhythm its words imply; ask Q0, skip Q1 to Q9 (Module 29; L115).
- **2** The Triage Protocol, Q0 then Q1 to Q9 (Module 0 Extension, L12426 to 12641). The one-question rule for this writer: L12442 ("Ask one question at a time") and L3239 ("One question per turn in every mode").
- **3** Route by type: a single type to its template; two equal types to the Hybrid Protocol (Steps 70 to 76); a cycle to Module 26 (L119).
- **4** The full intake for the routed type (L121).
- **Protocol 0b and its amendments** (L147 to 173): the hand-over, and the intake checklist that keeps the writing room closed until each item is answered. In order:
  - the never-say list;
  - the lexicon check;
  - the rhyme readings;
  - the objects;
  - the detail questions;
  - the two times;
  - unknown words;
  - a form option's length and longest line;
  - conflicts, prior art, sticky titles and the commercial profile;
  - the form's summed length;
  - a corpus profile with chosen departures (fix 80, L169).

  The accounting rules follow at L173 (v43, fix 5.7): a hybrid takes the lower per-moment ceiling; a degree Table A requires costs no DU.
- **5** Build in workflow order, at checkpoints (L123):
  - (a) tension, hook and form;
  - (b) harmonic skeleton and departure map;
  - (c) lyric skeleton;
  - (d) melody specification, where Module 27 runs;
  - (e) production notes.

  Consult the DU Framework Integration Guide before Steps 1, 8, 18 and 64.
- **6 and 6a** Account DU at each checkpoint against the type's per-moment ceiling. Keep the session manifest, restated in full every checkpoint turn (L125 to 127).
- **7** The diagnostic (L129):
  - Modules 1 to 8, the drift scans and the checklist items, always ending with Hook Architecture (Steps 64 to 66) and the Sublime (Steps 67 to 69);
  - then the floor on the finished song (Table G; 11.12, 11.13, 11.14).

### Stage 1. The lyric-first path (Module 29, L15944 to 16017), Table K's order (L16006 to 16015)

1. **Read** (29.2, L15952; amended v53, L15954). Sections, title, specific case; the hook section named by rule; the refrain kernel found or locked; Table E on the whole; nothing rewritten.
2. **Suggest** (29.3, L15958). Type from word cues; the writer's answer routes.
3. **Rhythm from the words** (29.4, L15962). Each line's stress walk becomes its rhythm cell. Seventeen amendments (v57 to v66, L15964 to 15996) cover:
   - pickup room and borrowing;
   - strophic aiming;
   - metre as a function and the compound walk;
   - spans decided at intake;
   - joins and breath;
   - additive metres and suites;
   - held hooks;
   - the cell plan;
   - compound holds and the hook syllable;
   - the answer bar;
   - the slot;
   - metre per section;
   - breath in seconds;
   - walking from the last line back;
   - the sung span;
   - aimed notes.
4. **Measure** and **Rank by gain** (29.5, L16000). Coaching by gain with the kernel protected; the writer takes, edits or keeps "as written".
5. **Kernel**: kept by `kernel_of` through every alternative.
6. **Search** (29.6, L16004). "When the lyric is settled, the search brief carries it." Every candidate is built over the lyric's own rhythm, the title line designed as the hook by 27.4, other hook lines two semitones lower, the interval model filling pitches over the chords. Then Module 27's filters, rejection, ranking and floor.
7. **Endings** (L16015, 16017). The real last word of a line takes the rhyme and payload slot.

The workflow's own order is also given: the 84 steps (L16019 on), with the lyric steps 23 to 28 numbered after the lead sheet is frozen at Step 13, while checkpoint (c) puts the lyric before (d). The lyric-first path starts from a settled lyric (L115, 16004).

### Stage 2. The DU Framework Integration Guide's phases (L16023 to 16038), "each before proceeding"

1. Modal home before Step 1 (Window 19.5 §1; L16030).
2. Harmonic vocabulary at Step 8 (19.5 §§2, 5; 19.10 §§2 to 3; L16031).
3. **Melody design** at "Steps 11 to 13 (Key, range, and singability)" (L16032):
   - tessitura by section;
   - the passaggio relationship for the hook;
   - the type's melodic specification table;
   - the convergence rule, "now four checks, adding the DU ceiling check" (19.6 §§2, 3, 4, 7).
4. **Hook architecture** at Step 5 and Step 64 (L16033):
   - metric placement by the type's default;
   - hook degree and contour per the melodic table;
   - total DU at the hook moment against the per-moment ceiling (19.6 §7; 19.7 §1; 19.9 §§2 to 3).
5. Production (Steps 18 to 22; L16034).
6. DU budget assignment (Step 22, Step 75; L16035).
7. **Rhythmic architecture** at Steps 30 to 34 (L16036): the syncopation profile by type, minimum phrase lengths, the congregation ceiling if worship, rhythmic DU against the ceiling (19.7 §§1, 3, 4, 5).
8. Hybrid modal home, Step 71 (L16037).
9. **Final DU audit**, "Step 66 (Prosody audit) / Before notation" (L16038).

Checklist item 260 (L16559): all nine phases done before notation.

### Stage 3. The departure windows as the melody meets them (Windows 19.5 to 19.10, L1128 to 1746)

The full items with their tables and latest wording are in appendix 2. In the paper's order:
- **19.5**: the modal home and the harmonic DU levels 0 to 3.
- **19.6**:
  - §1 the five contour shapes, with DU against the type default;
  - §2 tessitura by section, a tier above the baseline costing 1 DU;
  - §3 the passaggio by type;
  - §4 the three-element convergence rule;
  - §5 leap then step (applied to half the candidates by Module 27's hook order, L14580);
  - §6 antecedent and consequent weight;
  - §7 the type-specific melodic table.
- **19.7**:
  - §1 the hook's metric placement by type;
  - §2 density (sung density bands: floor 2, baseline 3.5 to 7, ceiling 10 notes a bar, L1408);
  - §3 syncopation by type;
  - §4 minimum phrase lengths;
  - §5 the congregation ceiling (binding the hook, not the leader's verse, 27.18 amended v48, L15586).
- **19.8**: instrument density tiers and the dynamic arc.
- **19.9**:
  - the Departure Unit;
  - the equivalence table;
  - ceilings by type;
  - the Tradeoff Rule and its practical test (the hook at or near the per-moment ceiling);
  - Part 3, where the nominal DU governs and registered DU is information only (v52, fix 1.1, L1627);
  - hybrid accounting.
- **19.10**: the payload dimension and the schema discount by type.

### Stage 4. The melody search (Module 27, L14558 to 15905)

27.10's procedure "in the order the program runs it" (L14604 to 14622):
1. **Brief** (L14608).
2. **Generate** (L14610): the hook title-first by 27.4, the verse from the phrase-form model or the hook reduced; n = 3,000 by default.
3. **Filter on Table A** (L14612): the first broken bound kills, with a certificate.
4. **Reject on Table B** (L14614): Modules 1, 4 and 7, the surprisal profile and realness, against the 5th and 95th percentiles of real choruses.
5. **Rank on Table C** (L14616): the weighted composite, fixed and fingerprinted. 27.5 (L14584) gives the composite as 0.15 S_spectral, 0.15 CMP (scaled to 0.6), 0.10 M_horizon, 0.15 constraint fit, 0.20 surprisal and 0.25 realness, with realness capped at the real median of 0.29. Table C (L14658 to 14668) splits the 0.20 into surprisal 0.15 and expectation 0.05.
6. **Report** (L14618).
7. **Floor on Table G** on the finished song (L14620).
8. **By hand**, the same steps (L14622).

The latest order the paper states (appendix 3, B.99):
1. **Before any music:** the lyric-room check, with the mouth tests (fix 945, L15830).
2. **Build:** syllables, slots, form, returns, chord drafts and their pick, melody, key, bass, record (fix 820, L15778). Inside the melody build, the rules carried in bar units (fix 790, L15774): 653/680, 731, 771, 760, 761, 770, 712/772, 780, 751, 650 (pitch by kept intervals, chord tones on beats), 730 (the pick). Then, in 4/4: 879/885/913, 899/909/915, 838 (register plan and lift), 944 (range and movement from the words), 950 (the planted peak), 966, 962, 848/914, 967.
3. **Gates, in the order stated:**
   - the old charge's least half and the joint gate (872, 860; L15792);
   - the words' gate (881, 908, 913);
   - the page floor (922);
   - the commonest-pitch ceiling after the page gate (956).

   The octave gate in 4/4 (959, L15844) has no stated place in that order. Also the `title_stress` refusal (961), and the plan-deviation (838) and title-stress (850) deaths in the build.
4. **Pick:** among builds past every gate, the first in build order whose range is at least the asking plus the 25th quantile; where none is, the widest (fix 954, L15836, amending 951).
5. **The standing soundness test after every version** (917, 921; L15808, 15810).

Appendix 3's section C lists every step the paper marks "not built", "ahead", "information only" or switched off.

### Stage 5. The checks on the written melody

- **Step 13:** hand over with the Melodic Contour Checklist (Part XII, L1994). Items 5 and 6 are struck as rules of movement and replaced by Module 0.4's invariants (Window 196, fix 944, L11703).
- **Step 14:** Modules 1 to 7 on the frozen lead sheet, with gates (L16055): S_spectral ≥ 0.80, B_budget ≥ 0.70, P_payload ≥ 0.65 and CMP_score ≥ 0.65 before proceeding.
- **Step 15:** Characteristic Motion (L16056). If A_approach < 0.60, add step or neighbour approaches; if URLINIE_ABSENT, align the section apexes; CMP_score ≥ 0.65.
- **Step 37** (worship and congregational types): the singability audit before writing (L16078).
- **Steps 64 to 66** (L16153 to 16161):
  - 64, the Hook Specification in four terms;
  - 65, the approach: withheld resolution, elongated approach note, build;
  - 66, the Prosody Audit P1 to P4, "revise before proceeding".
- **Module 23** (L14179 to 14291) and **Module 11**'s melody checks, in appendix 2:
  - 11.2 the voice table (see vector 57);
  - 11.12 the convergence matrix;
  - 11.13 tessitura;
  - 11.21 the plant;
  - 11.23 the attentional ledger, information only.
- **Module 9.12**, the energy arc, and its seven amendments (L12810 to 12822).
- **Part XIII**, section logic (L1996 on): the function and key requirements by section.

### Stage 6. Modules 1 to 8 and their code (appendix 4)

| Module | Spec lines | Code in the repository | Calibration it reads |
|---|---|---|---|
| 1 Spectral | L2047 to 2059; latest wording fix 286 (v108, L15692, 6978 to 6996): a limit, not a gate | `lib/carol/measures.py`: `beta_pitch` (l.59), `s_spectral` (l.70) | `lib/pop/pop_calibration.json`: `cal.beta` p05 to p95 (gate), p25 to p75 (band) |
| 4 Memory Horizon | L2078 to 2088; amended v62 (Window 80, fix 5, L2090): rewards rhythmic uniformity, kept as a floor | `measures.py`: `_cells`, `_match`, `m_horizon` (ll.104 to 135) | `cal.mh.p05` |
| 7 CMP | L2120 to 2134 | `measures.py`: `cmp_score` (ll.76 to 102), weights 0.30, 0.25, 0.25, 0.20 | `cal.cmp.p05` |
| 2, 3, 5, 6, 8 | See appendix 4 | No module code found; appendix 4 names the nearest code and every search term used | — |

**The composite** is computed in `songs/p32/melody_p32.py`, `evaluate` (ll.668 to 725; formula at ll.722 to 723), and copied as `lib/luthier/old_composite.py` (l.55; weights at l.19). As coded:
- 0.25 × realness (capped at `cal.realness.p50`);
- 0.15 each for spectral, CMP (divided by 0.6, capped at 1), fit and surprise;
- 0.10 × memory horizon;
- a fixed 0.05 × 0.5.

That matches Table C (L14660 to 14668), where the 0.05 is the expectation term, and section 3 of `HOW_SONG_32_WAS_MADE.md`. The calibration file `lib/pop/pop_calibration.json` (n 515) holds the keys `cal`, `mu`, `sd`, `real_knn` and `Z`. Appendix 4 tables its percentiles beside the paper's Table B values (L14642 to 14656), which are printed differently, and records where later song scripts (from song 35 and from song 40) changed the CMP scaling and the fit term. The paper's own source files for Table B (`corpus/rejection_floors.json`, `scorer/search/spec.py`, `scorers.memory_horizon`) are not in this repository.

## Notes

- **Source notes:** extraction notes, with the passages read, are at `/home/claude/research_notes/P1 the paper's melody procedure/`.
- **Method:** no web reading; nothing in the paper or the repository was edited; nothing is judged.
