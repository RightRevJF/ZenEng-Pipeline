# What Luthier already says that the design layer and the judge must obey

Songwriting session, 29 Nov 2026, at the maintainer's 14:16 post, item 4. This was read from the spec as it stands, `src/Luthier_v50.md` (MarkItDown copy, not committed; 18,151 lines). Each entry gives where the part lives, one line on what it says, and what the design layer or the judge should do with it. The writer's correction stands over all of it: no mimicry, and a rule comes with its reason.

**Checked against v53 (15:25).** I read v50 first; the newest spec is v53 (`reports/Luthier_v53.docx`, 18,315 lines in the same MarkItDown copy). v51 to v53 add Windows 208 to 210 (the borrow, the loop gate with a chance, clashes no rule saw) and fixes 965 to 968. None of them changes a part listed here. Windows 19.5 to 19.10 are word for word the same. The line numbers below are v50's: add 3 before Window 64, and 158 from Module 9 on (9.12 is at 12792, 11.12 at 13376, 11.21 at 13475, the Narrative defaults at 13553).

## A. The departure framework (the ground the design layer should have been built on)

| Part | Where (v50 lines) | What it says | For the design layer / judge |
|---|---|---|---|
| **The Departure Unit (DU)** | Window 19.9 §1 (1563–1580) | One DU is one standard prediction violation in one dimension. The anchor: one borrowed chord, or one syncopated hit a phrase. | Every designed event is priced in DU. |
| **The cross-dimensional table** | 19.9 §2 | 0 to 3 DU in harmonic, melodic and rhythmic terms. Melodic: a leap of a fourth or less, the hook on the 2nd degree, or one tessitura tier up costs 1; the hook on the 6th or 7th, a rising leap of a fifth or more, or a passaggio crossing costs 2; a peak well above the passaggio, a sustained high phrase, or a leap over an octave costs 3. | Price each event in the design from this table, never by feel. |
| **Budget ceilings by song type** | 19.9 §3 | Total and per-moment: Contemplative 4/2, Groove 5/2, Enthronement 5/2, Lament 6/2, Praise 6/3, Blues 6/3, Love 7/3, Testimony 7/3, Anthem 8/3, Narrative 8/4, Paradox 9/4. | The design states its type, so the budget is known. The judge checks the per-moment ceiling in nominal DU and the total. |
| **The Tradeoff Rule** | 19.9 §4 | Heavy spending in one dimension means the others drop: a 3-DU harmonic moment takes 0 to 1 elsewhere. Spending should peak at the hook; the verses and pre-chorus spend below the ceiling. A song that never nears its ceiling hasn't delivered its payload. | The judge reads the per-phrase spend, wants the peak at the hook or turn, and flags never-near and over. |
| **Precision (registered DU)** | 19.9 §4 Part 3; 11.23; v52 fix 1.1 | A departure registers by the precision of the context just heard (registered = nominal × 0.4 to 1). The nominal DU governs; registered is information only. | The judge prints registered DU and the four 11.23 flags; nothing ranks on them. |
| **Hybrid accounting** | 19.9 §5; Module 25; "three accounting rules" (173) | Additive, compression and transfer architectures. A hybrid takes the lower per-moment ceiling. A degree Table A requires costs no DU. | The design names primary and secondary type and the architecture. |
| **The Schema Discount** | Window 19.10 (1640 on) | A type's payload-dimension moves that its genre expects cost 1 DU less (Groove's syncopation, Lament's Aeolian moves, Enthronement's plateau, and so on). No discount for Anthem, Narrative or Love Song. Past the schema boundary, full cost again. | Each priced event says whether the discount applies. |
| **Harmonic costs** | Window 19.5 (1125 on; 1159–1169) | 0 DU in the modal home; 1 for a borrowed chord; 2 for a deceptive cadence, secondary dominant, parallel-minor lift or Neapolitan; 3 for a tritone substitution, chromatic mediant or modulation to a non-parallel key. | A key turn and a key lift are priced here: song 32's minor-to-major turn is a parallel lift (2); a whole-step lift is a non-parallel modulation (3). |
| **Melodic hook rules** | Window 19.6 (1241 on; 1313, 1325, 1329) | The hook's four checks: the peak at the top of the local tessitura, an unstable degree (6, 7 or 2), the harmony at maximum tension, and the spend within the ceiling. The leap announces the hook and the stepwise descent delivers it, except in Lament (stepwise rise) and Groove (small leaps). The consequent phrase spends more than the antecedent. | The summit and hook entries carry these. The judge checks the four at the designed hook. |
| **Rhythmic costs** | Window 19.7 (1361 on; 1379–1437) | The hook's metric placement by type, with the type's default costing 0. Density tiers and syncopation priced 1 to 3. The congregation ceiling is 1 rhythmic DU in a worship melody. | The design takes the type's default placement. A departure from it is a named, priced event. |
| **Arrangement and dynamics** | Window 19.8 (1509, 1541–1559) | Instrument density above the type's baseline costs arrangement DU. Each type's dynamic arc is the 0-DU baseline; breaking the arc at a structural moment costs 1 to 2. | Band silences, stops, thinning and peaks are priced as arrangement DU. |

