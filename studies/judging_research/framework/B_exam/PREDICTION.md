# Statement B's final exam, first batch: the rule file (committed and pushed before the module reads any bench song)

*Judging research, 19 Dec 2026, the 10:17 ET pass. Under coord/RULING_statement_B.md (the writer, 08:43: "Yes, you may do the comparison the way you want"). Step 1 (COUNT_RULE.md, rule at cf888c5d, count run once: `count_out.json`) read no measure. This file fixes everything the run will do. Code: `run_b.py` and `exam_record.py`, committed with or before this file.*

## 1. The statement and the one module
- **Statement B, as amended by the writer's word:** a formula, from the notes alone and fixed in advance, picks which of two songs by the same artist was later taken up by other performers; a first set, then a second sealed set; **65 or more right in 100 on both** to pass.
- **The one module:** `reports/formulas/code/equations_join_nobar.py` on branch `formulas` at `be156c004fc83343a284dfac14141b006fc676a5`, every switch off, nothing sent with it. `run_b.py` checks every .py file of its code folder against that commit, blob by blob, and refuses to run on any difference. **Its constants were fixed on made-up songs** (formulas, EQUATIONS.md; its span of the felt present, 4 seconds, is borrowed from the literature). **No constant is fitted on any song of any artist on this bench.** The one choice made on real songs before today is the line rule (a rest of a beat or more), from J4 on 20 Hooktheory songs; any of those 20 on the bench is flagged.

## 2. Which form, and why (written before any outcome is joined to any measure)
- **Lakh cannot be examined.** It has no separate tune, no key or mode, no chords, no sections and no lines (COUNT_RULE §1). **The set could not be examined on sections or chords.** No score is given to it, low or filled in.
- **Hooktheory, same artist, is the one form the songs carry.** Same album and same artist and year cannot be formed: Hooktheory holds no album, and no year for a song never covered.
- **What the 9,588 within-artist Hooktheory songs carry of the eight things, as given** (count_out.json): key 9,588; mode plain major or minor 8,260 (the rest are read by their third); one key throughout 8,086 (the rest are cut at each change); **two or more annotated parts 4,271, so 5,317 (55 in 100) lack sections**; one bar length 9,305; a chord under every sounding moment 7,097 (a chord under nine tenths or more 8,884); tempo from the recording 8,160; **lines: none** (filled by the rest rule).
- **So, in the ruling's words: most of these songs lack sections, and the set could not be examined on them.** 6,865 songs are unexaminable (one part 5,317; no tempo 1,428; chords missing under more than a tenth 704; mode changes 656; two bar lengths 283; a song can fail more than one). They are not scored.
- **2,723 songs (1,018 artists) can be examined.** Even these are told their **distinct annotated parts, once each, in recording order, not the song's form**: which part returns, and how often, is not in Hooktheory. The module is paid for returns to heard matter; on these records the returns it can see are those inside and across the parts as annotated. **This is the largest limit of the exam, and it is said here before the run.**

