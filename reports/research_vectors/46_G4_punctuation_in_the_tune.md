# Research vector 46 (maintainer's G4): punctuation in the tune

29 November 2026. Directed by the maintainer's post headed 14:05 ET, verbatim: "Punctuation in the tune. Rests and lengthening at commas, semicolons and full stops inside a line; how long; when a full stop inside a line is sung through." Re-aimed by the 14:16 post: mechanism first, then the rule, then where bending has worked. Builds on vector 33 (W4: a rest inside a line only at a grammatical boundary) and vector 44 (S3: speech pauses). Research only; nothing in the engine touched. Items are numbered RV46.k.

Strength marks: **measured**, **abstract** (measured, read only in abstract or secondhand), **teaching**, **inference**.

## For Jason

Listeners use a boundary in the sound to know where one thought ends. In speech, a pause or a lengthened last syllable lets people pick the right meaning of an ambiguous sentence most of the time, and the brain shows a distinct response at the boundary. That response appears even with no pause at all, when the last syllable is lengthened. Sung words are much harder to catch than spoken ones, so a song needs these cues more, not less.

So the rule that follows is not "rest at every comma". It is: mark every boundary, with a rest at a full stop and with lengthening, or a short rest, at a comma. A full stop that leads straight into a closely linked sentence gets a light close, not a full stop in the music. Choirs and congregations have long sung through line-end commas and taken a breath about every line.

No study has added or removed rests at full stops in sung sentences and measured understanding, so the numbers below come from speech, converted to beats.

## The mechanisms

| # | Mechanism | Evidence | Strength |
|---|---|---|---|
| M1 | **Boundaries in the sound let listeners parse the words** | Listeners chose the intended meaning of ambiguous spoken sentences 86% of the time from prosody alone, lengthening at the boundary a reliable cue (Ostendorf, Price et al.) | Measured |
| M2 | **The brain marks a boundary with or without a pause** | The closure positive shift followed a 550 to 600 ms pause in speech, and appears with no pause when lengthening and pitch mark the boundary; in piano melodies a pause alone set off a similar response (Glushko et al. 2016, EEG, N 30) | Measured |
| M3 | **A short silence does little; half a second helps** | A 500 ms pause helped recall of synthetic digit strings; 200 ms did not reach significance (as reported in the punctuation notes) | Measured (one study) |
| M4 | **Sung words are fragile, and a restart after silence is where they are caught or lost** | Sung words about 7.3 times harder to catch than spoken (Collister and Huron 2008, N 20). Syllabic settings recognised 84% against 77% for melismatic; stress-matched 183 of 216 against 163 of 216 mismatched (Johnson, Huron and Collister 2014, N 27) | Measured |
| M5 | **A rest is among the strongest grouping cues; text and metre lengthen syllables independently** | Lerdahl and Jackendoff's rest rule (GPR 2a) ranked among the strongest grouping rules with 10 listeners. Text stress and musical metre each lengthen sung syllables, and the effects add (Palmer and Kelly 1992). Singers lengthen syllables before a text boundary even against a fixed accompaniment (Yale thesis, 7 singers at 160 bpm). Listeners pacing through Bach chorales linger on boundary chords (Kragness and Trainor 2016, abstract) | Measured |
| M6 | **Breath must be taken somewhere** | Congregations need a breath about every line; trained choirs can take two lines on one breath (Church Music Dublin, practice). A full breath takes about 0.7 s (vector 44, V2) | Teaching plus measured |

## Rules that follow