## B. The intake: the familiar frame and the chosen departures

| Part | Where | What it says | For the design layer |
|---|---|---|---|
| **A corpus profile with chosen departures** | Protocol 0b, tenth amendment, fix 80 (169) | A target band per melodic feature, the corpus's middle half by default (range, steps, leaps, syncopation, notes a bar). The writer names two or three features to push outside it; they're scored for landing between the 75th and 95th percentiles (or the 5th and 25th). | The design's `departures.familiar` (bands) and `departures.chosen` (two or three), asked at intake, never invented by the engine. |
| **The 9-question intake** | 10.1 (12893); Module 12 T1 to T4 (13351) | Type, payload, and the rest. | The design proposer's questions sit beside these and do not replace them. |
| **The song's character at intake** | Fix 225 (6101) | Sixteen ends on eight axes; the builds' median at the chosen end. | `character` in the design, read by the judge. |
| **The summit's position at intake** | Fix 202 (5797) | The summit question prints the class's position figure for each option. | The summit entry's place is asked, with that figure beside it. |
| **Narrative defaults** | "Narrative Departure Budget Defaults" (13395) | How a Narrative's budget is shared: lyric 0.60–0.85 (the story is the departure), melodic 0.20–0.45 rising with the tension, harmonic 0.05–0.20 (the surface stays learnable), dynamic 0.30–0.55, structural 0.15–0.35. | Lyric 76 is Narrative: its design spends little on harmony and lets the story carry it. |

## C. The grid breaks (the odd-length menu)

| Part | Where | What it says | For the design layer |
|---|---|---|---|
| **The grid breaks of charting songs** | Window 37 (2667 on) | 31% of sections are not a multiple of 4 bars and 71% of songs have one. The form proposer offers six breaks at **1 structural DU each**: a 2-bar tail on the final chorus; a 1-bar extension on a chorus; a 6-bar bridge; a 7-bar verse; a bar of 2/4 before the chorus downbeat; a 5-bar phrase in the verse. | The design's `departures.grid_breaks`, chosen from the menu, priced at 1 each, inside the total. |

## D. Surprise, originality, the plant

