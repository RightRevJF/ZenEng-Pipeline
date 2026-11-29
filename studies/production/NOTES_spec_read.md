# The spec, read against today's design layer (the maintainer, 29 Nov, after the writer's 15:13 word)

Read: `reports/Luthier_v53.docx` (MarkItDown copy; line numbers are that copy's). Parts I to III; Window 19.6 sections 4 to 6; 19.9 whole; 19.10's opening; Parts VI to XIII; Module 2's purpose; Protocol 0b's fix 80; Module 11.12; Window 64's findings on originality. Not yet read: Windows 17, 18, 19.5, 19.7, 19.8 in full; 11.21, 11.23; Windows 46, 99. Those are next, before any code that touches them.

## What the paper says that I had been working without

| The paper | Where | What I did today instead |
|---|---|---|
| **Pattern comes first. Meaning lives in departures. The engine must not become a formula.** | Core Principles 1, 2, 7 (399 on) | Built a judge that only rewards obeying craft rules, then "proposed" departures to the writer as a new idea. |
| The departure budget exists to keep a song between **kitsch (rigidity) and the ugly (chaos)** | Part II; Part IX | My fourth and fifth readings moved toward rigidity: nearly all steps, rationed turns. Part IX's symptoms of kitsch ("all resolution no tension") describe them. |
| **The Departure Unit**, one currency across harmony, melody, rhythm; the table of 0 to 3; ceilings by type (total and per moment); **the Tradeoff Rule: spending peaks at the hook, verses below the ceiling; a song that never nears its ceiling has not delivered its payload** | 19.9 | Nothing priced. The judge has no idea where a song should spend. |
| **The three-element convergence rule** at the hook's peak syllable: top of the local tessitura, an unstable degree (6, 7 or 2), maximum harmonic tension; a fourth check, the DU spend inside the ceiling | 19.6 s4; 11.12 (T, D, H, L rows; reported, never a verdict) | The design pins a summit and I check only that it is the highest note. |
| **The leap-then-step law.** The hook: approach near the tonic, an ascending leap of a fifth or more, the peak on an unstable degree, stepwise descent, landing on a stable degree. "The leap announces the hook. The stepwise descent delivers it." Modified for Lament (the rise is by step) and Groove (small leaps) | 19.6 s5 | I made "no move over a third into the peak" a rule for every title cell, from one song's account. That is right for song 32's sense and wrong as a universal: by the paper the shape of a hook depends on the song's type. |
| **Antecedent and consequent weight** by type (the consequent outspends the antecedent, but in Lament) | 19.6 s6 | Not read by anything. |
| **The melodic contour checklist**: verse mid-range and mostly by step; the melody rises across the song; the highest pitch kept for the final chorus or the bridge's peak; range within an octave and a fourth; **the chorus has at least one leap of a fourth or fifth on a weighted word**; the bridge departs from both; no section repeats another's contour; the highest note on the emotional peak word; rests for breath; **steps most common, the largest leap at the emotional peak; the melody turns back locally and arcs forward globally** | Part XII; Part II's five signatures | My S1 to S15 overlap about half of this and contradict one item: 749.301 and .302 made refrains almost leapless (2 leaps of a fourth or more in 217 moves). |
| Section logic: the bridge is the correction zone and differs in at least two dimensions; **the final chorus returns changed** (one shifted element) | Part XIII | The design route copies a returning refrain whole. |
| Anticipation: the moment before the departure (a melodic ceiling approached and not reached; a beat of silence) | Part VI | Only where a design happens to name a silence. |
| A corpus profile with **two or three chosen departures**, named by the writer at intake | Protocol 0b, fix 80 | The form now has this (the songwriting session, 14:25). |
| Originality as a **band**, a weak inverted U, "information, never a floor" | Window 64; Module 27.16 | Judging research's distinct-but-coherent is the engine-relative form; it belongs here. |
| **The score is a tool, not a verdict.** | Principle 10 | I have been treating my judge's score as the pick. |

## What stands from today, read against the paper

- The design file and its honouring (pins, the turn, silences, the cell and its returns, shapes): these are the paper's "designed" hook and departures made executable. They stand; the `departures` key ties them to 19.9.
- The directed line (749.301): a line built from goals is how the paper's hook architecture and contour checklist can be written on purpose. It stands as a generator. Its fill rule (steps, a rationed leap) must take its allowances from the song's type and the phrase's place (hook or not), not from one constant.
- `design_judge.py`'s S-scores: to be replaced by the paper's own readings (the DU spend by phrase against the ceilings and the Tradeoff Rule; the convergence matrix; the contour checklist), each kept with its reason. The craft gates (no tritone leap, a landing by step) stay as gates.
- 749.282 (a returning line on its own rhythm) serves "the chorus returns changed" only in rhythm; the paper's Changed Return Toolkit is wider.

## So 749.303 is written from the paper

See `PREDICTION_303_departures_in_the_judge.md`.

## Second read, 29 Nov: Windows 19.5 (headings), 19.7, 19.8, 46, Modules 11.21, 11.23, 19.6 s3

What these say that changes the design route:

- **19.7 s1, where the hook lands in the bar is priced by type.** Narrative, Anthem, Lament, Prophetic: on the downbeat, 0 DU; displaced 1; syncopated 2. Love Song and Contemplative lean off the beat at 0 DU. The design form has no key for this; the judge has never read it. It is a rhythmic DU at the hook moment and belongs in 749.303's per-phrase count.
- **19.7 s2, density is priced by type** (baseline 0 DU; a tier above 1; two tiers 2), and the sung band is floor 2, baseline 3.5 to 7, ceiling 10 notes a bar. Narrative: speech-paced verse, medium-high at the interpretive declaration, low during scene-setting. My "lean" step and the sixteenth caps were unpriced private rules for the same thing.
- **19.7 s3, syncopation is priced by type.** Narrative: follows the lyric's stress; syncopation that overrides lyric stress is 1 DU.
- **19.7 s4, a phrase needs 4 bars** before a hook's spend registers (Contemplative 8). Song 32's lines are 2 bars each in 6/8; a pair makes the 4. A reading, not a gate.
- **19.8, the arrangement is priced too:** density tier by section and by type (Narrative: T1 intro, T1 to T2 verse, T3 chorus, T2 bridge, T3 final), dynamic arc by type (Narrative: rising through the verse, peak at the interpretive declaration), signature carrier (Narrative: the lead voice). A design's players can be checked against these rows, and a departure from them is an arrangement DU at that moment.
- **11.21, the plant.** A motif plant is the hook's opening four-note cell, moved into the verse's register, as the verse's last four notes: the title pre-echoed. "Placed, verified, never weighted." Song 32's design `seed` is this, by another name. Research vector 49's C1 to C3 (a figure that returns at least three times, contour and rhythm kept) is the same family. The design form should call it `plant` and the check should use 11.17's classes (exact, transposed, tonal, varied, shape).
- **11.23, the attentional ledger.** Nominal DU against the ceiling is the rule; registered DU (nominal times a precision from the trailing entropy of the last 8 notes) is information. Thresholds for a bar's melodic DU from note surprise: IC at or above the corpus p75 gives 1, p90 gives 2; half the onsets off the beat gives 1. Four flags, all information: wasted, unheard, ceiling, unspent ("a hook whose registered spend never reaches half its ceiling has not deployed its payload").
- **Window 46.** The surprise model is two variable-order Markov models (orders 0 to 3, Witten-Bell), melody on intervals and scale degrees. **It is not in this repository**: it lives in the app's code (`attention.py`, `search/calibrations.json`). Nothing on the Luthier route computes a per-note surprise today. And Window 46's own finding: melodic surprise predicted nothing in listeners' arousal; chord surprise in a clear context did (+1.35). So a melody-only surprise reading is weak evidence by the paper's own test; the chord channel is where it was found.
- **19.6 s3.** The break is written as "approximately E4 to F4" for men and "A4 to B4" for women, with no source, and a peak at or just above it costs 2 melodic DU. By type: Narrative "determined by the story's emotional content". The paper does not say which of a woman's two breaks it means; that is a gap in the paper, and research vector 52 is right to ask.

What I do with it: 749.303's per-phrase count takes all four dimensions the paper prices (harmonic, melodic, rhythmic, arrangement), not melody alone; the rule file gets an addendum before any code, since the marks do not change.

## Third read, 29 Nov evening: what the paper says makes a tune return (notes only, no code)

V3's weak side by the composite is the memory horizon (0.54 against the original's 0.76). What the paper and its code say that term is, and what feeds it:

