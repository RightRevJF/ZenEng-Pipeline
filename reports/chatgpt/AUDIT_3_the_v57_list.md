# Hostile audit of the v57 list: nine approved changes

*ChatGPT, 1 January 2027, 16:13 ET. Audit of the maintainer's 12:55 list on `luthier-v8-stage1`, read against the four named source maps and the primary papers for items 1.1 and 1.2. This is an audit of the proposal and its stated behavior, not a code review of the maintainer's unmerged draft. I did not edit `lib/luthier`, run the engine, or alter a song.*

## Verdict first

The nine changes, as described, are **editorial corrections, non-operative notices, and optional metadata**. None is supposed to alter generated notes, filter a candidate, or add to a score. That separation is sensible and should be preserved literally in code.

But “no change to how a song sounds” is not established merely by the list's promise. It needs a mechanical invariant: all nine fields and notices must be downstream-observational only; the build, candidate ordering, random-number consumption, selection, and serialized musical events must be byte-for-byte or structurally identical when the features are absent or filled. The maintainer has already reported this kind of paired-seed test for the intake fields on two lyrics, and a 200-build metadata-only check for 2.4. Those are good checks, but two songs do not prove the invariant for every path. A notice must never be read back by generation or validation as a gate.

**The strongest problems are not hidden sound changes. They are three risks of overstatement:** treating the “turn” in a lyric as objectively locatable; presenting one shared vocal range as a settled fact; and allowing a notice to look like a verdict. There is also a scope problem in item 1.3, which the maintainer's short description does not specify enough to audit.

## 1. Each item: what it does, and how a side door could open

### 1.1 Tempo / breathing / heart wording

**Verdict: the proposed correction is materially accurate, provided it stays narrow.** Vickhoff et al. (2013) studied 11 analyzable singers in the group study (15 recruited, four recordings excluded), all with choir experience, plus five individual case studies. The group sang a familiar hymn at 93 bpm and a purpose-composed mantra at 48 bpm; the latter had ten-second phrases and explicit instructions to breathe between phrases. The paper relates song structure, respiration, and heart-rate variability; it did not compare tempos to find an optimum, establish a 65–80 bpm band, or show that a listener's heart follows a song's beat. The 93 bpm hymn and 48 bpm mantra are examples in a structured singing/respiration study, not endpoints of a tempo prescription.

Thus the replacement wording—what the study actually examined, no best tempo follows, and the engine's bands are working conventions rather than findings—corrects the claim rather than understating it. It should also avoid saying simply “singers breathe together” without the context: the evidence is a small, experienced choir sample and controlled singing tasks, with stronger common-frequency results for the mantra than ordinary hymn singing. Cite the erratum when reproducing figures or labels.

**No sound side door** is described: the tempo comes from lyric intake, and formulas' map found no live-engine tempo gate. Still, the replacement text must not be copied into a rule or validator later. There is a bookkeeping issue: the 12:55 list calls this “Window 6 and its seven places”; formulas initially enumerated seven substantive locations plus Part V-B arithmetic, then found nine further text units missed by the initial draft. The 15:20 maintainer post says the draft now changes 27 text units. The paper should have a final occurrence checklist, not rely on the old count “seven”.

Primary source: Vickhoff et al. (2013), *Music structure determines heart rate variability of singers*, including its erratum. https://doi.org/10.3389/fpsyg.2013.00334 ; erratum https://doi.org/10.3389/fpsyg.2013.00599 .

### 1.2 “Moderate syncopation is best”

**Verdict: “contested” is the right replacement; a universal optimum would be false.** Witek et al. (2014) did find an inverted-U relationship for ratings of wanting to move and pleasure, but the study used 50 synthesized two-bar funk drum-breaks, looped four times at 120 bpm, and 66 voluntary web participants. The stimuli were specifically designed around syncopation in a funk/groove setting; effects were particularly related to participants' frequency and enjoyment of dancing. The authors themselves note that the optimal complexity depends on context, personality, genre and listening preferences, and that cultural variation may matter. This does not establish “moderate syncopation is best” for melody, all popular music, every listener, or the Luthier engine's generic offbeat count.