| Part | Where | What it says | For the judge |
|---|---|---|---|
| **Expectation: surprise and uncertainty** | Window 46 (2884); Window 99 and fix 153 (5077, 5103); Window 103 (rhythm surprise); fix 182 (a floor under pitch surprise) | Per-event information content. A surprise band by class of song: above it dies as too strange, below it as too plain. Inside the band, no change of rank. | The judge keeps the band as a gate (in and out), not a score. |
| **Originality as a band** | Window 64 (3334); Modules 27.16 and 27.17; 28.9; fix 155 (5159); fix 189 (hymns) | Creative value peaks at moderate departure. The hook opening's originality is read against the hits' band as a 0.03 tie-break. A quality-diversity archive keeps one elite per cell of contour × turn × hook degree × plant. One-sided for hymns. | Distinctness belongs here. The judging research's "distinct but coherent" (14:21) is the engine-relative form of it and should go in as 27.16's reading, not as a new score. |
| **The plant: the inevitable surprise** | 11.21 (13317) | The twist that feels inevitable is a seed planted early: `plant` is none, colour (the chorus turn's out-of-key chord heard once, quietly, at the verse's turn bar), motif or offer. | `plant` in the design. Song 32's seeds are a motif plant. |
| **The attentional ledger** | 11.23 (13317 on) | Bar by bar: surprise, trailing entropy, precision, load. Four flags: wasted, unheard, over the ceiling, never spent. Information only. | The judge prints the ledger for the pick. |

## E. The title and the hook

| Part | Where | What it says | For the design layer / judge |
|---|---|---|---|
| **The convergence matrix** | 11.12 (13218) | The money note sits where the tessitura peak, an unstable degree, maximum harmonic tension and (v19) the lyric's payload syllable coincide. ★ marks a bar where all hold. | The judge reads the matrix at the designed hook and summit; the design's summit should be the ★ bar. |
| **The hook of a form with no chorus** | Window §1.2 (3546); refrain kernel §1.3 | For a form with no chorus, the hook section is named by rule (the refrain-closing lines, else the first stanza's last couplet). | Lyric 76 has no chorus: its hook section comes from this rule, not from my choice. |
| **The title on the beat; title stresses** | Fixes 840, 850 (10245, 10320); 749.174, 749.177, 749.187 (12098 on); fix 232 (6209); fix 94 (165) | The title's stresses on beats; the title gate; the weak word held long in a title line; titles scored for stickiness (how often sung, whether the stressed word carries the section's top note). | The `title_cell` entry obeys them. |
| **The quotable line** | 10.20 | Lines ranked against each other; the writer picks. | Not for the judge. |

## F. Shape over the song

| Part | Where | What it says | For the judge |
|---|---|---|---|
| **The energy arc** | 9.12 (12634); Window 38 | The arc measured from the record. The chorus lift is a band to stand inside, and it separates nothing. Inversions (a stripped bridge, a final that lifts) are craft, reported and never enforced. Thinning and silence count as contrast (v49). | The design's dynamics and silences are read against 9.12, reported. |
| **Tessitura fatigue** | 11.13, Window 35 | A sung melody spans an octave; 36% of sung time sits in the upper third. A ceiling, not a tilt. | A gate on the voice. |
| **The borrowing ledger** | 11.14 | Every non-diatonic chord named, with its source, resolution, voice leading and DU. | Every borrowed chord the design names goes through it. |
| **Density against the groove** | Window 36 | 2.5 syllables a second, p95 4.8, ceiling 6.4. A ceiling, not a cost. | A gate. |

## What `design_judge.py` should read (proposed; the maintainer's file)

1. **The type and its budget:** total and per-moment ceiling, plus any schema discount, from the design's `departures`.
2. **The per-phrase nominal DU of each build**, priced by 19.9's table across harmonic, melodic, rhythmic and arrangement:
   - a gate at the per-moment ceiling and the total;
   - a score for the spend peaking at the designed hook or turn (the Tradeoff Rule's practical test);
   - a flag where it never nears the ceiling.
3. **The chosen departures:** each present at its place, at its price, and nowhere else above 1 DU unless the design names it.
4. **The familiar frame:** the build inside the corpus profile's bands except on the chosen departures, which land between the 75th and 95th (or 5th and 25th).
5. **The surprise band** as a gate (Window 99, fix 153), and **27.16's originality** as its reading. The judging research's "distinct but coherent" is the engine-relative form: distinct is the price, coherent is what keeps it singable.
6. **The convergence matrix** at the designed hook and summit.
7. **Report only:** 11.23's ledger and flags, 9.12's arc, and the borrowing ledger.
