# Luthier v53: the melody's steps, tables and gates in Windows 19.5–19.10, Module 9, Module 11 and Module 23

Source: `Luthier_v53.md` (18,315 lines), in this folder. All line numbers refer to that file. This is an extraction for a checklist. It reports what the document says and where it says it, and does not evaluate it. Short quotations are in quotation marks. Everything else paraphrases the document.

Order: the document's own order (Windows 19.5 to 19.10, lines 1128–1746; Module 9, line 12643; Module 11, line 13260; Module 23, line 14179). Where a later amendment, fix or workflow mapping sits elsewhere in the file, it is listed under the item it changes, with its line. Section 0 first gives the workflow lines that say *when* these items apply, because each item below points back to them.

---

## 0. When these items apply (workflow lines the items refer to)

- **Protocol step 5, "Build in workflow order"** (line 123). Says to consult the DU Framework Integration Guide before Steps 1, 8, 18 and 64. The checkpoints are (a) tension, hook and form; (b) harmonic skeleton and departure map; (c) lyric skeleton; (d) melody specification; (e) production notes. At checkpoint (d), Module 27 runs: write the hook from the title, then generate, filter and score candidates.
- **Protocol 6a, session manifest (v17)** (line 127). Every checkpoint turn ends with the manifest: [Type · DU spent / budget · Checkpoint · Last rule checked], every constraint in force including "the type's Window 19.6–19.7 bands in words", deliberate rule breaks, and open tradeoffs.
- **Protocol step 7, "Run the diagnostic"** (line 129). Always finish with Hook Architecture (Steps 64–66) and the Sublime (Steps 67–69). Then the floor on the finished song (Table G). (v19) The floor also carries the convergence matrix with its L row (11.12), tessitura fatigue (11.13), the borrowing ledger (11.14) and line density against the groove (Window 36), all "information against real-song bands".
- **Protocol step 9, "Deliver"** (line 133). (v20) With the floor, the app returns the energy arc (9.12) and the register audit (9.13). At checkpoint (e) the model quotes both and names any inversion or crowded key bar as information.
- **Three accounting rules (v43, fix 5.7)** (line 173):
  - Hybrid ceilings: a secondary type keeps the primary's total budget and takes the lower of the two per-moment ceilings (example given: N/L, Narrative's 8 with the Lament's 2).
  - Required degrees: landing the hook on a degree Table A requires costs no DU ("a requirement is not a departure"). A degree the type does not require costs as Window 19.9 says.
  - Rule V4 is off for Narrative.
- **DU FRAMEWORK INTEGRATION GUIDE** (lines 16022–16038). It maps each window to a workflow step: "Consult the referenced window at each named step before proceeding."

  | Phase | Step(s) | Action (paraphrase) | Window | Line |
  | --- | --- | --- | --- | --- |
  | Song type selection and modal home | Before Step 1 (or Q2–Q3 in Triage) | assign modal home, record as session parameter before harmonic work; 0-DU baseline | 19.5 §1 | 16030 |
  | Harmonic vocabulary selection | Step 8 | chord skeleton priced in DU vs modal home; native extended voicings 0 DU, departures 1–3; confirm schema discount first | 19.5 §§2, 5; 19.10 §§2–3 | 16031 |
  | Melody design | Steps 11–13 (Key, range, singability) | tessitura by section; passaggio relationship for hook; type melodic spec table; verify three-element convergence rule "(now four checks, adding the DU ceiling check)" | 19.6 §§2, 3, 4, 7 | 16032 |
  | Hook architecture | Step 5; Step 64 | hook metric placement default; hook scale degree and contour per spec table; total DU at hook across all dimensions vs per-moment ceiling | 19.6 §7; 19.7 §1; 19.9 §§2–3 | 16033 |
  | Production specification | Steps 18–22 | signature carrier; density tier per section; dynamic arc; arrangement DU counts against per-moment ceiling | 19.8 §§1–3 | 16034 |
  | DU budget assignment | Step 22 / Step 75 (Hybrid) | per moment, sum harmonic + melodic + rhythmic + arrangement DU; no moment over ceiling; discount before summing; flag surcharges | 19.9 §§2–4; 19.10 §§2–6 | 16035 |
  | Rhythmic architecture | Steps 30–34 | syncopation profile; minimum phrase lengths; congregation ceiling if worship; rhythmic DU vs ceiling | 19.7 §§1, 3, 4, 5 | 16036 |
  | Hybrid modal home | Step 71 | (Window 19.11, outside this extraction) | 19.11 | 16037 |
  | Final DU audit | Step 66 (Prosody audit) / before notation | complete DU audit: every structural moment, all four dimensions, all ceilings, discounts and surcharges | 19.9 §4; 19.10 §6 | 16038 |

- **Step 75, Assign the Departure Budget (HY-6)** (line 16211). For hybrids: apply the schema discount first, sum discounted DUs per structural moment against the primary type's per-moment ceiling (19.9 §3 as revised by 19.10 §3), apply the Tradeoff Rule, add schema-violation surcharges of 1–2 DU, and record DU totals per section and moment.
- **Checklist items that apply these windows**:
  - 74–75 (lines 16332–16333): modal home and schema discount.
  - 103 (line 16361): harmonic DU at the hook against the ceiling, with the Tradeoff Rule.
  - 70 (line 16328): highest notated pitch per section against the 11.2 ceiling.
  - 99 and 101 (lines 16357, 16359): singability. Chorus rhythm locked to the beat with no syncopation. Chorus melody stepwise-dominant, "One leap only — at the declaration's peak word", learnable in two hearings.
  - 203–216 (lines 16497–16510): Module 23.
  - 245–255 (lines 16544–16554): the DU audit at the hook moment.
  - 260–261 (lines 16559–16560): all nine Integration Guide phases done before notation, then a final 1/f channel test.
  - Workflow table row 29, Lead Sheet Octave Verification (line 16070).

---

## 1. WINDOW 19.5: HARMONIC SPECIFICITY (lines 1128–1243; new in v33, line 1132)

**1.1 Modal Assignment Table** (§1, lines 1140–1158). Each type gets a modal home. The mode "is structural, not aesthetic" (line 1142). The modal home sets which chords cost 0 DU.

| Type | Modal home | Line |
| --- | --- | --- |
| Groove | Mixolydian (major); Dorian (minor) | 1147 |
| Lament | Aeolian; no leading tone | 1148 |
| Blues | Mixolydian + blues scale (I7 tonic; ♭3, ♭5) | 1149 |
| Anthem | Ionian | 1150 |
| Narrative | Ionian or Dorian (by Intake N2); Aeolian reserved for unresolved-grief endings | 1151 |
| Love Song | Ionian (longing) or Mixolydian (settled) | 1152 |
| Praise / Thanksgiving | Ionian; Lydian #4 is a 1-DU departure | 1153 |
| Enthronement | Mixolydian or Ionian | 1154 |
| Contemplative | Dorian or Aeolian | 1155 |
| Testimony / Gospel | begins minor (Aeolian or Dorian), shifts to major at the declaration; "A testimony that never shifts mode has not arrived." | 1156 |
| Paradox | Dorian | 1157 |
| Prophetic | Aeolian or Dorian; Ionian needs explicit intake authorization | 1158 |

When it applies: before Step 1 (line 16030); checklist items 74–75 and 245.

**1.2 The Departure Cost Framework** (§2, lines 1160–1172). Four harmonic levels in DU (line 1162). Calibration note: zero = 0, low = 1, medium = 2, high = 3 DU (line 1164).

| DU | Move | Engine rule | Line |
| --- | --- | --- | --- |
| 0 | diatonic chord in modal home (Blues: I7, IV7, V7 in twelve-bar) | "Free. No budget spent." | 1169 |
| 1 | one borrowed chord from parallel mode; secondary dominant (e.g. V/IV) | any moment; "Standard at pre-chorus and bridge." | 1170 |
| 2 | deceptive cadence; secondary dominant to tonic area; parallel-minor lift; Neapolitan | reserve for hooks and structural transitions; must not co-occur with 2-DU melodic or rhythmic spend in types with per-moment ceiling 2 | 1171 |
| 3 | tritone sub; chromatic mediant; modulation to non-parallel key | max-tension moments or Jazz Blues; Tradeoff Rule needs other dimensions at 0–1 DU | 1172 |

When it applies: Step 8 (line 16031). Hook harmony DU is checklist item 247 (line 16546).