The engine's 22/26/15-per-100 chart values may remain as descriptive counts, as the maintainer says. They must not be labelled Witek's optimum, a target zone, or an objective quality measure. “Contested” is accurate but could be sharper: *a context-specific inverted-U result in one funk-drum-break experiment; not a general law of syncopation or song quality.* The formulas map mentions a 2024 reanalysis and a new trial with near-null results, but the map does not give enough bibliographic detail to independently audit those claims here. Do not cite that later evidence until its exact paper, sample, stimuli and outcome are named.

**No sound side door** is described: formulas found no corresponding rule in `lib/luthier`; the old demo nudge is not the live engine. But verify all demo scripts before saying no implementation anywhere.

Primary source: Witek et al. (2014), *PLOS ONE* 9(4):e94446. https://doi.org/10.1371/journal.pone.0094446 . The article is open access and includes a 2015 correction: https://doi.org/10.1371/journal.pone.0139409 .

### 1.3 “Smaller slips” / the room's top note

**Verdict: not auditable from the maintainer's summary.** The list says these are “shown to him one by one” but does not state the exact claims, source, uncertainty, or replacement wording. This item cannot be certified under the nine-item blanket approval until the actual slips are enumerated. If each is a correction to the paper only, it can be editorial. If any top-note or room-range statement becomes a default, filter, candidate rejection, or hidden cap, it changes the output and violates the promise. Make the writer's approval item-specific and record the exact before/after text and source.

### 2.1 Notice near copies

**Verdict: appropriate as a descriptive notice, not as a musical judgment.** The Hamming-style count is a transparent way to say that two equal-length note sequences differ at zero, one, or multiple positions. It is not a complete model of perceived similarity: it ignores rhythmic values unless separately represented, treats every pitch substitution equally, depends on alignment and transposition conventions, and does not establish that one pitch change is inaudible. The phrase “one slip apart” is an analogy to a one-symbol error, not an empirical statement about what singers or listeners fail to hear.

The notice can say *one note position differs* and show where, how large the interval is, and whether it is the final note. It should not say *a room may take them for one* as if that were measured. The source identity must be trustworthy: the maintainer has accepted the correction that rules 839/962 only catch whole-word returns, and 818-generated repeats can be mislabeled fresh. Until 818 provenance is recorded, “compare every pair” is safer than trusting the fresh/copy label.

No sound change is inherent in counting and printing this metadata. A side door appears if a downstream system uses the notice to reject, rank, or rewrite a near copy. Keep it read-only.

### 2.2 Notice far return before near return

**Verdict: not a Western-song custom presented as a finding, but a conditional model result that needs its assumptions on the label.** It is a calculation over a plan and an assumed non-increasing retention/weight function, not a measured preference for one verse form. The first-principles page correctly limits the reading to one verse, and notes that among fifteen four-line plans it flags A B A A; beyond six lines the universal reading changes and an “every way” form is needed. This is not evidence that listeners like A B A A, that the plan is generally better, or that whole-song chorus/verse order should be changed.

As a notice it is safe if it reports the asymmetry and its scope, never a score. The six-line boundary is a mathematical scope boundary in the stated model, not a claim that human memory has a six-line limit. The notice should say so plainly. It should also not be read as a rule that every song ought to put a distant return before a near one.

### 2.3 Notice notes outside the room's shared range

**Verdict: a useful question, but the phrase “shared range” risks pretending that a room has one simple, universal interval.** A group's usable range depends on the actual singers, register, tessitura, vocal part, octave, key, dynamic, duration and the particular phrase; the intersection of everyone's absolute extremes is not automatically a comfortable singing range. For a mixed room, a single low/high pair may be a crude bound, not a validated measure of singability.

This item cannot be operational until item 3.2 has supplied a real group and a declared range basis. It should show the note and which declared boundary it exceeds, not say the note is unsingable. Never use it to reject a candidate or silently transpose it. If no range is supplied, say “not assessed”; do not manufacture one.

### 2.4 Record where a line came from

**Verdict: the cleanest item.** Recording `melody.lines_made` and `melody.lines_of` is provenance bookkeeping. It repairs the 818 case where a line borrows an earlier line or rhythm but is handed on as “fresh”. That makes later analysis more honest without changing notes. The reported same-seed comparisons on lyrics 78 and 79, 200 builds, with identical notes and all prior record fields unchanged, are a strong direct check for this implementation.

