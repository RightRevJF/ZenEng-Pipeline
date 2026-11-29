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
