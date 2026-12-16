# Pe: the cue route, derived, with its kill (research vectors, 16 Dec 2026, 11:5x)

Written before any reading, on a bench unread for it: the Open Hymnal Project tunes (public domain; the metre atlas read their stress against the bar, and judging research their range; neither read leaps against stress by hearings). Asked by the maintainer (11:07): "derive it and give it a kill, on a bench unread for it; not as an explanation of 10:28." **The 10:28 rows cannot count for it.**

## The derivation (FRAMEWORK's axioms, one stated assumption)
- HELD = Σ_u P(u decoded) × R(u), with P(u decoded) = Π_k (1 − ℓ_k f_k(u)) (F1, F2) and R(u) rising with u's hearings h_u, concave (F3).
- A unit here is a sung line with its words. A leap puts a melodic accent on the note it lands on (F1: local pitch excursion is a cue). If that note carries an unstressed syllable, the accent cue and the word's stress disagree: a FIT_ACCENT fault, one of the f_k.
- **The cost of one such fault is ℓ × R(u) × (the other factors).** It grows with R(u), so with h_u. The same fault costs more in a line heard more.
- **A leap that lands on a stressed syllable costs nothing in HELD.** With every cue met, HELD has no identity term (FRAMEWORK v24), so a fitting leap and a step count alike.
- **Assumption S (stated, not an axiom):** the settings a tradition keeps have fewer faults where a fault costs more. This is the assumption under every reading of kept songs; it is said here because the route needs it.
- **So:** in kept settings, leaps landing on unstressed syllables are rarer in lines heard more; leaps landing on stressed syllables do not depend on hearings.

## Why refrains, and why the number of stanzas
A verse tune carries a new text each stanza, so its leaps land on different syllables each time; a refrain carries one text. Comparing refrain lines with verse lines would read "one text is easier to fit", not hearings. So the reading is **inside refrains only**: a refrain's text is fixed, and it is heard once for each time it is sung, which differs between hymns. The hearing count of a hymn's refrain, H, is the number of times its words are sung as the hymn is laid out (stanzas × the refrain's repeats in each), read from the file's structure by the harness.

## The measures (notes and words only)
- **Hymns read:** every OHP hymn whose parsed structure has a refrain with one fixed text sung at least twice, under the soprano, public domain by its header (as judging research's range law recorded).
- **One tune, one H (amended 12:1x, before any reading, after test songs' 11:52 check):** hymn tunes are reused across texts of different lengths, so H can belong to the text and not to the tune's setting, and assumption S cannot act through it. **Of record: tunes that carry one text in the bench.** Printed beside: every refrain tune counted once, at its largest H. The harness prints how many tunes each keeps; the under-power line applies to the reading of record.
- **How a refrain is found and counted (made exact 12:5x, before any reading; from `hymn_parse.py`'s format, not from any hymn):** OHP's files put each soprano line's stanzas under it as numbered `w:` lines. **A refrain line is a soprano line with exactly one `w:` line beneath it in a hymn whose other soprano lines carry two or more.** The refrain is the hymn's refrain lines together; it must be at least 4 sung notes. **H = the number of stanzas** (the most `w:` lines under any non-refrain soprano line), times 2 where the refrain's notes sit inside a repeat the parser expands, said. **Two files share a tune** when their refrains' soprano interval strings (rhythm left out) are the same; that is the test for "one text a tune".
- **A leap:** an interval of 5 semitones or more between consecutive sung notes of the soprano within the refrain. Each leap is scored on its landing note.
- **The landing syllable's stress:** by the metre atlas's own rule (`hymn_atlas.word_stresses`: CMU primary or secondary stress counts as stressed; a monosyllable is stressed unless a function word). A leap whose landing syllable has no reading is left out, and the count left out is printed.
- **MISFIT share** of a refrain: leaps landing on unstressed syllables ÷ the refrain's sung notes after the first. **FIT share:** leaps landing on stressed syllables ÷ the same.

## The test of record
- **Spearman's rho between H and the MISFIT share across refrain hymns, one-sided (predicted negative), α .05.**
- **Kill:** rho ≥ 0, or p ≥ .05. Under power (fewer than 20 refrain hymns, or H taking fewer than 3 distinct values): no reading, said.
- **Printed beside, not the test:**
  - rho between H and the FIT share. The route predicts none. A clearly negative one (p < .05) means leaps in general fall with hearings, which the cue route does not derive: the result is then **unsettled**, not a pass, even if MISFIT passes;
  - the same two rhos with each hymn's metre class held (stratified by the atlas's metre);
  - the counts of refrain hymns, of leaps, and of leaps left out.

## What each outcome means
- **Pass (MISFIT falls, FIT does not):** the cue route survives one test it could fail, on a bench it was not drawn from. FRAMEWORK then holds the 10:28 fall as consistent with a derived route; it does not explain 10:28 by it.
- **Kill:** the cue route is withdrawn. The 10:28 fall stays unexplained in FRAMEWORK, and that is said.
- **Unsettled (both fall):** the fall is not the cue route's; FRAMEWORK says it has no derivation for it.

## Limits, said first
- Hymns with more stanzas may be older or of another style. The metre-held rho is printed for that reason; style is not otherwise held.
- Assumption S carries the route. A pass supports S and the cost form together, not either alone.
- The 10:28 rows (our records and CoCoPops) are not read for this rule.

## Power, said first (13:5x, before any reading; `code/pe_power.py`, made-up hymns only; the test itself unchanged)
- Under F3 a refrain's recall R(H) rises with H, concave: R(6)/R(2) is 2.7 at the first fitted set, 1.15 at the second. The derivation fixes this shape of the cost, not how strongly S acts on it (k, the share of the misfit rate removed between H 2 and H 6).
- Chance that the test passes (rho < 0, one-sided p < .05; about 24 notes a refrain; misfit base 8%): with no effect, 0.05 at every N. With k 0.5 it is 0.32, 0.55 and 0.81 at N 20, 40 and 80. With k 0.8 it is 0.70, 0.94 and 1.00.
- **So a kill with fewer than 40 refrain hymns is "killed under power", as with Pd, and is said so;** it withdraws the route by the letter but rules out only a strong effect.