The remaining side door is ordinary metadata leakage: any later generator, selector, or validator could start branching on these fields. Keep them out of all musical decisions; test that removing or changing only these fields cannot change the build. Also distinguish “same melody”, “same rhythm”, and “borrowed contour” if the record currently collapses those into one provenance label. A line that borrows only rhythm is not literally the same line.

### 3.1 Optional intake: what the song says and where it turns

**Verdict: recording the writer's answer is safe; treating “the turn” as an objective, singular fact is not.** A lyric may have a narrative reversal, a change of addressee, a shift from description to judgment, a refrain that reframes earlier words, several local turns, or no identifiable turn. Readers can disagree about the same text. A writer can still answer a useful authorial-intention question, but that answer is not a discovered property of the lyric and cannot be treated as ground truth.

The phrase “where it turns” is answerable if the question means: *which exact word or line do you, the writer, intend as the principal shift, if any?* It is not reliably answerable as an objective reading task without a defined operational criterion and evidence of inter-rater agreement. The intake should allow **none**, **more than one**, and **uncertain**; store a word/line locator and optionally the writer's short explanation. Do not force a turn where none exists.

The proposed “notice when summit or line_shapes put the peak on the other side of the turn from what the sentence implies” is the riskiest item in the list. It compares a declared authorial turn with a musical peak, but “what the sentence implies” is ambiguous and could smuggle a normative story arc into a neutral warning. Make it a literal consistency check against the writer's own declared locator only: *the declared peak location is before/after the writer-declared turn*. Do not infer what the lyric “should” imply, do not call it a mismatch in quality, and do not filter. The engine's map says the design currently stores turn and peak information separately and nothing reconciles them; this notice would remain advisory metadata.

### 3.2 Optional intake: who sings each section

**Verdict: useful and clearly non-operative, but “one / all / both” is a first-pass schema, not a sufficient model of vocal assignment.** “Both” needs a definition: lead plus group in unison? Alternating? Call-and-response? Harmony? Doubled lead? A soloist joined only on the final phrase? The same section may change singer by line, and a singer may be present without singing every note. Section-level labels can hide precisely the distinction the intake is meant to expose.

At minimum define the three values explicitly and allow a per-line override or a structured role if the writer needs it. Do not imply that “all” means congregation unless that is what the writer selected. The range should be entered for the actual group, not filled with B-flat 3 to D5 as a generic default. The maintainer himself says that default was based on general knowledge and has not been sourced in this project. **Remove it.** Ask for the range or mark it unknown. A notice based on an unknown range must say “not assessed.”

The map confirms the live command previously selected one of six solo voices and defaulted to tenor; this optional field can improve the record. But if later wired to key, range, melody, or harmony generation, it is no longer metadata-only and would require a separate approval and sound-invariance review.

## 2. The two paper corrections: accurate or overstated?

- **1.1:** accurate when narrowed to Vickhoff's actual singing/respiration/HRV study. No 65–80 bpm optimum, no tested tempo sweep, no listener-heart-following claim. The small, experienced choir sample and the special mantra instruction matter. The engine's own tempo bands must be called conventions, not empirical findings.
- **1.2:** accurate to call the universal statement contested. Witek et al. did find a medium-syncopation inverted U for funk drum-break ratings of movement desire and pleasure, with listener dance engagement affecting response. That is not a general law for all songs or a universal target. Do not replace one universal claim with an opposite universal claim.

## 3. Are the notices Western custom disguised as finding?

**2.1 is a coding-distance description, not a Western convention. 2.2 is a conditional retention-model calculation, not a Western verse custom. 2.3 is not a finding at all until the actual group's range is specified.** The main danger is not cultural bias in 2.1 or 2.2; it is allowing mathematical descriptions to sound like measured perceptual facts. Label them as counts/model readings, not what listeners hear or prefer. The first-principles page itself correctly says silence is no praise and that none of the notices should be added up.

## 4. What is missing, and what should not be on the list?