**1.3 Voice Leading at Critical Moments** (§3, lines 1174–1192). Three rules are "non-negotiable" at the hook and at structural transitions:
1. Common tones stay (line 1178).
2. Non-common tones move by step; leaps are approached and left by contrary stepwise motion (line 1182).
3. Tendency tones resolve: the leading tone goes up a half step, and a chordal seventh resolves down by step (line 1186).

At the hook and at transitions the chord sheet must name the inversion, which voice carries the resolution, and whether common tones are held (line 1192).

**1.4 The Lament Schema** (§4, lines 1194–1214). The core is i–♭VII–♭VI–V over the bass 1–♭7–♭6–5, ending on a half cadence (line 1200).

| Variant | Progression | DU | Line |
| --- | --- | --- | --- |
| Core | i–♭VII–♭VI–V | 0 | 1207 |
| Suspended (avoids V) | i–♭VII–♭VI–♭VII | 1 | 1208 |
| Extended with iv | i–♭VII–♭VI–iv–V | 1 | 1209 |
| Chromatic descent | i–viio7/♭VII–♭VII–viio7/♭VI–♭VI–V | 2 | 1210 |

Check (line 1214): in a Lament-primary type the schema must hold on V. Resolving to i breaks the non-resolution architecture.

**1.5 Extended Voicing Vocabulary** (§5, lines 1216–1242). Voicings native to the type cost 0 DU, one degree of foreign colour costs 1 DU, and voicings that alter the type's grammar cost 2–3 DU and need intake authorization (line 1220). The per-type table is at lines 1228–1242. These costs accumulate against the per-moment ceiling with melodic and rhythmic DU (line 1220).

---

## 2. WINDOW 19.6: MELODIC CONTOUR AND TESSITURA (lines 1244–1363; new in v34, line 1248)

**2.1 The Five Contour Shapes** (§1, lines 1256–1267). The type-native shape costs 0 DU, an adjacent shape 1 DU, an opposed shape 2 DU (line 1258).

| Shape | DU vs type default | Line |
| --- | --- | --- |
| Ascending arch | 0 for Anthem, Praise, Testimony chorus; 2 for Lament | 1263 |
| Descending | 0 for Lament, Contemplative; 2 for Anthem | 1264 |
| Ascending (rising) | 1 across most types; 0 in Prophetic builds and pre-chorus material | 1265 |
| Wave | 0 for Narrative, Paradox; 1 for Anthem, Praise | 1266 |
| Flat/static | 0 for Contemplative, Groove; 2 for Anthem, Enthronement | 1267 |

**2.2 Tessitura** (§2, lines 1269–1277). Each tier of tessitura above the type's prescribed section baseline costs 1 DU: one tier is 1 DU, two tiers 2 DU. Sustained high tessitura through a full phrase "(without stepwise descent to recover)" costs another 1 DU (line 1273). Tessitura must be specified per section in the chord sheet output, for example "Verse tessitura: mid-range ... Chorus tessitura: upper register, near but not at the top ... on the hook note" (line 1277).

Later notes on this section:
- Line 2206 (corpus finding): the chorus peaks above the verse in 74% of songs (POP909), and in 58% of year-end top-five singles (Window 26). "the build is the common case, not a law."
- Line 2329: the tessitura build is "the common shape, and the correct default, but four in ten of the biggest songs do without it."
- Line 2399: POP909 chorus median +3 semitones over the verse in 79% of songs. The register build is "now a soft term in the search's fit score (27.11)."

**2.3 The Passaggio as an Engine-Level Event** (§3, lines 1279–1299). The break sits about E4–F4 for male voices and A4–B4 for female voices (line 1281). A melody peaking at or just above the passaggio costs 2 melodic DU (line 1283). Per-type specification (lines 1289–1299):
- Lament: approach or cross, by stepwise ascent.
- Groove: stay well below.
- Blues: approach, not systematically cross; the turnaround (bars 9–12) is the highest point.
- Anthem: cross and land in mixed or head voice; cross on the title word.
- Praise: approach on the hook note, may cross on the title's highest syllable, approach in the verse first.
- Enthronement: at or above it throughout the chorus.
- Contemplative: never press toward it.
- Testimony: verse below or around it; the chorus hook crosses upward.
- Paradox: approach at the hook but do not cross.
- Narrative: by story content, specified after the modal home.