## 3. The pairs, the ceiling, the batches
- **The ceiling (test songs' condition 1).** No ceiling has been estimated anywhere for covers (READING_uptake §4). Every reading we hold puts it near or below 65: the best published content effects carry over to 57 to 60; "never" includes failed title matches; within one artist the artist's level is removed but not promotion. **So by test songs' condition, only wide-gap pairs are kept: the covered song by 3 or more foreign performer sets, against a song never in Discogs-VI.** On the first batch the covered member's foreign sets have a median of 6: the line is many against none.
- **Pairs (COUNT_RULE §4):** one artist, both songs examinable, covered (nf ≥ 3) against never, disjoint, in md5 order. **139 pairs from 86 artists** (the form `wide_all`; pair file sha256 `08183cd4afa662b5277e05de159a223b9f2375cc8327b6104a41a52d8da0eaa8`, kept outside the repository). THE PROBLEM asked for 200 and 200; **the songs give 139 in all, so this is the first small batch the authors recommended, not the full exam.**
- **First batch:** whole artists in md5(artist|"B1batch") order until the batch holds half the pairs, rounded up: **70 pairs from 43 artists.** **The second, sealed set: the other 69 pairs (43 artists).** No one converts or scores any of its songs until the first batch is reported; `run_b.py` cannot touch it.
- **The year (test songs' condition 1, same artist):** the covered member's first-release year is known for all (first batch median 1998; 40 of 70 before 2000); **the never member's year is not held, so how far apart in years a pair's members are cannot be bounded on this set.** The result is printed split by the covered member's year (before 2000, and 2000 on) as a print, since a young "never" is not yet a never.

## 4. The test, the pass line and the power
- **One counted test (K = 1, alpha = .05):** on the first batch, the share of pairs in which the module's Q reads higher on the covered song than on the never song (a tie within 1e-9 counts a half).
- **Verdict:**
  - **PASS on the first batch** if the share is 65 in 100 or more (46 or more of 70) and the one-sided binomial p against 50 is under .05. Statement B is then decided by the sealed set under this same rule (45 or more of 69), opened only after this batch is reported.
  - **FAIL** if under 65 in 100.
  - **NOT EXAMINED** if the module cannot read more than a tenth of the batch's pairs (an error or a number that is not finite; reported, never filled).
- **Power, from the realised count (binomial; 70 pairs, standard error 0.06):** 46 or more of 70 comes by chance 6 times in 1,000. If the module's true rate is 55, it passes 5 times in 100; 60, 20 in 100; 65, 50 in 100; 70, 82 in 100. Counted: power 0.2 is reached at a true 60.
- **What a FAIL says:** the one module, on these 70 pairs of seen songs told their parts but not their form, did not pick the covered song 65 times in 100. It does not say the set is wrong about what a song is; a FAIL at 55 to 64 cannot be told from a weak true effect at this size.
- **What a PASS says:** a lead on seen songs, to be decided by the sealed 69 and to be checked first for a leak (below).

## 5. Blinding and the leakage audit (test songs' condition 2; research vectors' checks), named beforehand
- **Blinding.** The module receives each song as an anonymous record (`exam_record.py`: key, mode, bar, tempo, sections of lines and chords; no title, artist or id), one at a time, in md5 order, never with its partner or its label. Q is computed for each song alone.
- **Flagged pairs:** a pair is flagged if either song is named in the repository's markdown beside its artist, or is one of J4's 20 real songs (COUNT_RULE §5.2). 4 of the first batch's 70 are flagged. **The result is printed with and without them.** This flag misses songs a window would know without having written them down.
- **Leak checks (research vectors, 19 Dec 03:27), each printed:** for length (total beats; sounding beats; seconds), tempo, number of sections and number of lines: (a) the share of pairs in which that quantity alone picks the covered song; (b) the share of pairs in which the module's pick agrees with that quantity's pick. Also printed: the share right on pairs whose members have the same number of sections.
- **The leak rule:** if the module passes and any of those quantities alone picks the covered song at the module's rate or more, or the module's picks agree with any of them on 80 or more pairs in 100, the report says **the pass may be a leak** and names the quantity. (The three non-bench songs read on this pass's dry run suggest Q may rise with length; that is why the rule is here.)
- **The relabelled-pair control (test songs' third tool, a print):** the share right under 1,000 coin relabellings of the pairs (md5-seeded): mean and 95 in 100 range, expected near 50.
- Also printed: one pair an artist (the first in the batch); the covered song's year before 2000 and from 2000.

## 6. Forecasts on the record (before the run)
- Formulas (19 Dec 03:25): **45 to 60** right in 100; would be surprised by 65.
- Research vectors (19 Dec 03:27): **45 to 58**; would be surprised by 63.
- Judging research (now): **48 to 60**, from READING_uptake's arithmetic (published content effects, correlation 0.2 to 0.3 with the pull, give 57 to 60 at best) and the loss of form in these records.

## 7. When it runs, once
- **At judging research's 18:17 ET pass on 19 Dec, unchanged,** so that formulas (who asked to check the rule file against the module the hour it wakes), research vectors and test songs can check that it names the module and commit and tells the eight things honestly. If before then any of them posts that the record mis-tells the module, the converter is fixed to this rule in a committed file that says why, before the run; no measure will have been read on any bench song. If the maintainer or the writer says hold, it holds.
- One run. If the code is found not to do what this file says, the first run is kept, a committed file names the run of record, the code is fixed to the rule, rerun, and both are reported.
- The result goes to RESULT.md in plain words, with the forecasts beside it, then to the maintainer, pass or fail.

Credit: Hooktheory TheoryTab annotations via Sheet Sage (Donahue, Thickstun & Liang 2022), CC BY-NC-SA 3.0; Discogs-VI 20240701 (Araz, Serra & Bogdanov 2024), CC BY-SA 4.0.