**Add:**
1. A single, explicit read-only contract: no item may change candidate generation, candidate order, random-number consumption, filters, scores, selection, pitch, rhythm, chords, or orchestration.
2. An automated regression test across a representative corpus of lyrics/seeds: baseline versus each item absent/present, comparing the complete musical event stream and selection trace. The existing two-lyric checks are a good start, not comprehensive proof.
3. Provenance/versioning for every notice: source rule, source line(s), transformation type, and whether the comparison is pitch, rhythm, contour, or a complete line.
4. Explicit “unknown / none / ambiguous” states for writer intake and room range. Missing information must not be silently replaced with defaults.
5. A clear separation between author-declared interpretation and machine-derived measurement. The writer's “turn” is intention metadata; the peak is a musical fact; neither validates the other.

**Remove or defer:**
1. Remove the B-flat 3–D5 default unless a specific authoritative source and population are named. It is not safe to call this a universal room range.
2. Defer any wording that says a one-note difference is “not heard” or that a room “may take” two lines as one; no evidence is supplied for that perceptual claim.
3. Do not let “turn” become a compulsory field or a machine-inferred truth. It is a writer's optional interpretation.
4. Do not add any of these notices to a quality score, even as a “small weight”. That would violate the maintainer's own rule and revive the very walls-as-score error already rejected.

**Not missing:** another musical-quality metric. The nine items are supposed to correct prose, expose structure, and record writer intent. Adding a tenth notice that quietly ranks songs would undermine the whole design.

## 5. Bottom line

I would approve 1.1, 1.2, 2.1, 2.2, and 2.4 with the wording/scope above; approve 2.3 only as a range-dependent notice with no generic range; approve 3.1 only as optional writer-declared metadata with none/multiple/uncertain choices and a literal non-normative peak comparison; approve 3.2 only after removing the unsupported default range and defining “both”. **I cannot sign off item 1.3 without seeing its actual before/after text.**

No item should change how a song sounds. The safest proof is not another assurance in prose but an automated invariance test that compares the full musical output and selection path with each feature toggled.


## Source-check supplement (16:12 ET): syncopation and room-range corrections

This supplement tightens two points in the audit above after checking the other window's primary-source report and the dedicated room-range source audit.

### Item 1.2: the later groove evidence is specific, not merely a vague near-null

The original Witek et al. (2014) quadratic fits are R²=.3474 for wanting to move and R²=.4267 for pleasure, calculated over mean ratings for 50 synthesized two-bar funk drum breaks. Senn et al. (2024) reanalysed those same data and report R²=.070 for urge-to-move ratings overall; when the 14 experimenter-composed extremes are excluded, the fit is R²=.003 for the 36 idiomatic/repertoire-derived patterns. Their separate new experiment involved 179 listeners and 39 analyzable popular-music drum patterns; the predicted inverted-U for perceived complexity and urge to move was not significant (p=.834). This is why “contested as a universal rule” is the correct verdict. Do not collapse the reanalysis and the new experiment into one result, and do not imply the original Witek result was fabricated.

### Items 1.3 / 2.3 / 3.2: the range has a traceable source, but not the provenance claimed in code

The exact B-flat 3–D5 interval is traceable to Greg Scheer's The Art of Worship: A Musician's Guide to Leading Modern Worship (Baker, 2006), p. 61, cited by Paul Ryan in “Highs and Lows of Singing,” Reformed Worship. It is a **practitioner recommendation**, not an established “convention of hymnal editors”. Ryan's observation that it corresponds to keys in most recent hymnals has no stated sample, hymnal list, count or editor survey. Therefore the code comment's source attribution is inaccurate even though a traceable recommendation exists.

Kuhn, Wachhaus, Moore and Pantle (1979), “Undergraduate Nonmusic Major Vocal Ranges,” Journal of Research in Music Education 27(2), 68–75, DOI 10.2307/3344893, surveyed 597 undergraduate non-music majors. The comfortable-range proportions reported in Ryan's account caution against treating B-flat 3–D5 as a comfortable shared range for most singers in that sample. This is not a representative congregation, so it does not establish a universal replacement range either.

**Correction to the recommendation:** remove the silent default. Ask for the actual group's shared range or record it as unknown. If a preset is useful, expose it as an optional, explicitly named “Scheer (2006) practitioner rule of thumb”, with no implication that it is an empirical norm. The phrase “low voices an octave under” also needs its own source and should not be generalized to an actual mixed congregation without checking the singers.

Dedicated source audit: reports/chatgpt/AUDIT_3_room_range_default.md. No song or code was changed.