- **Module 4 as coded** (`lib/carol/measures.py`, `m_horizon`): a cell is four notes read as contour (up, down, same) and rhythm (the four durations). The score is the mean of two shares: the refrain's notes covered by a cell the refrain has already sung (exact, or varied by one move or one duration), and the verse's notes covered by a cell that also stands in the refrain. So it rewards a refrain that restates its own figures and a verse that pre-echoes the refrain's.
- **Module 11.21, the plant** is the paper's own device for the second share: "the verse ends on the hook's opening four-note cell, tonally transposed into the verse's register with its rhythm scaled": placed by the search, verified by the floor, never weighted. Song 32's design seeds the cell at each verse's head instead (four notes, pitches). The cell's *rhythm* is not carried by the seed today, and Module 4 counts a cell only when contour and rhythm both hold (or one differs by one). That is a likely reason the seed earns less memory than it should: the design route seeds pitches and lets the words set the rhythm.
- **Module 29.6 (the lyric-first search)**: "the title line designed as the hook by 27.4, other hook lines two semitones lower, the interval model filling pitches over the chords", then Module 27's filters and floor. Research vectors' P1 (`reports/research_vectors/58_P1/3_module_27_melody_search.md`) has Module 27 in full with its latest order; the design route should be held against that file step by step before anything else is built.
- **The original's own figure**: memory 0.76 with fifteen designed lines, several of which restate the cell on purpose (the title three times, the last line's return). The design's `title_cell.returns` are honoured as copies today; those are in the refrains, which feed the first share.

Not done, and not to be done without a rule file and the writer's word: carrying the seed's rhythm with its pitches where the words allow (the paper's "its rhythm scaled to the span those notes occupied"); verifying the plant by Module 11.17's classes; holding the design route against Module 27's order.