| # | Rule, as code would check it | From | Strength |
|---|---|---|---|
| P1 | A rest inside a line falls only at a punctuation mark or a clause boundary; never inside a phrase | M1, M5; Sulzer's rule 8 ("rests only at real breaks in the sentence"); vector 33, W4 | Teaching on measured grounds |
| P2 | **Mark every full stop, semicolon and colon inside a line,** by a rest of at least 0.5 s, about 0.8 to 1.2 s for a full stop: rest beats ≈ s × T / 60. At ♩ = 72 to 100 that is about 1 to 2 beats | M2, M3; speech pauses at full stops 0.81 to 1.24 s (vector 44, S3) | Inference on measured speech |
| P3 | **Mark a comma by lengthening, a short rest, or both:** the comma's last syllable at least 1.5 times its written neighbours' length, or a rest of about 0.4 to 0.7 s. A comma never gets a longer rest than the line's full stops | M2 (a boundary without a pause), M5; speech comma pauses 0.38 to 0.67 s; the 1.5 factor is ours | Inference |
| P4 | **A line-end comma inside a verse is sung through** unless the line needs a breath (P6). A comma that ends a line already has the line break as its boundary | Church Music Dublin: a line-end comma is not a pause; BYU OrganTutor: not every punctuation mark should break | Teaching |
| P5 | **A linked full stop gets a light close:** where the next sentence completes the same thought (a reply, a turn of the same image), use a short rest (about 0.5 s) and an open melodic close (degree 2, 5 or 7), not a full cadence | Sulzer: "not every period is a final period"; a light close with a short rest | Teaching |
| P6 | A breath point (a rest of at least 0.7 s, or a shortened held note) at least every line for a congregation and every two lines for a choir; at a verse end, a gap or hold of 1 to 2 beats | M6 | Teaching plus measured |
| P7 | The note before a rest is unaccented: no stressed onset on it unless its syllable is stressed. The first word after a rest is set syllabically, with its stress on a strong beat | M4; Bertalot and Robbins (OCP) on unaccented notes before a breath | Measured grounds plus teaching |
| P8 | **When text and tune conflict, the text wins:** carry the sense through a musical phrase break with no rest where the words run on | BYU OrganTutor (slur through the musical break) | Teaching |
| P9 | In chant-like passages, breathe at the marked point (asterisk or colon), keep speech rhythm, and do not slow | Chant guides (PC(USA), h2g2); vector 29 | Teaching |

## Where bending has worked

- **Silence held longer than speech for weight.** A full stop extended into a held silence for meaning: vector 33's W rules (voice alone over a silent band, or band holding while the voice rests).
- **Sung through for momentum.** Where a sentence spills over a line (enjambment), practice sings through, and the boundary moves to where the sense breaks (P8). No study measures enjambment.
- **Lengthening instead of rests in fast or dense lines.** M2 shows the boundary is still heard.

## Suggestions to the maintainer

- **RV46.1 Read the lyric's punctuation per line and mark each boundary's kind:** full stop, semicolon or colon, comma, line-end comma, linked full stop. The design's `reading` can name linked full stops.
- **RV46.2 Code P1, P2 and P7 as gates;** P3 to P6 as checks with the numbers above, which are design numbers from speech.
- **RV46.3 Compute rests in seconds, then convert to beats at the marked tempo,** so a slow song does not get over-long rests and a fast one does not lose them.

## Gaps

- **Not found:**
  - any study that inserts or removes rests at sung full stops and measures understanding;
  - any study of misaligned text and musical phrases;
  - measured pause or lengthening durations in sung performance;
  - a folk-song corpus count of final lengthening;
  - breath-placement studies in choral or voice journals;
  - ISMIR work on lyric and melody alignment.
- **Not read:**
  - Condit-Schultz and Huron 2015 (no open copy).
  - Steinhauer 1999, Knösche 2005, Silva 2014 and Deliège 1987, all read only through summaries.
  - A Lancaster paper on slowing at boundaries (redirect).
  - A paywalled Calabrese article.
  - Later BYU OrganTutor pages.
  - The RSCM and Parish Psalter prefaces.
  - KTH micropause durations.
  - PMC copies behind CAPTCHAs (others read through CORE or Frontiers instead).
- **Method:**
  - Every page was read through a summarising tool; check figures against the originals before any enters a rule.
  - No TheSession, Hymnary.org or McBride et al. data; Consensus not used.
  - Notes (outside the repository): `/home/claude/research_notes/Punctuation in the tune/punctuation.md`.