**2.4 The Three-Element Convergence Rule** (§4, lines 1301–1316). At the hook's peak syllable three things should align (line 1307):
1. The highest point of local tessitura.
2. An unstable scale degree (6th, 7th or 2nd).
3. Maximum harmonic tension (the half-cadence V for lament; ♭VI or a sus chord for worship; the paradox's unresolved suspended chord).

The same table (lines 1308–1314) defines terms new in v35, each with its own home section:
- hook metric placement (→ 19.7 §1);
- rhythmic density (→ 19.7 §2);
- syncopation profile (→ 19.7 §3);
- minimum phrase length (→ 19.7 §4);
- congregation ceiling, which has three parts (no more than two consecutive sixteenth figures; no more than one syncopated hit per two bars in the hook phrase; no leap larger than a sixth except the octave) (→ 19.7 §5);
- signature carrier (→ 19.8 §1);
- instrument density tier, T1–T4 (→ 19.8 §2).

**Application, the four checks** (line 1316). When generating the hook phrase, check:
1. Is the peak syllable at the top of local tessitura?
2. Is it on degree 6, 7 or 2?
3. Is the harmony at maximum tension for the phrase?
4. Is total DU across the three dimensions within the type's per-moment ceiling (19.9 §3)?

"If yes to all four, proceed. If no to any one, adjust before generating the full phrase."

When it applies: Steps 11–13, "now four checks" (line 16032). The measured version is Module 11.12 (section 4.9 below). In Module 11.12 the unstable degree is defined as 2, 4, 6 or 7 (line 13383).

**2.5 The Leap-Then-Step Law** (§5, lines 1318–1328). A leap of a fourth or less costs 1 DU, a leap of a fifth or larger 2 DU. The stepwise descent after it recovers to 0 (line 1322). The prescribed hook shape (line 1326): approach note on or near the tonic, then an ascending leap of a fifth or more, then the peak syllable (unstable degree, upper tessitura), then stepwise descent, landing on a stable degree (1, 3 or 5). This applies most strongly to Anthem, Praise, Enthronement and the Testimony chorus. It is modified for Lament (stepwise ascent, no leap) and Groove (leaps of a fourth or less, staying low) (line 1328).

Later modifications:
- Line 2312: the leap rule is "a tendency hits favor, not a law any line obeys". Hits reach the peak by a leap of a fourth or more 40% of the time, against 32% for other songs.
- Line 14580 (Module 27 hook order, revised in v7 to Window 25): "The leap rule of Window 19.6 §5 is applied to half the candidates". Reason given: real lines reach their peak by a leap of a fourth or more 36% of the time (40% in hits), and a forced leap onto a held top note halved realness.

**2.6 Antecedent-Consequent Phrase Weight** (§6, lines 1330–1342). The consequent carries the higher per-moment DU spend. The antecedent stays 1–2 DU below the ceiling. "A consequent that does not exceed the antecedent's DU spend has not delivered its function" (line 1332). Per type (lines 1337–1342):
- Lament: the antecedent carries the weight, and the consequent never peaks above it.
- Anthem, Testimony, and the Praise, Thanksgiving and Enthronement worship subtypes: the consequent carries the weight.
- Groove and Contemplative: balanced.
- Paradox: equivalent weight; avoid a higher consequent peak.

**2.7 Type-Specific Melodic Specification Table** (§7, lines 1344–1362). Six parameters per type: hook contour, tessitura verse/chorus, passaggio, hook scale degree, leap profile, melodic DU at the hook. Verses and secondary hooks are derived "by reduction" (line 1346).

| Type | Hook degree | Leap profile | Melodic DU at hook | Line |
| --- | --- | --- | --- | --- |
| Groove | 5th or root | ≤3rd | 1 | 1351 |
| Lament | 6th or 7th | stepwise ascent only | 1–2 | 1352 |
| Blues | 3rd (blue) or 5th at A; 6th or root at B | ≤4th at A; ≥5th at B peak | 2 at B | 1353 |
| Anthem | root or 5th (after 7 or 2 approach) | ≥5th leap, then step down | 2 | 1354 |
| Narrative | 6th or 7th at the interpretive line | step in verse, leap at declaration | 2 | 1355 |
| Love Song | 3rd or 5th | ≤5th | 1 | 1356 |
| Praise / Thanksgiving | 5th or 8th | ≥5th | 2 | 1357 |
| Enthronement | 5th or root | steps and 4ths; octave permitted | 2 | 1358 |
| Contemplative | root or 3rd | stepwise; ≤3rd | 0–1 | 1359 |
| Testimony / Gospel | 5th or 8th at declaration; 6th or 7th in confessional verse | ≥5th at declaration | 2 | 1360 |
| Paradox | 2nd or 7th | ≤4th | 2 | 1361 |
| Prophetic | 5th or root | ≥5th | 2 | 1362 |

Tessitura verse/chorus and passaggio columns are as printed at lines 1351–1362.

When it applies: Steps 11–13 and Step 5 / Step 64 (lines 16032–16033). Checklist item 248: melodic DU at the hook from this table, with "Contour, tessitura tier, passaggio relationship, leap size all accounted" (line 16547). Line 173 (v43, fix 5.7): a hook degree that Table A requires costs no DU.

---

## 3. WINDOW 19.7: RHYTHMIC ARCHITECTURE (lines 1364–1477; new in v35, line 1368)

**3.1 Hook Metric Placement** (§1, lines 1378–1398). Downbeat costs 0 DU, displaced 1 DU, syncopated 2 DU (line 1380). A departure from the type's default is charged against the per-moment ceiling (line 1382).

| Type | Default placement | DU at default | Line |
| --- | --- | --- | --- |
| Groove | beat 2 or "and" of 2 | 0 (schema discount) | 1387 |
| Lament | downbeat or beat 2 | 0 | 1388 |
| Blues | downbeat of bar 1 (A), bar 9 (B) | 0 | 1389 |
| Anthem | downbeat of chorus | 0 | 1390 |
| Narrative | downbeat of interpretive line | 0 | 1391 |
| Love Song | "and" of 2 or beat 4 | 0 (discount) | 1392 |
| Praise / Thanksgiving | downbeat | 0 | 1393 |
| Enthronement | downbeat | 0 | 1394 |
| Contemplative | beat 3 or "and" of 3 | 0 (discount) | 1395 |
| Testimony / Gospel | "and" of 2 at verse; downbeat at declaration | 0 each | 1396 |
| Paradox | "and" of 2 or beat 4 | 1 | 1397 |
| Prophetic | downbeat | 0 | 1398 |

Departure costs are in the last column of each row (for example, Anthem displaced 1, syncopated 2; Paradox on-beat 2).

**3.2 Rhythmic Density as a Departure Variable** (§2, lines 1400–1422). Baseline is 0 DU, one tier above 1 DU, two tiers 2 DU. Density needing individual precision from an untrained singer is 3 DU and violates the congregation ceiling in worship (line 1402). The calibration note (line 1404) reads: expected density 0; one syncopated hit per phrase 1; consistent syncopation or displaced hook 2; compound meter shift or polyrhythm 3. Low density costs 0 DU (line 1406). The per-type table (lines 1412–1422) gives baseline, ceiling and floor in words.

Amendment inside the section, **"Sung density (v6)"** (line 1408). The melody search uses sung-resolution bands by default: "floor 2, baseline 3.5–7, ceiling 10 notes per bar". The type's relative ordering is kept as a shift within the band, and table words are read relative to genre. Line 2206 says the same: density words are relative to the type's genre, "not as absolute counts".

**3.3 Syncopation Profile by Type** (§3, lines 1424–1442). One syncopated hit per phrase is 1 DU, consistent syncopation 2 DU, compound displacement or polyrhythm 3 DU (line 1426). DU at the type's profile is 0 for every type, after the discount for Groove, Blues and Testimony. The "Exceeds Profile When" column (lines 1431–1442) gives the costs. Examples: Lament phrase-level syncopation 1, heavy 2; Anthem chorus-hook syncopation 1–2; Contemplative any syncopated hit in the hook phrase 1.

Later amendment, **27.18 amended (v48, fixes 3.1–3.3)** (line 15586). Each type with a syncopation band has a feel in the walk: B push p 0.8; V lean 0.5; W lean 0.45 in verse; A lean 0.4 in verse; T push 0.6; G push 0.7; PR lean 0.4. Narrative, lament, paradox, folk ballad and hymn "walk straight" and their band is a tolerance.

**3.4 Minimum Phrase Lengths** (§4, lines 1444–1462). A phrase shorter than the minimum is truncated, and one longer than double the minimum "risk[s] losing the thread" (line 1446).

| Type | Minimum (bars) | Recommended (bars) |
| --- | --- | --- |
| Contemplative | 8 | 8–16 |
| Blues | 4 (A), 4 (B) | 4 each |
| Praise | 4 | 4 |
| Prophetic | 4 | 4 |
| Every other type | 4 | 4–8 |

The table is at lines 1451–1462.

**3.5 The Congregation Ceiling** (§5, lines 1464–1476). It applies to all worship types when sung by an untrained congregation, and is "effectively 1 rhythmic DU maximum in the melodic line" (line 1466).
- **Density ceiling**: no more than two consecutive sixteenth-note figures (line 1468).
- **Syncopation ceiling**: no more than one syncopated hit per two bars in the primary hook phrase (line 1470).
- **Interval ceiling**: steps, 3rds, 4ths, 5ths and octaves cost 0 DU; 6ths cost 1 melodic DU; a 7th or larger costs 2–3 DU and is reserved for following a trained lead (line 1472).

Scope (line 1476): all worship types (Praise, Enthronement, Contemplative, Thanksgiving, Devotional, Ascent) and the worship section of T/W. Not Testimony/Gospel performance contexts.

Later amendments:
- **27.18 amended (v48)** (line 15586): "The congregation ceiling (Window 19.7 §5) binds the hook — the section the congregation sings — not the leader's verse." The same is in the v48 changelog (line 255).
- Implemented as search constraints `congregation_interval / _syncopation / _16ths` (line 14681).
- **11.2 amended (v49, Window 67)** (line 13288): the singability thresholds (interval cap, syncopation ceiling, phrase length of 19.7 §5) are labelled a practitioner heuristic: "No study quantifies what a crowd can sing." The same label is at line 15328 (Table AX row).

When it applies: Steps 30–34 (line 16036). Checklist item 249, rhythmic DU at the hook = placement DU + syncopation DU (line 16548). Checklist item 255, congregation ceiling for worship types only (line 16554).

---

## 4. WINDOW 19.8: ARRANGEMENT AND TEXTURE (lines 1478–1565; new in v35, line 1482)

This window is production. It gates the melody only through arrangement DU at the hook (checklist item 250, line 16549).
- **Signature Carrier by Type** (§1, lines 1492–1508). For example, Narrative and Prophetic: the lead vocal (lines 1501, 1508); Anthem: ensemble vocals or massed choir (line 1500).
- **Four Density Tiers** (§2, lines 1510–1522). T1 1–2 instruments, T2 3–4, T3 5–7, T4 8+. One tier above the type's baseline costs 1 arrangement DU against the per-moment ceiling (line 1512).
- **Density Arc per type** (lines 1526–1540). Tiers for intro, verse, pre-chorus, chorus, bridge and final section.
- **Dynamic Arc Prescription** (§3, lines 1542–1564). Each type's arc is the 0-DU baseline, and deliberate violation at a structural moment costs 1–2 DU (line 1544). Per-type arcs are at lines 1546–1564. Anthem: "Plan the final chorus DU total before writing it" (line 1552).

When it applies: Steps 18–22 (line 16034).

---

## 5. WINDOW 19.9: THE UNIFIED DEPARTURE BUDGET (lines 1566–1637)

**5.1 The Departure Unit** (§1, lines 1576–1580). 1 DU is one standard prediction violation in one dimension. The anchor is one borrowed chord, which is equivalent to one syncopated hit per phrase.

**5.2 Cross-Dimensional Equivalence Table** (§2, lines 1582–1592). Melodic column:
- 0 DU: stepwise; stable degree (1, 3, 5); mid tessitura (line 1589).
- 1 DU: leap of a fourth or less; hook on degree 2; or tessitura one tier above the section baseline (line 1590).
- 2 DU: hook on degree 6 or 7; ascending leap of a fifth or more; passaggio crossing at the hook (line 1591).
- 3 DU: peak well above the passaggio; sustained high tessitura through a full phrase; leap larger than an octave (line 1592).

The harmonic and rhythmic columns are on the same lines.

**5.3 Budget Ceilings by Song Type** (§3, lines 1594–1615).

| Type | Total DU | Per-moment ceiling |
| --- | --- | --- |
| Contemplative Worship | 4 | 2 |
| Groove | 5 | 2 |
| Enthronement Worship | 5 | 2 |
| Lament | 6 | 2 |
| Praise / Thanksgiving | 6 | 3 |
| Blues | 6 | 3 |
| Love Song | 7 | 3 |
| Testimony / Gospel | 7 | 3 |
| Anthem | 8 | 3 |
| Narrative | 8 | 4 |
| Paradox | 9 | 4 |

The table is at lines 1603–1613. The effective headroom for discounted types is in 19.10 §3 (line 1596). The Lament note is at line 1615.

Hybrid rule (v43, fix 5.7, line 173): the lower of the two per-moment ceilings governs.

The per-moment ceilings as the ledger code reads them (line 15319, Table AX): W-contemplative 2, G 2, L 2, W-praise 3, B 3, V 3, T 3, A 3, N 4, P 4.

**5.4 The Tradeoff Rule** (§4, lines 1617–1627).
- Part 1, inverse weighting (line 1621): a phrase spending 3 harmonic DU should spend 0–1 rhythmic and 0–1 melodic.
- Part 2, perceptual justification (line 1623).
- **Practical test** (line 1625): at the hook, total DU across dimensions "should be at or near the per-moment ceiling". Verse and pre-chorus spend below it. A song that never approaches the ceiling "has not deployed its payload", and one that consistently exceeds it "has pushed past the 1/f boundary".
- **Part 3, Precision (v49, Window 67)** (line 1627). Registered DU is nominal DU × precision (0.4–1.0), and precision is read from the trailing entropy of the previous 8 notes or 4 chords (1.0 at corpus p10, 0.4 at p90). Module 11.23 prices every bar both ways. Harmonic departures run on two ledgers (structural keeps; orienting declines over repeats). Intensity and timbre departures are not discounted. Gold et al. (2023) add a liking ceiling.

**Amendment v52, fix 1.1** (in place at line 1627; source Window 70 §1.1, line 3523; fix table line 15368). "The NOMINAL DU against the type's per-moment ceiling remains the governing rule". Registered DU "can never exceed nominal". A ceiling read in registered units would loosen the budget by up to 2.5×. "The practical test is unchanged — the hook's nominal spend approaches the ceiling — and the registered spend is printed beside it as information ... which moves no rank." Window 70 also records: "'unspent' moves no rank; harmonic precision weighting stays report-only until the chord interaction's sign is replicated" (line 3523).

**5.5 DU Accounting in the Hybrid Protocol** (§5, lines 1629–1637).
- Additive: each type keeps its budget; same-dimension spending adds against the per-moment ceiling (line 1633).
- Compression: the combined budget is the primary's total, 60–70% primary and 30–40% secondary, tracked against the primary's ceiling (line 1635).
- Transfer: the budget resets at the transition, and the transition moment is budgeted as a 2–3 DU event (line 1637).

When it applies:
- Step 5 / Step 64, hook DU across dimensions (line 16033).
- Step 22 / Step 75, the audit (lines 16035, 16211).
- Step 66 / before notation, the final DU audit (line 16038).
- Checklist items 251–253 (lines 16550–16552):
  - 251: the sum of items 247–250 is at or under the ceiling.
  - 252: no two dimensions spend 2+ DU at once unless the ceiling permits.
  - 253: the total budget is not exceeded across the song.

---

## 6. WINDOW 19.10: THE SCHEMA DISCOUNT (lines 1639–1745)

**6.1 The Payload Dimension** (§1, lines 1657–1663). The dimension "whose removal kills the type" (line 1661). Anthem, Narrative, Love Song and Prophetic have no single payload dimension and get no discount (line 1663).

**6.2 The Schema Discount Table** (§2, lines 1665–1684). The discount applies only within the schema, and moves past the schema boundary revert to full cost (line 1669).

| Type | Payload | Discount | Discount ends when | Line |
| --- | --- | --- | --- | --- |
| Groove | Rhythmic | 1 DU off native syncopation | syncopation exceeds profile | 1674 |
| Lament | Harmonic | 1 DU off Aeolian schema moves | full cadence to i (costs 2) | 1675 |
| Blues | Harmonic | 1 DU off I7/IV7/V7 in twelve-bar | leaves twelve-bar or Blues language | 1676 |
| Enthronement | Dynamic/Arrangement | 1 DU off sustained high plateau | diminuendo below plateau | 1677 |
| Paradox | Harmonic | 1 DU off sustained unresolved dissonance in Dorian/Aeolian | resolution to stable tonic (costs 2) | 1678 |
| Contemplative | Dynamic/Arrangement | 1 DU off low plateau and sparse texture | crescendo or density increase | 1679 |
| Testimony / Gospel | Structural | 1 DU off ascending arch and vamp | premature plateau or descending arch before declaration | 1680 |
| Anthem, Narrative, Love Song, Praise / Thanksgiving | none | full DU table | — | 1681–1684 |

Note on the table: Praise / Thanksgiving appears in the no-discount rows (line 1684), but §1 (line 1663) lists only Anthem, Narrative, Love Song and Prophetic as no-discount types. Prophetic has no row in the table.

**6.3 Revised Budget Ceilings** (§3, lines 1686–1703). The per-moment ceiling is read after the discount (line 1690). Remaining headroom for other dimensions at the hook (lines 1697–1703):

| Type | Ceiling | Remaining for other dimensions |
| --- | --- | --- |
| Groove | 2 | 2 (harmonic + melodic) |
| Lament | 2 | 2 (melodic + rhythmic) |
| Blues | 3 | 3 (melodic + rhythmic) |
| Enthronement | 2 | 2 (harmonic + melodic) |
| Paradox | 4 | 4 (melodic + rhythmic) |
| Contemplative | 2 | 2 (harmonic + melodic) |
| Testimony / Gospel | 3 | 3 (harmonic + melodic) |

**6.4 Discount and the Tradeoff Rule** (§4, lines 1705–1711). The discount "redefines zero for the payload dimension" (line 1711). Moves beyond the schema still trigger the Tradeoff Rule. Example: a deceptive cadence in a Lament still costs 2 DU (line 1709).

**6.5 Schema Discount in Hybrid Songs** (§5, lines 1713–1726). The discount goes to the primary type's payload dimension only, except in a Distortion architecture. The pair table (G/P, L/A, N/L, T/W, B/R) is at lines 1722–1726.

**6.6 The Reverse: Schema Violation Costs Extra** (§6, lines 1728–1743). Surcharge examples (lines 1737–1741):

| Move | Type | Effective DU |
| --- | --- | --- |
| Full cadence to tonic | Lament | 2 |
| On-beat, rhythmically simple melody throughout | Groove | 1 |
| Resolution of dominant-seventh tonic to I | Blues | 1–2 |
| Diminuendo to near-silence at climax | Enthronement | 3 |
| Resolution of all tension at the bridge | Paradox | 2 |

Prescription (line 1743): "before writing the hook, identify any move that directly contradicts the type's defining schema" and add 1–2 DU before evaluating against the ceiling. "it is never free."

When it applies:
- Step 8 (line 16031) and Step 22 / Step 75 (lines 16035, 16211).
- Final audit (line 16038).
- Checklist items 246 (discount identified), 247 (applied to hook harmony) and 254 (surcharges budgeted) (lines 16545, 16546, 16553).

---

## 7. MODULE 9: PRODUCTION SPECIFICATION (lines 12643–12855), the sections that touch or gate the melody

- **Principle 10 statement** (line 12651). Sparse instrumentation with the minor verse; full band at the chorus convergence; the bridge "sonically naked"; "The approach must be near silence."
- **9.2 Microtiming** (lines 12657–12673). Melody (vocal lead) +8 to +12 ticks behind the beat (about 14 ms), bass −3 ticks ahead (lines 12661–12662). "Never remove this offset" (line 12671). The groove note (v25) is about the drums (line 12673).
- **9.3 Velocity by section** (lines 12675–12685): Verse 1 52, Pre-Chorus 62, Chorus 76, Bridge 44, Approach 30, Final Chorus 90, Tag 46.
- **9.4 Articulation by section** (lines 12687–12697): Verse 74%, Pre 82%, Chorus 88%, Bridge 80%, Approach 70%, Final Chorus 92%. **Convergence tone 96–97%, "Always maximum hold regardless of section"** (line 12697). Checklist item 45 (line 16303) states the same: "Convergence tone held at 96–97% of duration, minimum 2 full bars."
- **9.5 Continuous controllers** (line 12701). CC11 phrase breathing; CC1 vibrato onset delayed, ramped over the first quarter of the held note; pitch bend on the structural tone scoops 100–120 cents flat and resolves over the first third.
- **9.6 Instrument Selection** (lines 12703–12715). Rule 1: the lead melodic instrument must be breath-driven, wood- or string-resonant; Choir Aahs, Synth Voice, Voice Oohs and pads are prohibited as lead. Rule 2: an organic double at velocity −18, articulation 70% (line 12707).
- **9.7 The Rubato Budget (v17)** (lines 12717–12735). Envelope bounded 0.80–1.15 (line 12721).
  - Phrase arch ±1%.
  - Phrase-final lengthening up to +2.5%.
  - **Breath: the beat before a HOLD and the HOLD beat, +5% (×1.2 in the final chorus)** (line 12727).
  - Push −1.5% into the chorus.
  - Final ritardando to 0.88.
  - Groove cap 1.2% (lines 12725–12730).
- **9.8 Entry/Exit Map** (lines 12737–12747). The Melody is ON in every section except the Approach (line 12745).
- **9.9 Drift Patterns** (lines 12749–12761). Those that touch the melody:
  - SYNTHETIC_LEAD_PATCH (line 12754).
  - QUANTIZED_GRID: MELODY_LAG +9 ticks (line 12755).
  - VIBRATO_ONSET_ERROR (line 12756).
  - APPROACH_FILLED (line 12759).
  - **CONVERGENCE_RUSHED: "Minimum 2 full bars; final chorus: 3 bars"** (line 12760).
- **9.10 Bass Line as Melodic Agent** (lines 12763–12773). Give the bass the melodic role in bars where the vocal is most static. "A chromatic descent of 3–4 semitones beneath a held convergence tone" is to be notated explicitly. If Module 7 returns URLINIE_ABSENT for the vocal, run Urlinie analysis on the bass (line 12773). Checklist item 82 (line 16340): a chromatic bass descent under the convergence hold, minimum 3 semitones.
- **9.11 Timbral Arc** (lines 12775–12790). Zones Intimate / Convergent / Exposed / Maximum per section, specified before building the MIDI (line 12790).

**7.1 9.12 The Energy Arc (v20)** (lines 12792–12808). For every form section the module measures:
- tracks sounding;
- onsets per bar;
- mean velocity;
- drum onsets;
- pitch span;
- **melody notes per bar, melody median pitch**;
- chord changes per bar;
- a 0–1 composite, the rank-average of density, velocity, tracks, drums and **melody tessitura**.

It then checks (line 12794):
- the verse-to-chorus lift against Window 38's bands;
- the inversions: a pre-chorus denser, louder or fuller than its chorus; a bridge as full as the final chorus; a final chorus no more energetic than the first; a first chorus no more energetic than the first verse;
- the flatline: every chorus within 5%.

The lift is "a band to stand inside", and the inversions are reported "and never enforced" (line 12796). Table (lines 12798–12808, the same as Table P at lines 14852–14864):
- Onsets × median 1.082 (middle half 0.972–1.364).
- **Melody median pitch Δ median 0.0 (middle half −3.0 to 1.0), chorus higher in 31%**, AUC 0.504.
- Flag: "a chorus below its verse is an inversion".
- Pre-chorus inversion flagged; a bridge as full as the final flagged; flatline flagged.

Amendments, in order:
1. **v49, Window 67, "the arc as change"** (line 12810). Module 11.23 re-reads the curve as the magnitude of change between adjacent sections; thinning and silence count as contrast; the breakdown → build pattern is named; the beat rate is read against the 1–2 Hz band. One or two full dropouts a song is a heuristic default. 12–20 Hz amplitude modulation is not added.
2. **v51, Window 69, "the return"** (line 12812). The flatline flag is satisfied by ONE change on a return: energy, **register ("the melody's median two semitones or more")** or length, "with the hook itself verbatim". The flag reports which changed. Two to six choruses carry no fatigue penalty. The same statement is in the Table AZ row at line 15360, which lists "energy, register, voices or length".
3. **v54, Window 72, fix 11, "the arc under 9-R"** (line 12814). When 9-R is engaged, density is sounding time (note-beats per bar), and the distortion level is a term of the composite.
4. **v63, Window 81, fix 5, "a build is read by where it arrives"** (line 12816). The first and last quarter of each section are measured. A section whose end sits 0.2 above its start, or that is marked `build: true`, is a BUILD and reads its END as its level.
5. **v64, Window 82, fix 6, "a flat arc reads flat"** (line 12818). Normalisation spans at least a floor per measure: density 4, velocity 16, tracks 3, drum_density 4, **mel_tess 7**, distortion 0.5. Corrected in v70: song 20's readings ran 0.22 to 0.85.
6. **v69, Window 87, fixes 48, 41, 27, 11, 60, 52, 87** (line 12820). The pipeline reading: the band's onset events **"(the voice and a backing voice left out ...)"**, mean velocity and tracks sounding, normalised with v64's floor spans (events 4, velocity 16, tracks 3), the three averaged, and a build read by where it arrives.
   - Events are counted per four beats (48).
   - A sixteenth groove is counted in eighth-note windows, ghost notes are left out, and a key change is credited as a lift (41).
   - The instrumental lead counts as band (27, 35).
   - Loudness, register and sustain is "stated, not yet run" (11).
   - A designed DROP flag is checked to read below its neighbours (60).
   - Stop and cut bars are left out of the reading (52, 87).
7. **v78, Window 96, fixes 141 and 142** (line 12822). 9.12 is read from the song's record before humanizing (141). Layers are summed by loudness, and "adding a layer at any velocity never lowers a section's reading" (142). Fix table: lines 4955–4956; test: line 4935.
8. **Fix 903, "The last chorus as kept songs lift it"** (v196 = Luthier v25, Window 182; lines 10864–10868, 10888–10890; restated in 27.106, line 15800). "Module 9.12 stands, read as kept songs meet it: the last chorus, with any tag after it, at least as long as the first ... No level is raised" (line 10868). Test: the last chorus with its tag is at least as long as the first (line 10890). Earlier context, Window 181, 749.75 (lines 10759–10761): "Module 9.12 stands as the writer's rule against a kept figure that does not support it".

Other references:
- Line 13350 (11.9, eighth amendment): "9.12's reading of stops and anchors is pass 5's."
- 9-M (line 13023): the arc is read on 9-M.5's section energies, and the breakdown is marked as the peak.

When it applies: returned with the floor and quoted at checkpoint (e) (line 133). It also feeds 11.15's DROP (line 13425) and 11.16's rise into the final chorus (line 13435).

**7.2 9.13 Register Collision (v20)** (lines 12824–12832). For every bar where the guide vocal sings, the vocal's band is its lowest to highest note. The collision share is the non-vocal pitched notes inside that band divided by all non-vocal pitched notes, reported per section with the worst bar. Checked at the convergence ★, payload ◆ and HOLD bars: "more than 25% inside the band is crowded at the peak". The demo re-voices keys above the vocal's top note as one long chord and drops the pad on key bars. This is Table Q (line 12828).

**7.3 9.14 Voice Leading by Perceptual Principle (v26)** (lines 12834–12848). These are the demo keys' and pad's costs: common tone −1.0; 1.0 per semitone; parallel 5th or octave 6.0; crossing 8.0; unison 8.0; leap over an octave 6.0; low-interval limit 4.0. The keys F3–C6 and pad C4–G5, and a voicing spans at most a 12th. The 9.13 lift above the vocal on key bars is a per-bar floor inside the search (lines 12838, 12848).

**7.4 9.15 1/f Fluctuation** (lines 12850–12854). Performance deviations, including the guide vocal's, come from a long-range-correlated series at α = 0.75 (velocity 3, timing 2 ticks, capped ±4). "it carries no weight in the search" (line 12854).

---

## 8. MODULE 11: LILYPOND NOTATION TECHNICAL SPECIFICATION (lines 13260–13491), the sections that state a melody step or check

**8.1 Principle 12** (line 13266). "A lead sheet with notes outside the singable vocal range has failed".

**8.2 11.1 The Relative Mode Octave Rule** (line 13270). HARD RULE: vocal melody is written with `\relative c'`, never `\relative c''`.

**8.3 11.2 Vocal Range Ceilings by Genre** (lines 13272–13286). The voice table as printed:

| Row | Floor | Ceiling | Final chorus may touch | Crosses break | Line |
| --- | --- | --- | --- | --- | --- |
| male | E3 | F#4 | G4 | yes | 13276 |
| female | A3 | B4 | C5 | yes | 13277 |
| male worship | E3 | G4 | A4 | yes | 13278 |
| female worship | A3 | C5 | D5 | yes | 13279 |
| male gospel | E3 | A4 | B4 | yes | 13280 |
| female gospel | A3 | D5 | E5 | yes | 13281 |
| anthemic (notes: "rock anthem (male)") | E3 | G4 | A4 | yes | 13282 |
| congregational | C3 | E4 | E4 | no (labelled practitioner heuristic, Window 67) | 13283 |
| bass | B2 | C4 | D4 | yes | 13284 |

The same rows in MIDI numbers are in the fix table at line 15303:
- male 52–66, break 64, final 67;
- female 57–71, break 69, final 72;
- male_worship 52–67, final 69;
- female_worship 57–72, final 74;
- male_gospel 52–69, final 71;
- female_gospel 57–74, final 76;
- anthemic 52–67, final 69;
- congregational 48–64, does not cross;
- bass 47–60, break 57, final 62;
- second_low 52–59, does not cross.

**v48 (fix 1.2)** (line 13286). One table, `scorer/search/constraints.VOICE`, serves the melody search (Table A's tessitura and passaggio), Module 27.14's key choice and the documents' range check (Rule 11.3). Every row's ceiling sits at least a whole step past its break, and the final chorus may touch one step higher. "A type whose hook must cross on a row that cannot (the congregation's) is said at the contract, with the rows that can, and refused in the search." The old genre rows (rock raw E3–E4, country E3–D4) remain as 'calibration' choices only.

Amendments, in order:
1. **v49, Window 67** (line 13288). The congregational row's thresholds are labelled a heuristic. What the evidence does support for the room (a boundary-marked, exactly repeated chorus with downbeat entries; a bar of groove or a pickup stating the tempo; the leader in chest voice with clear consonants; melismas leader-only) is reported by 11.23.
2. **v51, Window 69, "vowels by pitch"** (line 13290). Female rows carry vowel bands: degrade from MIDI 72 (C5), converge from 78. The alignment check names a close vowel sustained at or above C5 on a female row, "and nothing dies". No male table is used.
3. **v57, Window 75, fix 7** (line 13292). The rows are named apart: 'gospel lead (male)', 'gospel lead (female)', 'rock anthem (male), E3–G4 (A4 in the final chorus)'. The CONTRACT proposes the row from type, sound and voice answer (POST /contract/voice):
   - Anthem type or rock/anthem sound with a male voice → rock anthem;
   - Testimony or gospel sound → gospel lead;
   - worship → worship leader;
   - congregation → congregational.
4. **v58, Window 76, fix 7, "a second singer"** (line 13294). Each singer gets a row. A dramatic second voice gets 'a second voice, low and close (narrator / antagonist / answer), E3–B3 — flat, leaps of a third or less' (a practitioner setting). "The melody is checked per singer against THEIR row — range, the final-chorus allowance, the row's largest leap" (`singers.melody_by_singer`; POST /singers). Fix table line 15459.
5. **v59, Window 77, fixes 3 and 5** (line 13296). A second singer has a KIND (solo, unison, parts, call-and-response). For an ensemble, the melody check adds that "its cell repeats exactly across the sections it sings". Notes column: each row is named once (fix table line 15472).
6. **v62, Window 80, fix 2, "a falsetto note"** (line 13298). FALSETTO field: count, ceiling (default 74 = D5 male lead; 81 = A5 female), sections, syllable. Notes above the row's top in a named section belong to the field, are counted, checked under the ceiling and on the named syllable. The melody check reads the row without them. "Two such notes fail the field."
7. **v70, Window 88, fix 2, "a duet's harmony"** (line 13300). A harmony derived from the melody:
   - a third below by default, otherwise a sixth;
   - only intervals of 3, 4, 8 or 9 semitones;
   - chord tones of the bar;
   - never crossing the melody;
   - inside the harmony singer's row (final chorus: one note at the row's top under the lead's peak);
   - no parallel fifths or octaves.
   The report checks chord-tone share ≥ 0.9, crossings 0, parallels 0, range against the row.
8. **v70, Window 88, fixes 14, 63, 25** (line 13302).
   - TENOR row D3–A4 (B♭4 in the final chorus).
   - MEZZO row about G3–D5 (E♭5 final).
   - CONCERT rows (soprano, mezzo, tenor, baritone) with the high-voice/low-voice octave convention.
   - The voice question's options are written from the table (25).
   - Note: these rows and the second_low row do not appear in the printed table at lines 13274–13284.

Other places that read 11.2:
- 11.8 (line 13318);
- 11.10 rule (2) (line 13332);
- 11.12 T row (line 13382);
- 11.13 (line 13401);
- checklist item 70 (line 16328) and workflow row 29 (line 16070): the highest notated pitch against the 11.2 ceiling.


**8.4 11.6 Individual Note Apostrophe Prohibition (v14)** (line 13306). HARD RULE: no apostrophes on individual notes when the melody lives in E3–E4.

**8.5 11.7 Congregational Notation Octave (v15)** (lines 13308–13314). HARD RULE: hymn lead sheets apply `\transpose c c'` at the score level. The notated compass is C4–E5, centred on D4–D5 (amended v31 on 299 Open Hymnal tunes; Windows 51–52).

**8.6 11.8 Key Feasibility for the Hook (v5)** (lines 13316–13318). HARD RULE: "Before the hook is written, check that the type's hook degree can sit in the prescribed register for the chosen voice and key" (Window 19.6 vs Module 11.2). If key and voice cannot both be satisfied: "keep the register and fall back to any unstable degree (2, 4, 6 or 7), say so in the output, and propose a key where the rule holds." The app does this automatically (Module 27 §4). Module 27's hook order (line 14580) says "Module 11.8 governs the key check".

**8.7 11.9 The Three Deliverables (v8)** (lines 13320–13330).
- The song record holds the melody sections as notes (pitch, duration, offset), one syllable per note, line lengths, "and the index of the held convergence word". It is "the melody specification of checkpoint (d)" plus the lyric of (c) plus production notes of (e) (line 13324).
- The songbook marks the held convergence word and ends with Floor checks (v12) (line 13326).
- The lead sheet has "a fermata on the held convergence word" and every section engraved in full (line 13330).

Melody-related amendments:
- v58: each singer's range is printed against their row on the lead sheet's foot (line 13338).
- v59: printed breaks come from the spelling, note count from the phones, extra notes as a melisma mark (line 13340).
- v60: a hyphenation table is read first (line 13342).
- v65: pitches are spelled from the section's key; engraving split rules on the sixteenth grid and in 5/4 (line 13346).
- v68: EDITIONS and an OSSIA over the summit; ANCHOR on a syllable read by the walk (line 13350).
- v69, the designed moments (line 13354):
  - a CLIMB, "the least top note a section must reach ... checked in evaluation" (65);
  - a key change and a mode turn on a word (68, 98);
  - CUTS (76, 82);
  - the ENDING's kind, including RETURN, checked against the last chord's top note matching an anchor's pitch (77, 93);
  - a WITHHELD TONIC (81).

**8.8 11.10 Engraving outside LilyPond, hard rule (v8)** (line 13332).
1. A male lead is written on treble-8 with the written note an octave above sounding; a female lead at pitch; a congregational line at pitch.
2. "Before delivery, compute the lowest and highest sounding notes ... test them against Module 11.2's floor and ceiling ... print the result in the sheet's footer; refuse to deliver a sheet that fails."
3. Use Rules 11.1, 11.6, 11.7 and the relative-chain trace.
4. Look at the page: "are the notes on the staff?"

11.10a (v48, fix 4.1, line 13334): hyphenated compounds are set as joined syllables. v43 amendments (line 13467): a word whose note count and hyphen count differ "fails loudly"; male voice on treble-8; relative-pitch trace and MIDI readback kept.

**8.9 11.12 The Convergence Matrix (v17; the L row v19)** (lines 13376–13397; duplicated as Table J at lines 14783–14790 and Table O at 14842–14850). This is the measured form of 19.6 §4. For every section of a candidate (when chosen) and of the song record (at the floor), it shows one column per bar and rows T, D, H (and L). ★ marks where all hold, ○ where two do. It names the HOLD bar.

| Element | Measured as | Marked when | Line |
| --- | --- | --- | --- |
| T, peak local tessitura | bar's highest note as a fraction of the comfortable range (11.2) | within 1 semitone of the section's peak | 13382 |
| D, unstable degree | scale degree of the bar's peak note | degree 2, 4, 6 or 7 | 13383 |
| H, harmonic tension | chord_tension(): I 0 · vi, iii 1 · IV, ii 2 · V, vii 3 · +1 borrowed | at the section's maximum; empty when no contrast | 13384 |
| ★ / ○ | all three / two of three | "reported per section with the HOLD bar; never a verdict" | 13385 |

Step at the **hook checkpoint** (line 13387): "the model quotes the chorus matrix verbatim and says in one line where the three meet or, when no bar carries all three, which element is missing at the HOLD and whether that is a choice or an oversight." A Rule C2 root hold is a choice. The matrix is printed in the songbook's floor section and returned by `/convergence`.

**L row (v19)** (line 13389). Each syllable carries a semantic weight, and the bar holding the heaviest word's last stressed syllable is marked ◆. ★ then means every element the section can show (four with words and harmonic contrast, three otherwise). If no bar has them all, the matrix names what is missing at the payload bar and at the HOLD. Weights (lines 13393–13397):

| Word | Weight |
| --- | --- |
| Title word (last stressed syllable) | 3.0 |
| The line's one distinctive word (Zipf < 4.5) | 2.0 |
| Concrete noun (Brysbaert ≥ 4) | 1.5 |
| Other content word | 1.0 |
| Function word | 0.0 |

When it applies: the hook checkpoint (line 13387) and the floor (line 129); changelog v51 (line 224) and v53 (line 226). The ★, ◆ and HOLD bars are also where 9.13 checks crowding (line 12831).

**8.10 11.13 Tessitura Fatigue (v19)** (lines 13399–13411; Table L at lines 14805–14811; Window 35 at lines 2638–2642). Every section's melody is laid end to end in form order, with instrumental bars as rest. It is measured against the voice's comfortable range (11.2) and against the song's own sung range. Flags: past real-song p90 flagged with the bar; past p95 "a high-fatigue zone"; a form section with ≥ 60% of 16+ sung beats in the upper third is named. Each flag comes with three remedies: a two-beat rest, a register drop below the midpoint for a bar, or the repeat handed to a backing voice. "fatigue is a ceiling ... not a tilt" (line 13401).

| Measure | Median · p75 · p90 · p95 | Flag | Line |
| --- | --- | --- | --- |
| Sung range (st) | 12.0 · 15.0 · 18.0 · 21.0 | report | 13405 |
| Share of sung time in upper third | 0.357 · 0.466 · 0.579 · 0.653 | > p90 flagged; > p95 'high-fatigue' | 13406 |
| Longest run above midpoint (beats) | 11.763 · 17.5 · 29.0 · 36.095 | > p90 / p95, with the bar | 13407 |
| Longest run in upper third (beats) | 7.304 · 11.539 · 16.998 · 23.017 | > p90 / p95 | 13408 |
| Most upper-third beats in any 16 bars | 22.563 · 30.737 · 38.374 · 44.613 | > p90 / p95 | 13409 |
| Rest beats per 8 bars | 10.704 · 14.519 · 18.311 · 20.555 | below p10 'little rest' | 13410 |
| Per form section | — | ≥ 60% over 16+ sung beats, with three remedies | 13411 |

A run above the midpoint ends at a rest of two beats or a note below the midpoint (line 13401). When it applies: the floor (line 129). No later amendment to 11.13 was found.

**8.11 11.14 The Borrowing Ledger (v19)** (line 13415). Every chord outside the key is logged with source, resolution and voice leading. Harmonic DU is "one per borrowed chord, two when it neither resolves as predicted nor moves smoothly". This is a harmonic check. It feeds the floor (line 129).

**8.12 11.15 Chill Structures as Design Inputs (v33)** (lines 13417–13427; Table AF, lines 15044–15050).
- **The title: land or lean** (line 13421). By default the money syllable goes on a stable degree over the first reachable tonic bar or the most tense one (55:45). The LEAN begins the syllable a scale step above its chord tone and resolves within it (lean 0.5 of the syllable's length). "A syllable shorter than 1 beats cannot carry it". The title's return keeps the lean. The floor prints the 55% tonic-landing figure beside the choice.
- **The turn: diatonic or unprepared** (line 13423). UNPREPARED replaces the turn bar's chord with an out-of-key chord by least voice-leading motion, and the melody over the turn bar is generated against it.
- **The lift: a declared drop** (line 13425). A 4-bar foundation-only section before the final chorus.
- **Offered, scored alike, verified** (line 13427). The default is OFFER. The ranking is frozen, `chill_roads` reports each road's best survivor, and the floor's design check verifies each design (an appoggiatura flagged at the money bar, and so on). A structure asked for and not arrived is "reported lost".

**8.13 11.16 The Moved Moment (v34)** (lines 13429–13437). The we-turn, the joining voices and the address are recorded as `moved_design`. "Found, verified, never scored" (line 13435). The triggers "belong to the lyric checkpoint and the production checkpoint rather than the melody's" (line 13431). Amended v58, fix 6 (line 13437): a first-person anthem reads its moved moment as 'sung alone' or 'sung to', and the row no longer asks for the pronoun turn.

**8.14 11.17 Development, the Return Road (v35)** (lines 13439–13447). The profile gives each section's motif (commonest 4-note cell) and derivatives (exact, transposed, tonal, inverted, augmented or diminished, varied within ±2 st, fragment), reported against canon and pop medians (line 13443). The detector finds melodic sequences (line 13445). **The road**: `chill_design.return` decides how the title comes back in the hook's second half: REPEAT (default), SEQUENCE (a diatonic step up, or down if range forbids; money note re-fitted), INVERSION, or OFFER. "No weight" (line 13447).

**8.15 11.18 The Key Lift (v36)** (lines 13449–13455). A form item carries `transpose: n`, and the demo lifts that section's chords, melody and joining voices. The floor reports declared and undeclared key changes. Amended v51, Window 69 (line 13455): the lift is "a period mark and a genre mark ... never a default". The form check says so beside the final chorus.

**8.16 11.19 The Hymnal Page (v37)** (lines 13457–13467). This is the setting under the tune (not the tune). The floor checks the compass at notated pitch and checks stanzas against the first stanza's metre (lines 13463–13465). v43 amendments (line 13467): the lead must sit at least +3 dB over the band at the 10th percentile of 4-second windows, lifted up to 6 dB; if no sung guide is possible, the melody is carried by a reed instrument.

**8.17 11.20 The Demo as Sound (v41)** (lines 13469–13473). Previews of 8–16 bars at checkpoints where a choice can be heard (turn chord, chill roads, moved-moment voices, key lift, drop). "the melody candidates already play in the app and are not previewed twice" (line 13473).

**8.18 11.21 The Inevitable Surprise, the Plant (v41)** (lines 13475–13477; Table AF row at line 15051). `chill_design.plant` is none (default), colour, motif or offer.
- **Colour**: the chorus turn's out-of-key chord is heard once before at verse bar 4. The turn is then forced to unprepared, "and the verse melody is generated over the planted chord so it fits."
- **Motif**: "the verse ends on the hook's opening four-note cell, tonally transposed into the verse's register with its rhythm scaled to the span those notes occupied".
- **Check**: the floor's chill check verifies the plant in the finished record. Colour: the chord heard once or twice before the first chorus and at the chorus turn. Motif: the cell found in the verse (exact, transposed, tonal, varied or by shape), via `chills.verify_plant`. "Nothing is weighted."

When it applies: at the brief, and verified at the floor. No later amendment to 11.21 was found. Other mentions are the changelog at line 248 and the glossary at line 17239.

**8.19 11.22 The Sung Demo, the Guide Vocal (v41)** (lines 13479–13483). Each syllable is synthesised and bent onto its note: vibrato 5.3 Hz, 0.25 st after 1/5 s; female envelope warped +13%. Test-song accuracy: 92% of notes within 50 cents. "The honest label" says it is a guide, not a performance (line 13483).

**8.20 11.23 The Attentional Ledger (v49, Window 67)** (lines 13485–13491; Table AX at lines 15314–15319). It runs in form order, with context crossing section boundaries. For every bar:
- the largest melodic surprise and the chord event (IC);
- trailing entropy of the previous 8 notes and 4 chords;
- precision per channel: 1.0 at corpus p10 (melody 1.549, chord 1.75), 0.4 at p90 (2.067 / 3.476), linear between;
- registered surprise = IC × precision;
- the harmonic event on two ledgers (structural kept; orienting = structural × 0.6 per foreknown repeat);
- capture events from the demo (a part entering or leaving; a mean-velocity step ≥ 8);
- load = 0.4 × streams term + 0.6 × syllable term (weights a heuristic).

**Window 19.9's spend is priced** (line 13485). Nominal DU per bar:
- harmonic: a chord outside the key, or chord IC ≥ p90 6.496;
- melodic: the bar's largest note IC ≥ p75 7.248 → 1, ≥ p90 9.005 → 2;
- rhythmic: half the onsets off the beat → 1.

Registered DU is each channel's spend × precision. Both are read against the type's per-moment ceiling.

Amendments, in order:
1. **v52, fix 1.1, "the governing rule"** (line 13487). "The nominal DU against the type's per-moment ceiling is the rule the ledger enforces, exactly as v48 did". Registered DU, the two ledgers, capture events, load index and all four flags "are information printed beside it, and none of them moves a candidate's rank or a bar's verdict." 'Unspent' is worded as information. Harmonic precision weighting is report-only until Table AX's chord-interaction sign is replicated. Melodic weighting may stay as a report. Sources: Window 70 §1.1 (line 3523) and the fix table (line 15368, "attention.flags_for (the ceiling flag on nominal)").
2. **v53, Window 71, fix 2.2, "the inputs ship"** (line 13489; also line 3563). Percentiles and thresholds ship in `search/calibrations.json`. `attention.py` reads the corpus file or the shipped copy, and a test proves the two ledgers identical on the fixture.

**Four flags, all information** (line 13491):
- **Wasted**: a DU spent where precision ≤ 0.543.
- **Unheard**: a DU in a bar with load ≥ 0.6 and precision ≤ 0.68. Advice: make it a dynamics or timbre event, or thin the bar.
- **Ceiling**: registered surprise above corpus p90 (melody 6.913, chord 5.035).
- **Unspent**: a hook whose registered spend never reaches half its ceiling.

The ledger prints beside the borrowing ledger and the convergence matrix in the songbook. The hook's own ledger prints with every candidate in the search (27.19, line 15588; amended v52, fix 1.1, line 15590: "The ledger moves no rank"). The congregational ceiling it reads is labelled a heuristic.

**8.21 11.24 The Production Package (v68)** (line 13374). Written parts are read back from MIDI note for note. The full score's section dynamics come from the 9.12 arc. Each singer's range and peak go in the session notes. These are production outputs with no separate melody gate.

---

## 9. MODULE 23: HOOK ARCHITECTURE (CROSS-ENGINE INFRASTRUCTURE) (lines 14179–14291; new in v30)

**9.1 23.1 Overview** (lines 14185–14189). The module applies to every song regardless of type. It names three outputs: the Hook Specification, "the Hook Audit (eight checks against the five laws of melodic memory and the prosody diagnostic)", and the Approach Design (line 14189). No section in 23.2–23.8 is titled "Hook Audit". The checklist items that run the module are 203–216 (lines 16497–16510).

**9.2 23.2 The Hook Specification** (lines 14191–14197). "Every song must have an explicit hook specification before the engine proceeds to production." It has four required components:
1. location (section, beat, phrase);
2. melodic feature (interval, contour or rhythmic figure);
3. lyric content;
4. compound elements (rhythmic, timbral, harmonic).

Format: "The hook lands at [location]. The melody [does what]. The lyric says [what]. The compound elements are [...]" (line 14197).

When it applies: **Step 64**, "Before any production work begins". Location is named as section, measure and beat. "If the hook cannot be specified in these four terms, it has not been designed" (line 16153). Checklist items 203–206 (lines 16497–16500); item 206 needs at least one compound element besides the melodic hook.

**9.3 23.3 Hook Taxonomy** (lines 14199–14211). Five types: Melodic, Rhythmic, Lyrical, Timbral, Harmonic (lines 14205–14209). Compound partners that most reliably raise memorability: a rhythmic hit at the melodic peak, a timbral shift at the hook, and a harmonic arrival withheld by the preceding bars (line 14211).

**9.4 23.4 The Approach Design** (lines 14213–14227). This is the final four to eight measures before the hook. Three required elements:
1. **Withheld Resolution** (line 14219): a pre-hook harmonic suspension (dominant seventh, sus4 or ii–V) held "for at least two measures before the tonic arrives at the hook". The outer limit is about four measures in congregational music.
2. **Elongated Approach Note** (line 14223): the note directly before the hook's peak note is held "one to two beats longer than the surrounding phrase rhythm would predict".
3. **Dynamic or Textural Build** (line 14227).

When it applies: **Step 65** (lines 16155–16157). Name all three elements; "If any element is absent, score the approach as incomplete and note which element requires development." Checklist items 209–211 (lines 16503–16505).

**9.5 23.5 The Prosody Audit** (lines 14229–14238). It must be done "Before finalizing any song's lyrics".

| Step | Check | Correction | Line |
| --- | --- | --- | --- |
| P1 | speak the hook lyric in the melody's rhythm and mark natural emphases | if emphasis falls on a weak beat or below a melodic descent: rewrite lyric or adjust melody | 14235 |
| P2 | stable/unstable arc of melody vs lyric (verse more unstable, chorus more stable); harmonic departures with lyric instability, arrivals with declarations | correct the misaligned element | 14236 |
| P3 | hook phrase endings on tonic triad members (1, 3, 5) on strong beats (1 or 3 in 4/4) | revise the final note ("the memory anchor") | 14237 |
| P4 | the most important word on the highest note of the hook phrase or the most emphatic position | if buried in the melodic valley: "critical prosody failure. Rewrite." | 14238 |

When it applies: **Step 66** (line 16161): "If any Prosody Audit step fails, revise before proceeding to production. Prosody failures cannot be corrected in the mix." The DU Integration Guide also puts the Final DU audit at Step 66 (line 16038). Checklist items 212–215 (lines 16506–16509).

**9.6 23.6 Hook Strength Indicators** (lines 14240–14251). Scored after the Specification and the Prosody Audit. "four or more indicators present is structurally strong ... fewer than four requires revision before production" (line 14242). The six indicators (lines 14246–14251):
1. Compound hook: melody AND lyric AND at least one more channel (High).
2. The melodic turning point has an interval unusual for the genre (High).
3. A suspended harmony held at least two measures before the hook's tonic (High).
4. The most important word on the melodic peak or most emphatic beat (High).
5. The hook phrase ends on a tonic triad member on a strong beat (Medium).
6. The global contour follows a common arch or descent (Medium).

Checklist items 207–208 (lines 16501–16502) and 216 (Hook Strength Score ≥ 4 of 6, line 16510).

**9.7 23.7 Drift Patterns** (lines 14253–14261), each with its correction:
- too resolved: add one local interval surprise at the turning point, hold the approach note one beat longer, add one compound element (line 14257);
- too complex: simplify to a common arch and keep one local surprise (line 14258);
- approach collapse (line 14259);
- prosody dissonance: align the most important word with the peak (line 14260);
- hook in the wrong location: "The hook and the chorus must be the same location" (line 14261).

**9.8 23.8 Application Across Song Types** (lines 14263–14279). Primary hook location, characteristic approach and common hook type per type. For example:
- Anthem: "the collective declaration, on the highest melodic note of the song" (line 14273);
- Prophetic: the bridge or final chorus (line 14275);
- Meditative (Type M): "The melody itself, in the opening statement"; "No approach required" (line 14277).

**9.9 Principle 23: The Transcendent Level** (lines 14281–14291). Four instruments: kama muta content, awe and vastness, intermediate originality, the inevitable surprise. This is stated as principle, not as a check.

Placement in the workflow:
- Protocol step 7 always finishes with Steps 64–66 (line 129).
- HY-7 / Step 76: if Q0 is still served, proceed to Module 23 and Module 24 (lines 14399, 16215).
- Hybrid conflict rule (line 1121): when both types put a hook at the same location, the primary type's hook takes the chorus and the secondary's "becomes approach material (Module 23)".

No later amendment to Module 23's text was found by searching "Module 23", "23.1"–"23.8", "Hook Audit", "Hook Strength", "Approach Design" and "Prosody Audit". The Module 27 hook-writing order is a separate, later procedure (line 14580, "revised in v7 to Window 25"). It is outside this extraction except where cited above.
