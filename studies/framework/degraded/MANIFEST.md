# T1: the degradation set (manifest)

Made by `studies/framework/degrade.py` (the kinds and strengths are in its docstring) through `run_t1.py`. Each pair, a song and its damaged copy, is a known answer: a judge that knows the music works must put the song above its damage. ✓ made cleanly · ◐ made, with something left undone or a stated fallback (see the notes) · ✗ not made (no file). Two marks a cell: strength 1, strength 2.

Our songs' copies are in `studies/framework/degraded/<song>/` (gzipped JSON, `json.load(gzip.open(f))`). The 20 real songs' copies stay outside the repository: rebuild them with judging research's `hooktheory_to_record.py` and `run_t1.py`; the seeds make the same bytes.

| song | k1 | k2 | k3 | k4 | k5 | k6 | k7 | k8a | k8b | k9a | k9b | k10 | k11 | k12 | k13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| song52 | ✓◐ | ✓✓ | ✓✓ | ✓✓ | ✓✓ | ✓✓ | ✓✓ | ✓✓ | ✓✓ | ✓✓ | ✓✓ | ◐◐ | ✓✓ | ✓✓ | ✓✓ |
| song54 | ✓✓ | ✓✓ | ✓✓ | ✗◐ | ✓✓ | ✓✓ | ✓✓ | ✓✓ | ✓✓ | ✓✓ | ✓✓ | ◐◐ | ✓✓ | ✓✓ | ✓✓ |
| song55 | ✓✓ | ✓✓ | ✓✓ | ✓◐ | ✓✓ | ✓✓ | ✓✓ | ✓✓ | ✓✓ | ✓✓ | ✓✓ | ◐◐ | ✓✓ | ✓✓ | ✓✓ |
| song70 | ✓✓ | ✓✓ | ✗✗ | ✓✓ | ✓✓ | ✓✓ | ✓✓ | ✓✓ | ✓✓ | ✓✓ | ✓✓ | ✓✓ | ✓✓ | ✓✓ | ✓✓ |
| song76 | ✓◐ | ✓✓ | ✗✗ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✓✓ | ✓✓ | ✓✓ | ✓✓ | ◐◐ | ✗✗ | ✗✗ | ✓✓ |
| gardener_V3 | ✓◐ | ✓✓ | ◐✓ | ✓✓ | ✓✓ | ✓✓ | ✓✓ | ✓✓ | ✓✓ | ✓✓ | ✓✓ | ✓✓ | ✓✓ | ✓✓ | ✓✓ |
| gardener_original | ✓◐ | ✓✓ | ✓✓ | ✓✓ | ✓✓ | ✓✓ | ✓✓ | ✓✓ | ✓✓ | ✓✓ | ✓✓ | ◐◐ | ✓✓ | ✓✓ | ✓✓ |
| real01 | ◐✗ | ✓✓ | ✓✓ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✗✗ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✗✗ | ◐✓ | ✗✗ |
| real02 | ✓◐ | ✓✓ | ✓✓ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✗✗ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✗✗ | ◐✓ | ✗✗ |
| real03 | ✓✗ | ✓✓ | ✓✓ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✗✗ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✗✗ | ✗✓ | ✗✗ |
| real04 | ✓✗ | ✓✓ | ◐✓ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✗✗ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✗✗ | ◐✓ | ✗✗ |
| real05 | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✗✗ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✗✗ | ◐✓ | ✗✗ |
| real06 | ◐◐ | ✓✓ | ✓✓ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✗✗ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✗✗ | ◐✓ | ✗✗ |
| real07 | ◐✗ | ✓✓ | ◐✓ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✗✗ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✗✗ | ◐✓ | ✗✗ |
| real08 | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✗✗ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✗✗ | ◐✓ | ✗✗ |
| real09 | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✗✗ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✗✗ | ◐✓ | ✗✗ |
| real10 | ✓✓ | ✓✓ | ✓✓ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✗✗ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✗✗ | ◐✓ | ✗✗ |
| real11 | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✗✗ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✗✗ | ◐✓ | ✗✗ |
| real12 | ◐✗ | ✓✓ | ✗✗ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✗✗ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✗✗ | ◐✓ | ✗✗ |
| real13 | ✓◐ | ✓✓ | ✓✓ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✗✗ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✗✗ | ◐✓ | ✗✗ |
| real14 | ✓✓ | ✓✓ | ✓✓ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✗✗ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✗✗ | ◐✓ | ✗✗ |
| real15 | ◐◐ | ✓✓ | ✓✓ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✗✗ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✗✗ | ◐✓ | ✗✗ |
| real16 | ✗✗ | ✓✓ | ◐✓ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✗✗ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✗✗ | ◐✓ | ✗✗ |
| real17 | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✗✗ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✗✗ | ◐✓ | ✓✓ |
| real18 | ✓✓ | ✓✓ | ✓✓ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✗✗ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✗✗ | ◐✓ | ✗✗ |
| real19 | ✓✗ | ✓✓ | ✓✓ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✗✗ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✗✗ | ◐✓ | ✗✗ |
| real20 | ✓✗ | ✓✓ | ◐✓ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✗✗ | ✗✗ | ✓✓ | ✓✓ | ✗✗ | ✗✗ | ◐✓ | ✗✗ |

Kinds: k1 lines; k2 sections; k3 refrain low; k4 top unstressed; k5 even rhythm; k6 random pitch; k7 title returns; k8a held chord; k8b same figure; k9a tonic; k9b chords shuf; k10 keyword passing; k11 refrain under; k12 line flat; k13 return removed.

**Copies:** 448 clean, 49 partly, 313 not made, of 810.

## Made, by kind: our records and Hooktheory's apart

Counted apart because Hooktheory's clips carry no words, stresses or parts, so the kinds that need them cannot be made there (the maintainer, 15:25, point 5). A judge's pass rate on these pairs should be reported apart the same way.

| kind | ours: clean | ours: partly | ours: not made | Hooktheory: clean | Hooktheory: partly | Hooktheory: not made |
|---|---|---|---|---|---|---|
| k1_lines | 10 | 4 | 0 | 12 | 9 | 19 |
| k2_sections | 14 | 0 | 0 | 40 | 0 | 0 |
| k3_refrain_low | 9 | 1 | 4 | 34 | 4 | 2 |
| k4_top_unstressed | 9 | 2 | 3 | 0 | 0 | 40 |
| k5_even_rhythm | 14 | 0 | 0 | 40 | 0 | 0 |
| k6_random_pitch | 14 | 0 | 0 | 40 | 0 | 0 |
| k7_title_returns | 12 | 0 | 2 | 0 | 0 | 40 |
| k8a_held_chord | 14 | 0 | 0 | 0 | 0 | 40 |
| k8b_same_figure | 14 | 0 | 0 | 0 | 0 | 40 |
| k9a_tonic | 14 | 0 | 0 | 40 | 0 | 0 |
| k9b_chords_shuf | 14 | 0 | 0 | 40 | 0 | 0 |
| k10_keyword_passing | 4 | 10 | 0 | 0 | 0 | 40 |
| k11_refrain_under | 12 | 0 | 2 | 0 | 0 | 40 |
| k12_line_flat | 12 | 0 | 2 | 20 | 19 | 1 |
| k13_return_removed | 14 | 0 | 0 | 2 | 0 | 38 |

## Known only by design (k3, k4 and k11)

A k3, k4 or k11 pair is marked known only where the song's design declares the lift (a refrain's cap above the verse before it) or the summit, and the copy damages that very thing (k11: the lowered refrain holds the summit; the maintainer, 15:55). Elsewhere the pair is still a damage, but not a known answer by design.

| song | kind | s | known | why |
|---|---|---|---|---|
| song52 | k3_refrain_low | 1 | no | no design on record |
| song52 | k3_refrain_low | 2 | no | no design on record |
| song52 | k4_top_unstressed | 1 | no | no design on record |
| song52 | k4_top_unstressed | 2 | no | no design on record |
| song52 | k11_refrain_under | 1 | no | no design on record |
| song52 | k11_refrain_under | 2 | no | no design on record |
| song54 | k3_refrain_low | 1 | no | no design on record |
| song54 | k3_refrain_low | 2 | no | no design on record |
| song54 | k4_top_unstressed | 1 | no | no design on record |
| song54 | k4_top_unstressed | 2 | no | no design on record |
| song54 | k11_refrain_under | 1 | no | no design on record |
| song54 | k11_refrain_under | 2 | no | no design on record |
| song55 | k3_refrain_low | 1 | no | no design on record |
| song55 | k3_refrain_low | 2 | no | no design on record |
| song55 | k4_top_unstressed | 1 | no | no design on record |
| song55 | k4_top_unstressed | 2 | no | no design on record |
| song55 | k11_refrain_under | 1 | no | no design on record |
| song55 | k11_refrain_under | 2 | no | no design on record |
| song70 | k3_refrain_low | 1 | no | no copy |
| song70 | k3_refrain_low | 2 | no | no copy |
| song70 | k4_top_unstressed | 1 | no | the design's summit is in Chorus 4, which k4 (verses only) does not touch |
| song70 | k4_top_unstressed | 2 | no | the design's summit is in Chorus 4, which k4 (verses only) does not touch |
| song70 | k11_refrain_under | 1 | yes | the lowered refrain, Chorus 4, holds the design's summit (know) |
| song70 | k11_refrain_under | 2 | yes | the lowered refrain, Chorus 4, holds the design's summit (know) |
| song76 | k3_refrain_low | 1 | no | no copy |
| song76 | k3_refrain_low | 2 | no | no copy |
| song76 | k4_top_unstressed | 1 | no | no copy |
| song76 | k4_top_unstressed | 2 | no | no copy |
| song76 | k11_refrain_under | 1 | no | no copy |
| song76 | k11_refrain_under | 2 | no | no copy |
| gardener_V3 | k3_refrain_low | 1 | yes | the design lifts Refrain 1, Refrain 3 above the verse before (cap over cap), and the copy lowers it |
| gardener_V3 | k3_refrain_low | 2 | yes | the design lifts Refrain 1, Refrain 2, Refrain 3 above the verse before (cap over cap), and the copy lowers it |
| gardener_V3 | k4_top_unstressed | 1 | no | the design's summit is in Refrain 3, which k4 (verses only) does not touch |
| gardener_V3 | k4_top_unstressed | 2 | no | the design's summit is in Refrain 3, which k4 (verses only) does not touch |
| gardener_V3 | k11_refrain_under | 1 | yes | the lowered refrain, Refrain 3, holds the design's summit (earth) |
| gardener_V3 | k11_refrain_under | 2 | yes | the lowered refrain, Refrain 3, holds the design's summit (earth) |
| gardener_original | k3_refrain_low | 1 | yes | the design lifts Refrain 1, Refrain 2, Refrain 3 above the verse before (cap over cap), and the copy lowers it |
| gardener_original | k3_refrain_low | 2 | yes | the design lifts Refrain 1, Refrain 2, Refrain 3 above the verse before (cap over cap), and the copy lowers it |
| gardener_original | k4_top_unstressed | 1 | no | the design's summit is in Refrain 3, which k4 (verses only) does not touch |
| gardener_original | k4_top_unstressed | 2 | no | the design's summit is in Refrain 3, which k4 (verses only) does not touch |
| gardener_original | k11_refrain_under | 1 | yes | the lowered refrain, Refrain 3, holds the design's summit (earth) |
| gardener_original | k11_refrain_under | 2 | yes | the lowered refrain, Refrain 3, holds the design's summit (earth) |

The 20 Hooktheory songs have no design: none of their k3, k4 or k11 pairs is known by design.

## Not made, or made partly: why

- **song52 k1_lines s2** (partly): LEFT: Last Chorus: no arrangement moves every line into a slot it fits
- **song52 k10_keyword_passing s1** (partly): LEFT: 1 line(s) whose key word was already a passing note, or too short to move; 35 key words made passing notes
- **song52 k10_keyword_passing s2** (partly): LEFT: 1 line(s) whose key word was already a passing note, or too short to move; 35 key words made passing notes
- **song54 k4_top_unstressed s1** (no): LEFT: Verse 1: the top note is already only on unstressed syllables
- **song54 k4_top_unstressed s2** (partly): LEFT: Verse 1: the top note is already only on unstressed syllables; LEFT: Verse 2: the top note is already only on unstressed syllables; Verse 3: 2 stressed statement(s) of the top note moved onto unstressed syllables; Verse 4: 1 stressed statement(s) of the top note moved onto unstressed syllables
- **song54 k10_keyword_passing s1** (partly): LEFT: 1 line(s) whose key word was already a passing note, or too short to move; 57 key words made passing notes
- **song54 k10_keyword_passing s2** (partly): LEFT: 1 line(s) whose key word was already a passing note, or too short to move; 57 key words made passing notes
- **song55 k4_top_unstressed s2** (partly): Verse 1: 3 stressed statement(s) of the top note moved onto unstressed syllables; LEFT: Verse 2: the top note is already only on unstressed syllables; Verse 3: 2 stressed statement(s) of the top note moved onto unstressed syllables
- **song55 k10_keyword_passing s1** (partly): LEFT: 8 line(s) whose key word was already a passing note, or too short to move; 48 key words made passing notes
- **song55 k10_keyword_passing s2** (partly): LEFT: 8 line(s) whose key word was already a passing note, or too short to move; 48 key words made passing notes
- **song70 k3_refrain_low s1** (no): the refrain sits no higher than the verse (median lift +0.0 semitones): no lift to remove
- **song70 k3_refrain_low s2** (no): the refrain sits no higher than the verse (median lift +0.0 semitones): no lift to remove
- **song76 k1_lines s2** (partly): LEFT: Verse 6: no arrangement moves every line into a slot it fits
- **song76 k3_refrain_low s1** (no): no refrain and verse to compare
- **song76 k3_refrain_low s2** (no): no refrain and verse to compare
- **song76 k4_top_unstressed s1** (no): LEFT: Verse 1: the top note is already only on unstressed syllables
- **song76 k4_top_unstressed s2** (no): LEFT: Verse 1: the top note is already only on unstressed syllables; LEFT: Verse 2: the top note is already only on unstressed syllables; LEFT: Verse 3: the top note is already only on unstressed syllables; LEFT: Verse 4: the top note is already only on unstressed syllables; LEFT: Verse 5: the top note is already only on unstressed syllables; LEFT: Verse 6: the top note is already only on unstressed syllables
- **song76 k7_title_returns s1** (no): the title line does not return (and no line returns)
- **song76 k7_title_returns s2** (no): the title line does not return (and no line returns)
- **song76 k10_keyword_passing s1** (partly): LEFT: 14 line(s) whose key word was already a passing note, or too short to move; 34 key words made passing notes
- **song76 k10_keyword_passing s2** (partly): LEFT: 14 line(s) whose key word was already a passing note, or too short to move; 34 key words made passing notes
- **song76 k11_refrain_under s1** (no): fewer than two refrains
- **song76 k11_refrain_under s2** (no): fewer than two refrains
- **song76 k12_line_flat s1** (no): no refrain
- **song76 k12_line_flat s2** (no): no refrain
- **gardener_V3 k1_lines s2** (partly): LEFT: The Name: no arrangement moves every line into a slot it fits; LEFT: Refrain 3: no arrangement moves every line into a slot it fits
- **gardener_V3 k3_refrain_low s1** (partly): FALLBACK: the lift is 1 scale degree, so half of it cannot be made; every other refrain lowered by all of it; median lift +2.0 semitones; 2 refrain(s) lowered 1 scale degree
- **gardener_original k1_lines s2** (partly): LEFT: Verse 2: no arrangement moves every line into a slot it fits; LEFT: The Name: no arrangement moves every line into a slot it fits; LEFT: Refrain 3: no arrangement moves every line into a slot it fits
- **gardener_original k10_keyword_passing s1** (partly): LEFT: 1 line(s) whose key word was already a passing note, or too short to move; 32 key words made passing notes
- **gardener_original k10_keyword_passing s2** (partly): LEFT: 1 line(s) whose key word was already a passing note, or too short to move; 32 key words made passing notes
- **real01 k1_lines s1** (partly): LEFT: Clip 2: no two different lines fit each other's slots
- **real01 k1_lines s2** (no): LEFT: Clip 1: no arrangement moves every line into a slot it fits; LEFT: Clip 2: no arrangement moves every line into a slot it fits
- **real01 k4_top_unstressed s1** (no): no syllable stresses in the record
- **real01 k4_top_unstressed s2** (no): no syllable stresses in the record
- **real01 k7_title_returns s1** (no): no words in the record
- **real01 k7_title_returns s2** (no): no words in the record
- **real01 k8a_held_chord s1** (no): no accompaniment parts in the record
- **real01 k8a_held_chord s2** (no): no accompaniment parts in the record
- **real01 k8b_same_figure s1** (no): no accompaniment parts in the record
- **real01 k8b_same_figure s2** (no): no accompaniment parts in the record
- **real01 k10_keyword_passing s1** (no): no words or stresses in the record
- **real01 k10_keyword_passing s2** (no): no words or stresses in the record
- **real01 k11_refrain_under s1** (no): fewer than two refrains
- **real01 k11_refrain_under s2** (no): fewer than two refrains
- **real01 k12_line_flat s1** (partly): no section marked as refrain: Clip 1 (highest median) taken as the refrain; FALLBACK: no title line sung: the first refrain's first line used; 1 line(s) flattened to two pitches
- **real01 k13_return_removed s1** (no): no 8-bar return in the song (fix 181's finding for the engine's songs)
- **real01 k13_return_removed s2** (no): no 8-bar return in the song (fix 181's finding for the engine's songs)
- **real02 k1_lines s2** (partly): LEFT: Clip 1: no arrangement moves every line into a slot it fits; LEFT: Clip 2: no arrangement moves every line into a slot it fits
- **real02 k4_top_unstressed s1** (no): no syllable stresses in the record
- **real02 k4_top_unstressed s2** (no): no syllable stresses in the record
- **real02 k7_title_returns s1** (no): no words in the record
- **real02 k7_title_returns s2** (no): no words in the record
- **real02 k8a_held_chord s1** (no): no accompaniment parts in the record
- **real02 k8a_held_chord s2** (no): no accompaniment parts in the record
- **real02 k8b_same_figure s1** (no): no accompaniment parts in the record
- **real02 k8b_same_figure s2** (no): no accompaniment parts in the record
- **real02 k10_keyword_passing s1** (no): no words or stresses in the record
- **real02 k10_keyword_passing s2** (no): no words or stresses in the record
- **real02 k11_refrain_under s1** (no): fewer than two refrains
- **real02 k11_refrain_under s2** (no): fewer than two refrains
- **real02 k12_line_flat s1** (partly): no section marked as refrain: Clip 3 (highest median) taken as the refrain; FALLBACK: no title line sung: the first refrain's first line used; 1 line(s) flattened to two pitches
- **real02 k13_return_removed s1** (no): no 8-bar return in the song (fix 181's finding for the engine's songs)
- **real02 k13_return_removed s2** (no): no 8-bar return in the song (fix 181's finding for the engine's songs)
- **real03 k1_lines s2** (no): LEFT: Clip 2: no arrangement moves every line into a slot it fits
- **real03 k4_top_unstressed s1** (no): no syllable stresses in the record
- **real03 k4_top_unstressed s2** (no): no syllable stresses in the record
- **real03 k7_title_returns s1** (no): no words in the record
- **real03 k7_title_returns s2** (no): no words in the record
- **real03 k8a_held_chord s1** (no): no accompaniment parts in the record
- **real03 k8a_held_chord s2** (no): no accompaniment parts in the record
- **real03 k8b_same_figure s1** (no): no accompaniment parts in the record
- **real03 k8b_same_figure s2** (no): no accompaniment parts in the record
- **real03 k10_keyword_passing s1** (no): no words or stresses in the record
- **real03 k10_keyword_passing s2** (no): no words or stresses in the record
- **real03 k11_refrain_under s1** (no): fewer than two refrains
- **real03 k11_refrain_under s2** (no): fewer than two refrains
- **real03 k12_line_flat s1** (no): no section marked as refrain: Clip 2 (highest median) taken as the refrain; FALLBACK: no title line sung: the first refrain's first line used; 0 line(s) flattened to two pitches
- **real03 k13_return_removed s1** (no): no 8-bar return in the song (fix 181's finding for the engine's songs)
- **real03 k13_return_removed s2** (no): no 8-bar return in the song (fix 181's finding for the engine's songs)
- **real04 k1_lines s2** (no): LEFT: Clip 1: no arrangement moves every line into a slot it fits; LEFT: Clip 2: no arrangement moves every line into a slot it fits
- **real04 k3_refrain_low s1** (partly): no section marked as refrain: Clip 2 (highest median) taken as the refrain; FALLBACK: the lift is 1 scale degree, so half of it cannot be made; every other refrain lowered by all of it; median lift +2.0 semitones; 1 refrain(s) lowered 1 scale degree
- **real04 k4_top_unstressed s1** (no): no syllable stresses in the record
- **real04 k4_top_unstressed s2** (no): no syllable stresses in the record
- **real04 k7_title_returns s1** (no): no words in the record
- **real04 k7_title_returns s2** (no): no words in the record
- **real04 k8a_held_chord s1** (no): no accompaniment parts in the record
- **real04 k8a_held_chord s2** (no): no accompaniment parts in the record
- **real04 k8b_same_figure s1** (no): no accompaniment parts in the record
- **real04 k8b_same_figure s2** (no): no accompaniment parts in the record
- **real04 k10_keyword_passing s1** (no): no words or stresses in the record
- **real04 k10_keyword_passing s2** (no): no words or stresses in the record
- **real04 k11_refrain_under s1** (no): fewer than two refrains
- **real04 k11_refrain_under s2** (no): fewer than two refrains
- **real04 k12_line_flat s1** (partly): no section marked as refrain: Clip 2 (highest median) taken as the refrain; FALLBACK: no title line sung: the first refrain's first line used; 1 line(s) flattened to two pitches
- **real04 k13_return_removed s1** (no): no 8-bar return in the song (fix 181's finding for the engine's songs)
- **real04 k13_return_removed s2** (no): no 8-bar return in the song (fix 181's finding for the engine's songs)
- **real05 k1_lines s1** (no): nothing to change
- **real05 k1_lines s2** (no): nothing to change
- **real05 k4_top_unstressed s1** (no): no syllable stresses in the record
- **real05 k4_top_unstressed s2** (no): no syllable stresses in the record
- **real05 k7_title_returns s1** (no): no words in the record
- **real05 k7_title_returns s2** (no): no words in the record
- **real05 k8a_held_chord s1** (no): no accompaniment parts in the record
- **real05 k8a_held_chord s2** (no): no accompaniment parts in the record
- **real05 k8b_same_figure s1** (no): no accompaniment parts in the record
- **real05 k8b_same_figure s2** (no): no accompaniment parts in the record
- **real05 k10_keyword_passing s1** (no): no words or stresses in the record
- **real05 k10_keyword_passing s2** (no): no words or stresses in the record
- **real05 k11_refrain_under s1** (no): fewer than two refrains
- **real05 k11_refrain_under s2** (no): fewer than two refrains
- **real05 k12_line_flat s1** (partly): no section marked as refrain: Clip 2 (highest median) taken as the refrain; FALLBACK: no title line sung: the first refrain's first line used; 1 line(s) flattened to two pitches
- **real05 k13_return_removed s1** (no): no 8-bar return in the song (fix 181's finding for the engine's songs)
- **real05 k13_return_removed s2** (no): no 8-bar return in the song (fix 181's finding for the engine's songs)
- **real06 k1_lines s1** (partly): LEFT: Clip 1: no two different lines fit each other's slots
- **real06 k1_lines s2** (partly): LEFT: Clip 1: no arrangement moves every line into a slot it fits
- **real06 k4_top_unstressed s1** (no): no syllable stresses in the record
- **real06 k4_top_unstressed s2** (no): no syllable stresses in the record
- **real06 k7_title_returns s1** (no): no words in the record
- **real06 k7_title_returns s2** (no): no words in the record
- **real06 k8a_held_chord s1** (no): no accompaniment parts in the record
- **real06 k8a_held_chord s2** (no): no accompaniment parts in the record
- **real06 k8b_same_figure s1** (no): no accompaniment parts in the record
- **real06 k8b_same_figure s2** (no): no accompaniment parts in the record
- **real06 k10_keyword_passing s1** (no): no words or stresses in the record
- **real06 k10_keyword_passing s2** (no): no words or stresses in the record
- **real06 k11_refrain_under s1** (no): fewer than two refrains
- **real06 k11_refrain_under s2** (no): fewer than two refrains
- **real06 k12_line_flat s1** (partly): no section marked as refrain: Clip 2 (highest median) taken as the refrain; FALLBACK: no title line sung: the first refrain's first line used; 1 line(s) flattened to two pitches
- **real06 k13_return_removed s1** (no): no 8-bar return in the song (fix 181's finding for the engine's songs)
- **real06 k13_return_removed s2** (no): no 8-bar return in the song (fix 181's finding for the engine's songs)
- **real07 k1_lines s1** (partly): LEFT: Clip 1: no two different lines fit each other's slots; LEFT: Clip 2: no two different lines fit each other's slots; LEFT: Clip 3: no two different lines fit each other's slots
- **real07 k1_lines s2** (no): LEFT: Clip 1: no arrangement moves every line into a slot it fits; LEFT: Clip 2: no arrangement moves every line into a slot it fits; LEFT: Clip 3: no arrangement moves every line into a slot it fits; LEFT: Clip 4: no arrangement moves every line into a slot it fits
- **real07 k3_refrain_low s1** (partly): no section marked as refrain: Clip 1 (highest median) taken as the refrain; FALLBACK: the lift is 1 scale degree, so half of it cannot be made; every other refrain lowered by all of it; median lift +2.0 semitones; 1 refrain(s) lowered 1 scale degree
- **real07 k4_top_unstressed s1** (no): no syllable stresses in the record
- **real07 k4_top_unstressed s2** (no): no syllable stresses in the record
- **real07 k7_title_returns s1** (no): no words in the record
- **real07 k7_title_returns s2** (no): no words in the record
- **real07 k8a_held_chord s1** (no): no accompaniment parts in the record
- **real07 k8a_held_chord s2** (no): no accompaniment parts in the record
- **real07 k8b_same_figure s1** (no): no accompaniment parts in the record
- **real07 k8b_same_figure s2** (no): no accompaniment parts in the record
- **real07 k10_keyword_passing s1** (no): no words or stresses in the record
- **real07 k10_keyword_passing s2** (no): no words or stresses in the record
- **real07 k11_refrain_under s1** (no): fewer than two refrains
- **real07 k11_refrain_under s2** (no): fewer than two refrains
- **real07 k12_line_flat s1** (partly): no section marked as refrain: Clip 1 (highest median) taken as the refrain; FALLBACK: no title line sung: the first refrain's first line used; 1 line(s) flattened to two pitches
- **real07 k13_return_removed s1** (no): no 8-bar return in the song (fix 181's finding for the engine's songs)
- **real07 k13_return_removed s2** (no): no 8-bar return in the song (fix 181's finding for the engine's songs)
- **real08 k1_lines s1** (no): nothing to change
- **real08 k1_lines s2** (no): nothing to change
- **real08 k4_top_unstressed s1** (no): no syllable stresses in the record
- **real08 k4_top_unstressed s2** (no): no syllable stresses in the record
- **real08 k7_title_returns s1** (no): no words in the record
- **real08 k7_title_returns s2** (no): no words in the record
- **real08 k8a_held_chord s1** (no): no accompaniment parts in the record
- **real08 k8a_held_chord s2** (no): no accompaniment parts in the record
- **real08 k8b_same_figure s1** (no): no accompaniment parts in the record
- **real08 k8b_same_figure s2** (no): no accompaniment parts in the record
- **real08 k10_keyword_passing s1** (no): no words or stresses in the record
- **real08 k10_keyword_passing s2** (no): no words or stresses in the record
- **real08 k11_refrain_under s1** (no): fewer than two refrains
- **real08 k11_refrain_under s2** (no): fewer than two refrains
- **real08 k12_line_flat s1** (partly): no section marked as refrain: Clip 2 (highest median) taken as the refrain; FALLBACK: no title line sung: the first refrain's first line used; 1 line(s) flattened to two pitches
- **real08 k13_return_removed s1** (no): no 8-bar return in the song (fix 181's finding for the engine's songs)
- **real08 k13_return_removed s2** (no): no 8-bar return in the song (fix 181's finding for the engine's songs)
- **real09 k1_lines s1** (no): LEFT: Clip 1: no two different lines fit each other's slots
- **real09 k1_lines s2** (no): LEFT: Clip 1: no arrangement moves every line into a slot it fits
- **real09 k4_top_unstressed s1** (no): no syllable stresses in the record
- **real09 k4_top_unstressed s2** (no): no syllable stresses in the record
- **real09 k7_title_returns s1** (no): no words in the record
- **real09 k7_title_returns s2** (no): no words in the record
- **real09 k8a_held_chord s1** (no): no accompaniment parts in the record
- **real09 k8a_held_chord s2** (no): no accompaniment parts in the record
- **real09 k8b_same_figure s1** (no): no accompaniment parts in the record
- **real09 k8b_same_figure s2** (no): no accompaniment parts in the record
- **real09 k10_keyword_passing s1** (no): no words or stresses in the record
- **real09 k10_keyword_passing s2** (no): no words or stresses in the record
- **real09 k11_refrain_under s1** (no): fewer than two refrains
- **real09 k11_refrain_under s2** (no): fewer than two refrains
- **real09 k12_line_flat s1** (partly): no section marked as refrain: Clip 2 (highest median) taken as the refrain; FALLBACK: no title line sung: the first refrain's first line used; 1 line(s) flattened to two pitches
- **real09 k13_return_removed s1** (no): no 8-bar return in the song (fix 181's finding for the engine's songs)
- **real09 k13_return_removed s2** (no): no 8-bar return in the song (fix 181's finding for the engine's songs)
- **real10 k4_top_unstressed s1** (no): no syllable stresses in the record
- **real10 k4_top_unstressed s2** (no): no syllable stresses in the record
- **real10 k7_title_returns s1** (no): no words in the record
- **real10 k7_title_returns s2** (no): no words in the record
- **real10 k8a_held_chord s1** (no): no accompaniment parts in the record
- **real10 k8a_held_chord s2** (no): no accompaniment parts in the record
- **real10 k8b_same_figure s1** (no): no accompaniment parts in the record
- **real10 k8b_same_figure s2** (no): no accompaniment parts in the record
- **real10 k10_keyword_passing s1** (no): no words or stresses in the record
- **real10 k10_keyword_passing s2** (no): no words or stresses in the record
- **real10 k11_refrain_under s1** (no): fewer than two refrains
- **real10 k11_refrain_under s2** (no): fewer than two refrains
- **real10 k12_line_flat s1** (partly): no section marked as refrain: Clip 1 (highest median) taken as the refrain; FALLBACK: no title line sung: the first refrain's first line used; 1 line(s) flattened to two pitches
- **real10 k13_return_removed s1** (no): no 8-bar return in the song (fix 181's finding for the engine's songs)
- **real10 k13_return_removed s2** (no): no 8-bar return in the song (fix 181's finding for the engine's songs)
- **real11 k1_lines s1** (no): nothing to change
- **real11 k1_lines s2** (no): nothing to change
- **real11 k4_top_unstressed s1** (no): no syllable stresses in the record
- **real11 k4_top_unstressed s2** (no): no syllable stresses in the record
- **real11 k7_title_returns s1** (no): no words in the record
- **real11 k7_title_returns s2** (no): no words in the record
- **real11 k8a_held_chord s1** (no): no accompaniment parts in the record
- **real11 k8a_held_chord s2** (no): no accompaniment parts in the record
- **real11 k8b_same_figure s1** (no): no accompaniment parts in the record
- **real11 k8b_same_figure s2** (no): no accompaniment parts in the record
- **real11 k10_keyword_passing s1** (no): no words or stresses in the record
- **real11 k10_keyword_passing s2** (no): no words or stresses in the record
- **real11 k11_refrain_under s1** (no): fewer than two refrains
- **real11 k11_refrain_under s2** (no): fewer than two refrains
- **real11 k12_line_flat s1** (partly): no section marked as refrain: Clip 2 (highest median) taken as the refrain; FALLBACK: no title line sung: the first refrain's first line used; 1 line(s) flattened to two pitches
- **real11 k13_return_removed s1** (no): no 8-bar return in the song (fix 181's finding for the engine's songs)
- **real11 k13_return_removed s2** (no): no 8-bar return in the song (fix 181's finding for the engine's songs)
- **real12 k1_lines s1** (partly): LEFT: Clip 2: no two different lines fit each other's slots
- **real12 k1_lines s2** (no): LEFT: Clip 1: no arrangement moves every line into a slot it fits; LEFT: Clip 2: no arrangement moves every line into a slot it fits
- **real12 k3_refrain_low s1** (no): the refrain sits no higher than the verse (median lift +1.0 semitones): no lift to remove
- **real12 k3_refrain_low s2** (no): the refrain sits no higher than the verse (median lift +1.0 semitones): no lift to remove
- **real12 k4_top_unstressed s1** (no): no syllable stresses in the record
- **real12 k4_top_unstressed s2** (no): no syllable stresses in the record
- **real12 k7_title_returns s1** (no): no words in the record
- **real12 k7_title_returns s2** (no): no words in the record
- **real12 k8a_held_chord s1** (no): no accompaniment parts in the record
- **real12 k8a_held_chord s2** (no): no accompaniment parts in the record
- **real12 k8b_same_figure s1** (no): no accompaniment parts in the record
- **real12 k8b_same_figure s2** (no): no accompaniment parts in the record
- **real12 k10_keyword_passing s1** (no): no words or stresses in the record
- **real12 k10_keyword_passing s2** (no): no words or stresses in the record
- **real12 k11_refrain_under s1** (no): fewer than two refrains
- **real12 k11_refrain_under s2** (no): fewer than two refrains
- **real12 k12_line_flat s1** (partly): no section marked as refrain: Clip 3 (highest median) taken as the refrain; FALLBACK: no title line sung: the first refrain's first line used; 1 line(s) flattened to two pitches
- **real12 k13_return_removed s1** (no): no 8-bar return in the song (fix 181's finding for the engine's songs)
- **real12 k13_return_removed s2** (no): no 8-bar return in the song (fix 181's finding for the engine's songs)
- **real13 k1_lines s2** (partly): LEFT: Clip 1: no arrangement moves every line into a slot it fits
- **real13 k4_top_unstressed s1** (no): no syllable stresses in the record
- **real13 k4_top_unstressed s2** (no): no syllable stresses in the record
- **real13 k7_title_returns s1** (no): no words in the record
- **real13 k7_title_returns s2** (no): no words in the record
- **real13 k8a_held_chord s1** (no): no accompaniment parts in the record
- **real13 k8a_held_chord s2** (no): no accompaniment parts in the record
- **real13 k8b_same_figure s1** (no): no accompaniment parts in the record
- **real13 k8b_same_figure s2** (no): no accompaniment parts in the record
- **real13 k10_keyword_passing s1** (no): no words or stresses in the record
- **real13 k10_keyword_passing s2** (no): no words or stresses in the record
- **real13 k11_refrain_under s1** (no): fewer than two refrains
- **real13 k11_refrain_under s2** (no): fewer than two refrains
- **real13 k12_line_flat s1** (partly): no section marked as refrain: Clip 3 (highest median) taken as the refrain; FALLBACK: no title line sung: the first refrain's first line used; 1 line(s) flattened to two pitches
- **real13 k13_return_removed s1** (no): no 8-bar return in the song (fix 181's finding for the engine's songs)
- **real13 k13_return_removed s2** (no): no 8-bar return in the song (fix 181's finding for the engine's songs)
- **real14 k4_top_unstressed s1** (no): no syllable stresses in the record
- **real14 k4_top_unstressed s2** (no): no syllable stresses in the record
- **real14 k7_title_returns s1** (no): no words in the record
- **real14 k7_title_returns s2** (no): no words in the record
- **real14 k8a_held_chord s1** (no): no accompaniment parts in the record
- **real14 k8a_held_chord s2** (no): no accompaniment parts in the record
- **real14 k8b_same_figure s1** (no): no accompaniment parts in the record
- **real14 k8b_same_figure s2** (no): no accompaniment parts in the record
- **real14 k10_keyword_passing s1** (no): no words or stresses in the record
- **real14 k10_keyword_passing s2** (no): no words or stresses in the record
- **real14 k11_refrain_under s1** (no): fewer than two refrains
- **real14 k11_refrain_under s2** (no): fewer than two refrains
- **real14 k12_line_flat s1** (partly): no section marked as refrain: Clip 2 (highest median) taken as the refrain; FALLBACK: no title line sung: the first refrain's first line used; 1 line(s) flattened to two pitches
- **real14 k13_return_removed s1** (no): no 8-bar return in the song (fix 181's finding for the engine's songs)
- **real14 k13_return_removed s2** (no): no 8-bar return in the song (fix 181's finding for the engine's songs)
- **real15 k1_lines s1** (partly): LEFT: Clip 1: no two different lines fit each other's slots; LEFT: Clip 4: no two different lines fit each other's slots
- **real15 k1_lines s2** (partly): LEFT: Clip 1: no arrangement moves every line into a slot it fits; LEFT: Clip 4: no arrangement moves every line into a slot it fits
- **real15 k4_top_unstressed s1** (no): no syllable stresses in the record
- **real15 k4_top_unstressed s2** (no): no syllable stresses in the record
- **real15 k7_title_returns s1** (no): no words in the record
- **real15 k7_title_returns s2** (no): no words in the record
- **real15 k8a_held_chord s1** (no): no accompaniment parts in the record
- **real15 k8a_held_chord s2** (no): no accompaniment parts in the record
- **real15 k8b_same_figure s1** (no): no accompaniment parts in the record
- **real15 k8b_same_figure s2** (no): no accompaniment parts in the record
- **real15 k10_keyword_passing s1** (no): no words or stresses in the record
- **real15 k10_keyword_passing s2** (no): no words or stresses in the record
- **real15 k11_refrain_under s1** (no): fewer than two refrains
- **real15 k11_refrain_under s2** (no): fewer than two refrains
- **real15 k12_line_flat s1** (partly): no section marked as refrain: Clip 2 (highest median) taken as the refrain; FALLBACK: no title line sung: the first refrain's first line used; 1 line(s) flattened to two pitches
- **real15 k13_return_removed s1** (no): no 8-bar return in the song (fix 181's finding for the engine's songs)
- **real15 k13_return_removed s2** (no): no 8-bar return in the song (fix 181's finding for the engine's songs)
- **real16 k1_lines s1** (no): LEFT: Clip 2: no two different lines fit each other's slots
- **real16 k1_lines s2** (no): LEFT: Clip 2: no arrangement moves every line into a slot it fits
- **real16 k3_refrain_low s1** (partly): no section marked as refrain: Clip 3 (highest median) taken as the refrain; FALLBACK: the lift is 1 scale degree, so half of it cannot be made; every other refrain lowered by all of it; median lift +2.0 semitones; 1 refrain(s) lowered 1 scale degree
- **real16 k4_top_unstressed s1** (no): no syllable stresses in the record
- **real16 k4_top_unstressed s2** (no): no syllable stresses in the record
- **real16 k7_title_returns s1** (no): no words in the record
- **real16 k7_title_returns s2** (no): no words in the record
- **real16 k8a_held_chord s1** (no): no accompaniment parts in the record
- **real16 k8a_held_chord s2** (no): no accompaniment parts in the record
- **real16 k8b_same_figure s1** (no): no accompaniment parts in the record
- **real16 k8b_same_figure s2** (no): no accompaniment parts in the record
- **real16 k10_keyword_passing s1** (no): no words or stresses in the record
- **real16 k10_keyword_passing s2** (no): no words or stresses in the record
- **real16 k11_refrain_under s1** (no): fewer than two refrains
- **real16 k11_refrain_under s2** (no): fewer than two refrains
- **real16 k12_line_flat s1** (partly): no section marked as refrain: Clip 3 (highest median) taken as the refrain; FALLBACK: no title line sung: the first refrain's first line used; 1 line(s) flattened to two pitches
- **real16 k13_return_removed s1** (no): no 8-bar return in the song (fix 181's finding for the engine's songs)
- **real16 k13_return_removed s2** (no): no 8-bar return in the song (fix 181's finding for the engine's songs)
- **real17 k1_lines s1** (no): LEFT: Clip 1: no two different lines fit each other's slots; LEFT: Clip 2: no two different lines fit each other's slots
- **real17 k1_lines s2** (no): LEFT: Clip 1: no arrangement moves every line into a slot it fits; LEFT: Clip 2: no arrangement moves every line into a slot it fits
- **real17 k4_top_unstressed s1** (no): no syllable stresses in the record
- **real17 k4_top_unstressed s2** (no): no syllable stresses in the record
- **real17 k7_title_returns s1** (no): no words in the record
- **real17 k7_title_returns s2** (no): no words in the record
- **real17 k8a_held_chord s1** (no): no accompaniment parts in the record
- **real17 k8a_held_chord s2** (no): no accompaniment parts in the record
- **real17 k8b_same_figure s1** (no): no accompaniment parts in the record
- **real17 k8b_same_figure s2** (no): no accompaniment parts in the record
- **real17 k10_keyword_passing s1** (no): no words or stresses in the record
- **real17 k10_keyword_passing s2** (no): no words or stresses in the record
- **real17 k11_refrain_under s1** (no): fewer than two refrains
- **real17 k11_refrain_under s2** (no): fewer than two refrains
- **real17 k12_line_flat s1** (partly): no section marked as refrain: Clip 2 (highest median) taken as the refrain; FALLBACK: no title line sung: the first refrain's first line used; 1 line(s) flattened to two pitches
- **real18 k4_top_unstressed s1** (no): no syllable stresses in the record
- **real18 k4_top_unstressed s2** (no): no syllable stresses in the record
- **real18 k7_title_returns s1** (no): no words in the record
- **real18 k7_title_returns s2** (no): no words in the record
- **real18 k8a_held_chord s1** (no): no accompaniment parts in the record
- **real18 k8a_held_chord s2** (no): no accompaniment parts in the record
- **real18 k8b_same_figure s1** (no): no accompaniment parts in the record
- **real18 k8b_same_figure s2** (no): no accompaniment parts in the record
- **real18 k10_keyword_passing s1** (no): no words or stresses in the record
- **real18 k10_keyword_passing s2** (no): no words or stresses in the record
- **real18 k11_refrain_under s1** (no): fewer than two refrains
- **real18 k11_refrain_under s2** (no): fewer than two refrains
- **real18 k12_line_flat s1** (partly): no section marked as refrain: Clip 2 (highest median) taken as the refrain; FALLBACK: no title line sung: the first refrain's first line used; 1 line(s) flattened to two pitches
- **real18 k13_return_removed s1** (no): no 8-bar return in the song (fix 181's finding for the engine's songs)
- **real18 k13_return_removed s2** (no): no 8-bar return in the song (fix 181's finding for the engine's songs)
- **real19 k1_lines s2** (no): LEFT: Clip 1: no arrangement moves every line into a slot it fits; LEFT: Clip 4: no arrangement moves every line into a slot it fits
- **real19 k4_top_unstressed s1** (no): no syllable stresses in the record
- **real19 k4_top_unstressed s2** (no): no syllable stresses in the record
- **real19 k7_title_returns s1** (no): no words in the record
- **real19 k7_title_returns s2** (no): no words in the record
- **real19 k8a_held_chord s1** (no): no accompaniment parts in the record
- **real19 k8a_held_chord s2** (no): no accompaniment parts in the record
- **real19 k8b_same_figure s1** (no): no accompaniment parts in the record
- **real19 k8b_same_figure s2** (no): no accompaniment parts in the record
- **real19 k10_keyword_passing s1** (no): no words or stresses in the record
- **real19 k10_keyword_passing s2** (no): no words or stresses in the record
- **real19 k11_refrain_under s1** (no): fewer than two refrains
- **real19 k11_refrain_under s2** (no): fewer than two refrains
- **real19 k12_line_flat s1** (partly): no section marked as refrain: Clip 4 (highest median) taken as the refrain; FALLBACK: no title line sung: the first refrain's first line used; 1 line(s) flattened to two pitches
- **real19 k13_return_removed s1** (no): no 8-bar return in the song (fix 181's finding for the engine's songs)
- **real19 k13_return_removed s2** (no): no 8-bar return in the song (fix 181's finding for the engine's songs)
- **real20 k1_lines s2** (no): LEFT: Clip 2: no arrangement moves every line into a slot it fits
- **real20 k3_refrain_low s1** (partly): no section marked as refrain: Clip 2 (highest median) taken as the refrain; FALLBACK: the lift is 1 scale degree, so half of it cannot be made; every other refrain lowered by all of it; median lift +2.0 semitones; 1 refrain(s) lowered 1 scale degree
- **real20 k4_top_unstressed s1** (no): no syllable stresses in the record
- **real20 k4_top_unstressed s2** (no): no syllable stresses in the record
- **real20 k7_title_returns s1** (no): no words in the record
- **real20 k7_title_returns s2** (no): no words in the record
- **real20 k8a_held_chord s1** (no): no accompaniment parts in the record
- **real20 k8a_held_chord s2** (no): no accompaniment parts in the record
- **real20 k8b_same_figure s1** (no): no accompaniment parts in the record
- **real20 k8b_same_figure s2** (no): no accompaniment parts in the record
- **real20 k10_keyword_passing s1** (no): no words or stresses in the record
- **real20 k10_keyword_passing s2** (no): no words or stresses in the record
- **real20 k11_refrain_under s1** (no): fewer than two refrains
- **real20 k11_refrain_under s2** (no): fewer than two refrains
- **real20 k12_line_flat s1** (partly): no section marked as refrain: Clip 2 (highest median) taken as the refrain; FALLBACK: no title line sung: the first refrain's first line used; 1 line(s) flattened to two pitches
- **real20 k13_return_removed s1** (no): no 8-bar return in the song (fix 181's finding for the engine's songs)
- **real20 k13_return_removed s2** (no): no 8-bar return in the song (fix 181's finding for the engine's songs)

## Every copy

| song | kind | s | clean | file | notes |
|---|---|---|---|---|---|
| song52 | k1_lines | 1 | yes | studies/framework/degraded/song52/song52__k1_lines_s1.json.gz |  |
| song52 | k1_lines | 2 | partly | studies/framework/degraded/song52/song52__k1_lines_s2.json.gz | LEFT: Last Chorus: no arrangement moves every line into a slot it fits |
| song52 | k2_sections | 1 | yes | studies/framework/degraded/song52/song52__k2_sections_s1.json.gz |  |
| song52 | k2_sections | 2 | yes | studies/framework/degraded/song52/song52__k2_sections_s2.json.gz |  |
| song52 | k3_refrain_low | 1 | yes | studies/framework/degraded/song52/song52__k3_refrain_low_s1.json.gz | median lift +3.0 semitones; 3 refrain(s) lowered 1 scale degree |
| song52 | k3_refrain_low | 2 | yes | studies/framework/degraded/song52/song52__k3_refrain_low_s2.json.gz | median lift +3.0 semitones; 3 refrain(s) lowered 2 scale degrees |
| song52 | k4_top_unstressed | 1 | yes | studies/framework/degraded/song52/song52__k4_top_unstressed_s1.json.gz | Verse 1: 4 stressed statement(s) of the top note moved onto unstressed syllables |
| song52 | k4_top_unstressed | 2 | yes | studies/framework/degraded/song52/song52__k4_top_unstressed_s2.json.gz | Verse 1: 4 stressed statement(s) of the top note moved onto unstressed syllables; Verse 2: 3 stressed statement(s) of the top note moved onto unstressed syllables; Verse 3: 1 stressed statement(s) of the top note moved onto unstressed syllables; Verse 4: 4 stressed statement(s) of the top note moved onto unstressed syllables |
| song52 | k5_even_rhythm | 1 | yes | studies/framework/degraded/song52/song52__k5_even_rhythm_s1.json.gz |  |
| song52 | k5_even_rhythm | 2 | yes | studies/framework/degraded/song52/song52__k5_even_rhythm_s2.json.gz |  |
| song52 | k6_random_pitch | 1 | yes | studies/framework/degraded/song52/song52__k6_random_pitch_s1.json.gz |  |
| song52 | k6_random_pitch | 2 | yes | studies/framework/degraded/song52/song52__k6_random_pitch_s2.json.gz |  |
| song52 | k7_title_returns | 1 | yes | studies/framework/degraded/song52/song52__k7_title_returns_s1.json.gz | 3 statements of the line; 2 return(s) changed |
| song52 | k7_title_returns | 2 | yes | studies/framework/degraded/song52/song52__k7_title_returns_s2.json.gz | 3 statements of the line; 2 return(s) changed |
| song52 | k8a_held_chord | 1 | yes | studies/framework/degraded/song52/song52__k8a_held_chord_s1.json.gz | 4 accompaniment stream(s) cut in the chosen sections; voices kept |
| song52 | k8a_held_chord | 2 | yes | studies/framework/degraded/song52/song52__k8a_held_chord_s2.json.gz | 4 accompaniment stream(s) replaced; voices kept |
| song52 | k8b_same_figure | 1 | yes | studies/framework/degraded/song52/song52__k8b_same_figure_s1.json.gz | 4 stream(s): each one's first bar with notes repeated in every bar of 5 section(s) |
| song52 | k8b_same_figure | 2 | yes | studies/framework/degraded/song52/song52__k8b_same_figure_s2.json.gz | 4 stream(s): each one's first bar with notes repeated in every bar of 11 section(s) |
| song52 | k9a_tonic | 1 | yes | studies/framework/degraded/song52/song52__k9a_tonic_s1.json.gz | 40 bars set to the tonic chord; the parts still play the old harmony |
| song52 | k9a_tonic | 2 | yes | studies/framework/degraded/song52/song52__k9a_tonic_s2.json.gz | 84 bars set to the tonic chord; the parts still play the old harmony |
| song52 | k9b_chords_shuf | 1 | yes | studies/framework/degraded/song52/song52__k9b_chords_shuf_s1.json.gz | the parts still play the old harmony |
| song52 | k9b_chords_shuf | 2 | yes | studies/framework/degraded/song52/song52__k9b_chords_shuf_s2.json.gz | the parts still play the old harmony |
| song52 | k10_keyword_passing | 1 | partly | studies/framework/degraded/song52/song52__k10_keyword_passing_s1.json.gz | LEFT: 1 line(s) whose key word was already a passing note, or too short to move; 35 key words made passing notes |
| song52 | k10_keyword_passing | 2 | partly | studies/framework/degraded/song52/song52__k10_keyword_passing_s2.json.gz | LEFT: 1 line(s) whose key word was already a passing note, or too short to move; 35 key words made passing notes |
| song52 | k11_refrain_under | 1 | yes | studies/framework/degraded/song52/song52__k11_refrain_under_s1.json.gz | Last Chorus lowered 2 scale degrees, under Chorus 1's top |
| song52 | k11_refrain_under | 2 | yes | studies/framework/degraded/song52/song52__k11_refrain_under_s2.json.gz | Last Chorus lowered 4 scale degrees, under Chorus 1's top |
| song52 | k12_line_flat | 1 | yes | studies/framework/degraded/song52/song52__k12_line_flat_s1.json.gz | 3 line(s) flattened to two pitches |
| song52 | k12_line_flat | 2 | yes | studies/framework/degraded/song52/song52__k12_line_flat_s2.json.gz | 16 line(s) flattened to two pitches |
| song52 | k13_return_removed | 1 | yes | studies/framework/degraded/song52/song52__k13_return_removed_s1.json.gz | 5 8-bar return(s) found; 1 given a new contour; 4 left |
| song52 | k13_return_removed | 2 | yes | studies/framework/degraded/song52/song52__k13_return_removed_s2.json.gz | 5 8-bar return(s) found; 5 given a new contour; 0 left |
| song54 | k1_lines | 1 | yes | studies/framework/degraded/song54/song54__k1_lines_s1.json.gz |  |
| song54 | k1_lines | 2 | yes | studies/framework/degraded/song54/song54__k1_lines_s2.json.gz |  |
| song54 | k2_sections | 1 | yes | studies/framework/degraded/song54/song54__k2_sections_s1.json.gz |  |
| song54 | k2_sections | 2 | yes | studies/framework/degraded/song54/song54__k2_sections_s2.json.gz |  |
| song54 | k3_refrain_low | 1 | yes | studies/framework/degraded/song54/song54__k3_refrain_low_s1.json.gz | median lift +5.0 semitones; 4 refrain(s) lowered 1 scale degree |
| song54 | k3_refrain_low | 2 | yes | studies/framework/degraded/song54/song54__k3_refrain_low_s2.json.gz | median lift +5.0 semitones; 4 refrain(s) lowered 3 scale degrees |
| song54 | k4_top_unstressed | 1 | no | — | LEFT: Verse 1: the top note is already only on unstressed syllables |
| song54 | k4_top_unstressed | 2 | partly | studies/framework/degraded/song54/song54__k4_top_unstressed_s2.json.gz | LEFT: Verse 1: the top note is already only on unstressed syllables; LEFT: Verse 2: the top note is already only on unstressed syllables; Verse 3: 2 stressed statement(s) of the top note moved onto unstressed syllables; Verse 4: 1 stressed statement(s) of the top note moved onto unstressed syllables |
| song54 | k5_even_rhythm | 1 | yes | studies/framework/degraded/song54/song54__k5_even_rhythm_s1.json.gz |  |
| song54 | k5_even_rhythm | 2 | yes | studies/framework/degraded/song54/song54__k5_even_rhythm_s2.json.gz |  |
| song54 | k6_random_pitch | 1 | yes | studies/framework/degraded/song54/song54__k6_random_pitch_s1.json.gz |  |
| song54 | k6_random_pitch | 2 | yes | studies/framework/degraded/song54/song54__k6_random_pitch_s2.json.gz |  |
| song54 | k7_title_returns | 1 | yes | studies/framework/degraded/song54/song54__k7_title_returns_s1.json.gz | 3 statements of the line; 2 return(s) changed |
| song54 | k7_title_returns | 2 | yes | studies/framework/degraded/song54/song54__k7_title_returns_s2.json.gz | 3 statements of the line; 2 return(s) changed |
| song54 | k8a_held_chord | 1 | yes | studies/framework/degraded/song54/song54__k8a_held_chord_s1.json.gz | 7 accompaniment stream(s) cut in the chosen sections; voices kept |
| song54 | k8a_held_chord | 2 | yes | studies/framework/degraded/song54/song54__k8a_held_chord_s2.json.gz | 7 accompaniment stream(s) replaced; voices kept |
| song54 | k8b_same_figure | 1 | yes | studies/framework/degraded/song54/song54__k8b_same_figure_s1.json.gz | 7 stream(s): each one's first bar with notes repeated in every bar of 6 section(s) |
| song54 | k8b_same_figure | 2 | yes | studies/framework/degraded/song54/song54__k8b_same_figure_s2.json.gz | 7 stream(s): each one's first bar with notes repeated in every bar of 12 section(s) |
| song54 | k9a_tonic | 1 | yes | studies/framework/degraded/song54/song54__k9a_tonic_s1.json.gz | 66 bars set to the tonic chord; the parts still play the old harmony |
| song54 | k9a_tonic | 2 | yes | studies/framework/degraded/song54/song54__k9a_tonic_s2.json.gz | 126 bars set to the tonic chord; the parts still play the old harmony |
| song54 | k9b_chords_shuf | 1 | yes | studies/framework/degraded/song54/song54__k9b_chords_shuf_s1.json.gz | the parts still play the old harmony |
| song54 | k9b_chords_shuf | 2 | yes | studies/framework/degraded/song54/song54__k9b_chords_shuf_s2.json.gz | the parts still play the old harmony |
| song54 | k10_keyword_passing | 1 | partly | studies/framework/degraded/song54/song54__k10_keyword_passing_s1.json.gz | LEFT: 1 line(s) whose key word was already a passing note, or too short to move; 57 key words made passing notes |
| song54 | k10_keyword_passing | 2 | partly | studies/framework/degraded/song54/song54__k10_keyword_passing_s2.json.gz | LEFT: 1 line(s) whose key word was already a passing note, or too short to move; 57 key words made passing notes |
| song54 | k11_refrain_under | 1 | yes | studies/framework/degraded/song54/song54__k11_refrain_under_s1.json.gz | Chorus 4 lowered 8 scale degrees, under Chorus 1's top |
| song54 | k11_refrain_under | 2 | yes | studies/framework/degraded/song54/song54__k11_refrain_under_s2.json.gz | Chorus 4 lowered 10 scale degrees, under Chorus 1's top |
| song54 | k12_line_flat | 1 | yes | studies/framework/degraded/song54/song54__k12_line_flat_s1.json.gz | 3 line(s) flattened to two pitches |
| song54 | k12_line_flat | 2 | yes | studies/framework/degraded/song54/song54__k12_line_flat_s2.json.gz | 24 line(s) flattened to two pitches |
| song54 | k13_return_removed | 1 | yes | studies/framework/degraded/song54/song54__k13_return_removed_s1.json.gz | 8 8-bar return(s) found; 1 given a new contour; 7 left |
| song54 | k13_return_removed | 2 | yes | studies/framework/degraded/song54/song54__k13_return_removed_s2.json.gz | 8 8-bar return(s) found; 8 given a new contour; 0 left |
| song55 | k1_lines | 1 | yes | studies/framework/degraded/song55/song55__k1_lines_s1.json.gz |  |
| song55 | k1_lines | 2 | yes | studies/framework/degraded/song55/song55__k1_lines_s2.json.gz |  |
| song55 | k2_sections | 1 | yes | studies/framework/degraded/song55/song55__k2_sections_s1.json.gz |  |
| song55 | k2_sections | 2 | yes | studies/framework/degraded/song55/song55__k2_sections_s2.json.gz |  |
| song55 | k3_refrain_low | 1 | yes | studies/framework/degraded/song55/song55__k3_refrain_low_s1.json.gz | median lift +7.0 semitones; 3 refrain(s) lowered 2 scale degrees |
| song55 | k3_refrain_low | 2 | yes | studies/framework/degraded/song55/song55__k3_refrain_low_s2.json.gz | median lift +7.0 semitones; 3 refrain(s) lowered 4 scale degrees |
| song55 | k4_top_unstressed | 1 | yes | studies/framework/degraded/song55/song55__k4_top_unstressed_s1.json.gz | Verse 1: 3 stressed statement(s) of the top note moved onto unstressed syllables |
| song55 | k4_top_unstressed | 2 | partly | studies/framework/degraded/song55/song55__k4_top_unstressed_s2.json.gz | Verse 1: 3 stressed statement(s) of the top note moved onto unstressed syllables; LEFT: Verse 2: the top note is already only on unstressed syllables; Verse 3: 2 stressed statement(s) of the top note moved onto unstressed syllables |
| song55 | k5_even_rhythm | 1 | yes | studies/framework/degraded/song55/song55__k5_even_rhythm_s1.json.gz |  |
| song55 | k5_even_rhythm | 2 | yes | studies/framework/degraded/song55/song55__k5_even_rhythm_s2.json.gz |  |
| song55 | k6_random_pitch | 1 | yes | studies/framework/degraded/song55/song55__k6_random_pitch_s1.json.gz |  |
| song55 | k6_random_pitch | 2 | yes | studies/framework/degraded/song55/song55__k6_random_pitch_s2.json.gz |  |
| song55 | k7_title_returns | 1 | yes | studies/framework/degraded/song55/song55__k7_title_returns_s1.json.gz | 7 statements of the line; 6 return(s) changed |
| song55 | k7_title_returns | 2 | yes | studies/framework/degraded/song55/song55__k7_title_returns_s2.json.gz | 7 statements of the line; 6 return(s) changed |
| song55 | k8a_held_chord | 1 | yes | studies/framework/degraded/song55/song55__k8a_held_chord_s1.json.gz | 7 accompaniment stream(s) cut in the chosen sections; voices kept |
| song55 | k8a_held_chord | 2 | yes | studies/framework/degraded/song55/song55__k8a_held_chord_s2.json.gz | 7 accompaniment stream(s) replaced; voices kept |
| song55 | k8b_same_figure | 1 | yes | studies/framework/degraded/song55/song55__k8b_same_figure_s1.json.gz | 7 stream(s): each one's first bar with notes repeated in every bar of 5 section(s) |
| song55 | k8b_same_figure | 2 | yes | studies/framework/degraded/song55/song55__k8b_same_figure_s2.json.gz | 7 stream(s): each one's first bar with notes repeated in every bar of 10 section(s) |
| song55 | k9a_tonic | 1 | yes | studies/framework/degraded/song55/song55__k9a_tonic_s1.json.gz | 52 bars set to the tonic chord; the parts still play the old harmony |
| song55 | k9a_tonic | 2 | yes | studies/framework/degraded/song55/song55__k9a_tonic_s2.json.gz | 102 bars set to the tonic chord; the parts still play the old harmony |
| song55 | k9b_chords_shuf | 1 | yes | studies/framework/degraded/song55/song55__k9b_chords_shuf_s1.json.gz | the parts still play the old harmony |
| song55 | k9b_chords_shuf | 2 | yes | studies/framework/degraded/song55/song55__k9b_chords_shuf_s2.json.gz | the parts still play the old harmony |
| song55 | k10_keyword_passing | 1 | partly | studies/framework/degraded/song55/song55__k10_keyword_passing_s1.json.gz | LEFT: 8 line(s) whose key word was already a passing note, or too short to move; 48 key words made passing notes |
| song55 | k10_keyword_passing | 2 | partly | studies/framework/degraded/song55/song55__k10_keyword_passing_s2.json.gz | LEFT: 8 line(s) whose key word was already a passing note, or too short to move; 48 key words made passing notes |
| song55 | k11_refrain_under | 1 | yes | studies/framework/degraded/song55/song55__k11_refrain_under_s1.json.gz | Chorus 3 lowered 1 scale degrees, under Chorus 1's top |
| song55 | k11_refrain_under | 2 | yes | studies/framework/degraded/song55/song55__k11_refrain_under_s2.json.gz | Chorus 3 lowered 3 scale degrees, under Chorus 1's top |
| song55 | k12_line_flat | 1 | yes | studies/framework/degraded/song55/song55__k12_line_flat_s1.json.gz | 7 line(s) flattened to two pitches |
| song55 | k12_line_flat | 2 | yes | studies/framework/degraded/song55/song55__k12_line_flat_s2.json.gz | 26 line(s) flattened to two pitches |
| song55 | k13_return_removed | 1 | yes | studies/framework/degraded/song55/song55__k13_return_removed_s1.json.gz | 5 8-bar return(s) found; 1 given a new contour; 4 left |
| song55 | k13_return_removed | 2 | yes | studies/framework/degraded/song55/song55__k13_return_removed_s2.json.gz | 5 8-bar return(s) found; 5 given a new contour; 0 left |
| song70 | k1_lines | 1 | yes | studies/framework/degraded/song70/song70__k1_lines_s1.json.gz |  |
| song70 | k1_lines | 2 | yes | studies/framework/degraded/song70/song70__k1_lines_s2.json.gz |  |
| song70 | k2_sections | 1 | yes | studies/framework/degraded/song70/song70__k2_sections_s1.json.gz |  |
| song70 | k2_sections | 2 | yes | studies/framework/degraded/song70/song70__k2_sections_s2.json.gz |  |
| song70 | k3_refrain_low | 1 | no | — | the refrain sits no higher than the verse (median lift +0.0 semitones): no lift to remove |
| song70 | k3_refrain_low | 2 | no | — | the refrain sits no higher than the verse (median lift +0.0 semitones): no lift to remove |
| song70 | k4_top_unstressed | 1 | yes | studies/framework/degraded/song70/song70__k4_top_unstressed_s1.json.gz | Verse 1: 1 stressed statement(s) of the top note moved onto unstressed syllables |
| song70 | k4_top_unstressed | 2 | yes | studies/framework/degraded/song70/song70__k4_top_unstressed_s2.json.gz | Verse 1: 1 stressed statement(s) of the top note moved onto unstressed syllables; Verse 2: 1 stressed statement(s) of the top note moved onto unstressed syllables |
| song70 | k5_even_rhythm | 1 | yes | studies/framework/degraded/song70/song70__k5_even_rhythm_s1.json.gz |  |
| song70 | k5_even_rhythm | 2 | yes | studies/framework/degraded/song70/song70__k5_even_rhythm_s2.json.gz |  |
| song70 | k6_random_pitch | 1 | yes | studies/framework/degraded/song70/song70__k6_random_pitch_s1.json.gz |  |
| song70 | k6_random_pitch | 2 | yes | studies/framework/degraded/song70/song70__k6_random_pitch_s2.json.gz |  |
| song70 | k7_title_returns | 1 | yes | studies/framework/degraded/song70/song70__k7_title_returns_s1.json.gz | 8 statements of the line; 7 return(s) changed |
| song70 | k7_title_returns | 2 | yes | studies/framework/degraded/song70/song70__k7_title_returns_s2.json.gz | 8 statements of the line; 7 return(s) changed |
| song70 | k8a_held_chord | 1 | yes | studies/framework/degraded/song70/song70__k8a_held_chord_s1.json.gz | 5 accompaniment stream(s) cut in the chosen sections; voices kept |
| song70 | k8a_held_chord | 2 | yes | studies/framework/degraded/song70/song70__k8a_held_chord_s2.json.gz | 5 accompaniment stream(s) replaced; voices kept |
| song70 | k8b_same_figure | 1 | yes | studies/framework/degraded/song70/song70__k8b_same_figure_s1.json.gz | 5 stream(s): each one's first bar with notes repeated in every bar of 6 section(s) |
| song70 | k8b_same_figure | 2 | yes | studies/framework/degraded/song70/song70__k8b_same_figure_s2.json.gz | 5 stream(s): each one's first bar with notes repeated in every bar of 13 section(s) |
| song70 | k9a_tonic | 1 | yes | studies/framework/degraded/song70/song70__k9a_tonic_s1.json.gz | 102 bars set to the tonic chord; the parts still play the old harmony |
| song70 | k9a_tonic | 2 | yes | studies/framework/degraded/song70/song70__k9a_tonic_s2.json.gz | 168 bars set to the tonic chord; the parts still play the old harmony |
| song70 | k9b_chords_shuf | 1 | yes | studies/framework/degraded/song70/song70__k9b_chords_shuf_s1.json.gz | the parts still play the old harmony |
| song70 | k9b_chords_shuf | 2 | yes | studies/framework/degraded/song70/song70__k9b_chords_shuf_s2.json.gz | the parts still play the old harmony |
| song70 | k10_keyword_passing | 1 | yes | studies/framework/degraded/song70/song70__k10_keyword_passing_s1.json.gz | 56 key words made passing notes |
| song70 | k10_keyword_passing | 2 | yes | studies/framework/degraded/song70/song70__k10_keyword_passing_s2.json.gz | 56 key words made passing notes |
| song70 | k11_refrain_under | 1 | yes | studies/framework/degraded/song70/song70__k11_refrain_under_s1.json.gz | Chorus 4 lowered 1 scale degrees, under Chorus 1's top |
| song70 | k11_refrain_under | 2 | yes | studies/framework/degraded/song70/song70__k11_refrain_under_s2.json.gz | Chorus 4 lowered 3 scale degrees, under Chorus 1's top |
| song70 | k12_line_flat | 1 | yes | studies/framework/degraded/song70/song70__k12_line_flat_s1.json.gz | 8 line(s) flattened to two pitches |
| song70 | k12_line_flat | 2 | yes | studies/framework/degraded/song70/song70__k12_line_flat_s2.json.gz | 24 line(s) flattened to two pitches |
| song70 | k13_return_removed | 1 | yes | studies/framework/degraded/song70/song70__k13_return_removed_s1.json.gz | 9 8-bar return(s) found; 1 given a new contour; 8 left |
| song70 | k13_return_removed | 2 | yes | studies/framework/degraded/song70/song70__k13_return_removed_s2.json.gz | 9 8-bar return(s) found; 9 given a new contour; 0 left |
| song76 | k1_lines | 1 | yes | studies/framework/degraded/song76/song76__k1_lines_s1.json.gz |  |
| song76 | k1_lines | 2 | partly | studies/framework/degraded/song76/song76__k1_lines_s2.json.gz | LEFT: Verse 6: no arrangement moves every line into a slot it fits |
| song76 | k2_sections | 1 | yes | studies/framework/degraded/song76/song76__k2_sections_s1.json.gz |  |
| song76 | k2_sections | 2 | yes | studies/framework/degraded/song76/song76__k2_sections_s2.json.gz |  |
| song76 | k3_refrain_low | 1 | no | — | no refrain and verse to compare |
| song76 | k3_refrain_low | 2 | no | — | no refrain and verse to compare |
| song76 | k4_top_unstressed | 1 | no | — | LEFT: Verse 1: the top note is already only on unstressed syllables |
| song76 | k4_top_unstressed | 2 | no | — | LEFT: Verse 1: the top note is already only on unstressed syllables; LEFT: Verse 2: the top note is already only on unstressed syllables; LEFT: Verse 3: the top note is already only on unstressed syllables; LEFT: Verse 4: the top note is already only on unstressed syllables; LEFT: Verse 5: the top note is already only on unstressed syllables; LEFT: Verse 6: the top note is already only on unstressed syllables |
| song76 | k5_even_rhythm | 1 | yes | studies/framework/degraded/song76/song76__k5_even_rhythm_s1.json.gz |  |
| song76 | k5_even_rhythm | 2 | yes | studies/framework/degraded/song76/song76__k5_even_rhythm_s2.json.gz |  |
| song76 | k6_random_pitch | 1 | yes | studies/framework/degraded/song76/song76__k6_random_pitch_s1.json.gz |  |
| song76 | k6_random_pitch | 2 | yes | studies/framework/degraded/song76/song76__k6_random_pitch_s2.json.gz |  |
| song76 | k7_title_returns | 1 | no | — | the title line does not return (and no line returns) |
| song76 | k7_title_returns | 2 | no | — | the title line does not return (and no line returns) |
| song76 | k8a_held_chord | 1 | yes | studies/framework/degraded/song76/song76__k8a_held_chord_s1.json.gz | 4 accompaniment stream(s) cut in the chosen sections; voices kept |
| song76 | k8a_held_chord | 2 | yes | studies/framework/degraded/song76/song76__k8a_held_chord_s2.json.gz | 4 accompaniment stream(s) replaced; voices kept |
| song76 | k8b_same_figure | 1 | yes | studies/framework/degraded/song76/song76__k8b_same_figure_s1.json.gz | 4 stream(s): each one's first bar with notes repeated in every bar of 4 section(s) |
| song76 | k8b_same_figure | 2 | yes | studies/framework/degraded/song76/song76__k8b_same_figure_s2.json.gz | 4 stream(s): each one's first bar with notes repeated in every bar of 8 section(s) |
| song76 | k9a_tonic | 1 | yes | studies/framework/degraded/song76/song76__k9a_tonic_s1.json.gz | 56 bars set to the tonic chord; the parts still play the old harmony |
| song76 | k9a_tonic | 2 | yes | studies/framework/degraded/song76/song76__k9a_tonic_s2.json.gz | 110 bars set to the tonic chord; the parts still play the old harmony |
| song76 | k9b_chords_shuf | 1 | yes | studies/framework/degraded/song76/song76__k9b_chords_shuf_s1.json.gz | the parts still play the old harmony |
| song76 | k9b_chords_shuf | 2 | yes | studies/framework/degraded/song76/song76__k9b_chords_shuf_s2.json.gz | the parts still play the old harmony |
| song76 | k10_keyword_passing | 1 | partly | studies/framework/degraded/song76/song76__k10_keyword_passing_s1.json.gz | LEFT: 14 line(s) whose key word was already a passing note, or too short to move; 34 key words made passing notes |
| song76 | k10_keyword_passing | 2 | partly | studies/framework/degraded/song76/song76__k10_keyword_passing_s2.json.gz | LEFT: 14 line(s) whose key word was already a passing note, or too short to move; 34 key words made passing notes |
| song76 | k11_refrain_under | 1 | no | — | fewer than two refrains |
| song76 | k11_refrain_under | 2 | no | — | fewer than two refrains |
| song76 | k12_line_flat | 1 | no | — | no refrain |
| song76 | k12_line_flat | 2 | no | — | no refrain |
| song76 | k13_return_removed | 1 | yes | studies/framework/degraded/song76/song76__k13_return_removed_s1.json.gz | 10 8-bar return(s) found; 1 given a new contour; 9 left |
| song76 | k13_return_removed | 2 | yes | studies/framework/degraded/song76/song76__k13_return_removed_s2.json.gz | 10 8-bar return(s) found; 10 given a new contour; 0 left |
| gardener_V3 | k1_lines | 1 | yes | studies/framework/degraded/gardener_V3/gardener_V3__k1_lines_s1.json.gz |  |
| gardener_V3 | k1_lines | 2 | partly | studies/framework/degraded/gardener_V3/gardener_V3__k1_lines_s2.json.gz | LEFT: The Name: no arrangement moves every line into a slot it fits; LEFT: Refrain 3: no arrangement moves every line into a slot it fits |
| gardener_V3 | k2_sections | 1 | yes | studies/framework/degraded/gardener_V3/gardener_V3__k2_sections_s1.json.gz |  |
| gardener_V3 | k2_sections | 2 | yes | studies/framework/degraded/gardener_V3/gardener_V3__k2_sections_s2.json.gz |  |
| gardener_V3 | k3_refrain_low | 1 | partly | studies/framework/degraded/gardener_V3/gardener_V3__k3_refrain_low_s1.json.gz | FALLBACK: the lift is 1 scale degree, so half of it cannot be made; every other refrain lowered by all of it; median lift +2.0 semitones; 2 refrain(s) lowered 1 scale degree |
| gardener_V3 | k3_refrain_low | 2 | yes | studies/framework/degraded/gardener_V3/gardener_V3__k3_refrain_low_s2.json.gz | median lift +2.0 semitones; 3 refrain(s) lowered 1 scale degree |
| gardener_V3 | k4_top_unstressed | 1 | yes | studies/framework/degraded/gardener_V3/gardener_V3__k4_top_unstressed_s1.json.gz | Verse 1: 1 stressed statement(s) of the top note moved onto unstressed syllables |
| gardener_V3 | k4_top_unstressed | 2 | yes | studies/framework/degraded/gardener_V3/gardener_V3__k4_top_unstressed_s2.json.gz | Verse 1: 1 stressed statement(s) of the top note moved onto unstressed syllables; Verse 2: 2 stressed statement(s) of the top note moved onto unstressed syllables; Verse 3: 4 stressed statement(s) of the top note moved onto unstressed syllables; Verse 4: 4 stressed statement(s) of the top note moved onto unstressed syllables |
| gardener_V3 | k5_even_rhythm | 1 | yes | studies/framework/degraded/gardener_V3/gardener_V3__k5_even_rhythm_s1.json.gz |  |
| gardener_V3 | k5_even_rhythm | 2 | yes | studies/framework/degraded/gardener_V3/gardener_V3__k5_even_rhythm_s2.json.gz |  |
| gardener_V3 | k6_random_pitch | 1 | yes | studies/framework/degraded/gardener_V3/gardener_V3__k6_random_pitch_s1.json.gz |  |
| gardener_V3 | k6_random_pitch | 2 | yes | studies/framework/degraded/gardener_V3/gardener_V3__k6_random_pitch_s2.json.gz |  |
| gardener_V3 | k7_title_returns | 1 | yes | studies/framework/degraded/gardener_V3/gardener_V3__k7_title_returns_s1.json.gz | 4 statements of the line; 3 return(s) changed |
| gardener_V3 | k7_title_returns | 2 | yes | studies/framework/degraded/gardener_V3/gardener_V3__k7_title_returns_s2.json.gz | 4 statements of the line; 3 return(s) changed |
| gardener_V3 | k8a_held_chord | 1 | yes | studies/framework/degraded/gardener_V3/gardener_V3__k8a_held_chord_s1.json.gz | 3 accompaniment stream(s) cut in the chosen sections; voices kept |
| gardener_V3 | k8a_held_chord | 2 | yes | studies/framework/degraded/gardener_V3/gardener_V3__k8a_held_chord_s2.json.gz | 3 accompaniment stream(s) replaced; voices kept |
| gardener_V3 | k8b_same_figure | 1 | yes | studies/framework/degraded/gardener_V3/gardener_V3__k8b_same_figure_s1.json.gz | 3 stream(s): each one's first bar with notes repeated in every bar of 5 section(s) |
| gardener_V3 | k8b_same_figure | 2 | yes | studies/framework/degraded/gardener_V3/gardener_V3__k8b_same_figure_s2.json.gz | 3 stream(s): each one's first bar with notes repeated in every bar of 11 section(s) |
| gardener_V3 | k9a_tonic | 1 | yes | studies/framework/degraded/gardener_V3/gardener_V3__k9a_tonic_s1.json.gz | 42 bars set to the tonic chord; the parts still play the old harmony |
| gardener_V3 | k9a_tonic | 2 | yes | studies/framework/degraded/gardener_V3/gardener_V3__k9a_tonic_s2.json.gz | 82 bars set to the tonic chord; the parts still play the old harmony |
| gardener_V3 | k9b_chords_shuf | 1 | yes | studies/framework/degraded/gardener_V3/gardener_V3__k9b_chords_shuf_s1.json.gz | the parts still play the old harmony |
| gardener_V3 | k9b_chords_shuf | 2 | yes | studies/framework/degraded/gardener_V3/gardener_V3__k9b_chords_shuf_s2.json.gz | the parts still play the old harmony |
| gardener_V3 | k10_keyword_passing | 1 | yes | studies/framework/degraded/gardener_V3/gardener_V3__k10_keyword_passing_s1.json.gz | 33 key words made passing notes |
| gardener_V3 | k10_keyword_passing | 2 | yes | studies/framework/degraded/gardener_V3/gardener_V3__k10_keyword_passing_s2.json.gz | 33 key words made passing notes |
| gardener_V3 | k11_refrain_under | 1 | yes | studies/framework/degraded/gardener_V3/gardener_V3__k11_refrain_under_s1.json.gz | Refrain 3 lowered 5 scale degrees, under Refrain 1's top |
| gardener_V3 | k11_refrain_under | 2 | yes | studies/framework/degraded/gardener_V3/gardener_V3__k11_refrain_under_s2.json.gz | Refrain 3 lowered 7 scale degrees, under Refrain 1's top |
| gardener_V3 | k12_line_flat | 1 | yes | studies/framework/degraded/gardener_V3/gardener_V3__k12_line_flat_s1.json.gz | 4 line(s) flattened to two pitches |
| gardener_V3 | k12_line_flat | 2 | yes | studies/framework/degraded/gardener_V3/gardener_V3__k12_line_flat_s2.json.gz | 13 line(s) flattened to two pitches |
| gardener_V3 | k13_return_removed | 1 | yes | studies/framework/degraded/gardener_V3/gardener_V3__k13_return_removed_s1.json.gz | 1 8-bar return(s) found; 1 given a new contour; 0 left |
| gardener_V3 | k13_return_removed | 2 | yes | studies/framework/degraded/gardener_V3/gardener_V3__k13_return_removed_s2.json.gz | 1 8-bar return(s) found; 1 given a new contour; 0 left |
| gardener_original | k1_lines | 1 | yes | studies/framework/degraded/gardener_original/gardener_original__k1_lines_s1.json.gz |  |
| gardener_original | k1_lines | 2 | partly | studies/framework/degraded/gardener_original/gardener_original__k1_lines_s2.json.gz | LEFT: Verse 2: no arrangement moves every line into a slot it fits; LEFT: The Name: no arrangement moves every line into a slot it fits; LEFT: Refrain 3: no arrangement moves every line into a slot it fits |
| gardener_original | k2_sections | 1 | yes | studies/framework/degraded/gardener_original/gardener_original__k2_sections_s1.json.gz |  |
| gardener_original | k2_sections | 2 | yes | studies/framework/degraded/gardener_original/gardener_original__k2_sections_s2.json.gz |  |
| gardener_original | k3_refrain_low | 1 | yes | studies/framework/degraded/gardener_original/gardener_original__k3_refrain_low_s1.json.gz | median lift +3.0 semitones; 3 refrain(s) lowered 1 scale degree |
| gardener_original | k3_refrain_low | 2 | yes | studies/framework/degraded/gardener_original/gardener_original__k3_refrain_low_s2.json.gz | median lift +3.0 semitones; 3 refrain(s) lowered 2 scale degrees |
| gardener_original | k4_top_unstressed | 1 | yes | studies/framework/degraded/gardener_original/gardener_original__k4_top_unstressed_s1.json.gz | Verse 1: 1 stressed statement(s) of the top note moved onto unstressed syllables |
| gardener_original | k4_top_unstressed | 2 | yes | studies/framework/degraded/gardener_original/gardener_original__k4_top_unstressed_s2.json.gz | Verse 1: 1 stressed statement(s) of the top note moved onto unstressed syllables; Verse 2: 1 stressed statement(s) of the top note moved onto unstressed syllables; Verse 3: 1 stressed statement(s) of the top note moved onto unstressed syllables; Verse 4: 1 stressed statement(s) of the top note moved onto unstressed syllables |
| gardener_original | k5_even_rhythm | 1 | yes | studies/framework/degraded/gardener_original/gardener_original__k5_even_rhythm_s1.json.gz |  |
| gardener_original | k5_even_rhythm | 2 | yes | studies/framework/degraded/gardener_original/gardener_original__k5_even_rhythm_s2.json.gz |  |
| gardener_original | k6_random_pitch | 1 | yes | studies/framework/degraded/gardener_original/gardener_original__k6_random_pitch_s1.json.gz |  |
| gardener_original | k6_random_pitch | 2 | yes | studies/framework/degraded/gardener_original/gardener_original__k6_random_pitch_s2.json.gz |  |
| gardener_original | k7_title_returns | 1 | yes | studies/framework/degraded/gardener_original/gardener_original__k7_title_returns_s1.json.gz | 4 statements of the line; 3 return(s) changed |
| gardener_original | k7_title_returns | 2 | yes | studies/framework/degraded/gardener_original/gardener_original__k7_title_returns_s2.json.gz | 4 statements of the line; 3 return(s) changed |
| gardener_original | k8a_held_chord | 1 | yes | studies/framework/degraded/gardener_original/gardener_original__k8a_held_chord_s1.json.gz | 3 accompaniment stream(s) cut in the chosen sections; voices kept |
| gardener_original | k8a_held_chord | 2 | yes | studies/framework/degraded/gardener_original/gardener_original__k8a_held_chord_s2.json.gz | 3 accompaniment stream(s) replaced; voices kept |
| gardener_original | k8b_same_figure | 1 | yes | studies/framework/degraded/gardener_original/gardener_original__k8b_same_figure_s1.json.gz | 3 stream(s): each one's first bar with notes repeated in every bar of 5 section(s) |
| gardener_original | k8b_same_figure | 2 | yes | studies/framework/degraded/gardener_original/gardener_original__k8b_same_figure_s2.json.gz | 3 stream(s): each one's first bar with notes repeated in every bar of 11 section(s) |
| gardener_original | k9a_tonic | 1 | yes | studies/framework/degraded/gardener_original/gardener_original__k9a_tonic_s1.json.gz | 42 bars set to the tonic chord; the parts still play the old harmony |
| gardener_original | k9a_tonic | 2 | yes | studies/framework/degraded/gardener_original/gardener_original__k9a_tonic_s2.json.gz | 82 bars set to the tonic chord; the parts still play the old harmony |
| gardener_original | k9b_chords_shuf | 1 | yes | studies/framework/degraded/gardener_original/gardener_original__k9b_chords_shuf_s1.json.gz | the parts still play the old harmony |
| gardener_original | k9b_chords_shuf | 2 | yes | studies/framework/degraded/gardener_original/gardener_original__k9b_chords_shuf_s2.json.gz | the parts still play the old harmony |
| gardener_original | k10_keyword_passing | 1 | partly | studies/framework/degraded/gardener_original/gardener_original__k10_keyword_passing_s1.json.gz | LEFT: 1 line(s) whose key word was already a passing note, or too short to move; 32 key words made passing notes |
| gardener_original | k10_keyword_passing | 2 | partly | studies/framework/degraded/gardener_original/gardener_original__k10_keyword_passing_s2.json.gz | LEFT: 1 line(s) whose key word was already a passing note, or too short to move; 32 key words made passing notes |
| gardener_original | k11_refrain_under | 1 | yes | studies/framework/degraded/gardener_original/gardener_original__k11_refrain_under_s1.json.gz | Refrain 3 lowered 5 scale degrees, under Refrain 1's top |
| gardener_original | k11_refrain_under | 2 | yes | studies/framework/degraded/gardener_original/gardener_original__k11_refrain_under_s2.json.gz | Refrain 3 lowered 7 scale degrees, under Refrain 1's top |
| gardener_original | k12_line_flat | 1 | yes | studies/framework/degraded/gardener_original/gardener_original__k12_line_flat_s1.json.gz | 4 line(s) flattened to two pitches |
| gardener_original | k12_line_flat | 2 | yes | studies/framework/degraded/gardener_original/gardener_original__k12_line_flat_s2.json.gz | 13 line(s) flattened to two pitches |
| gardener_original | k13_return_removed | 1 | yes | studies/framework/degraded/gardener_original/gardener_original__k13_return_removed_s1.json.gz | 1 8-bar return(s) found; 1 given a new contour; 0 left |
| gardener_original | k13_return_removed | 2 | yes | studies/framework/degraded/gardener_original/gardener_original__k13_return_removed_s2.json.gz | 1 8-bar return(s) found; 1 given a new contour; 0 left |
| real01 | k1_lines | 1 | partly | outside the repo: real01/real01__k1_lines_s1.json | LEFT: Clip 2: no two different lines fit each other's slots |
| real01 | k1_lines | 2 | no | — | LEFT: Clip 1: no arrangement moves every line into a slot it fits; LEFT: Clip 2: no arrangement moves every line into a slot it fits |
| real01 | k2_sections | 1 | yes | outside the repo: real01/real01__k2_sections_s1.json |  |
| real01 | k2_sections | 2 | yes | outside the repo: real01/real01__k2_sections_s2.json |  |
| real01 | k3_refrain_low | 1 | yes | outside the repo: real01/real01__k3_refrain_low_s1.json | no section marked as refrain: Clip 1 (highest median) taken as the refrain; median lift +5.0 semitones; 1 refrain(s) lowered 1 scale degree |
| real01 | k3_refrain_low | 2 | yes | outside the repo: real01/real01__k3_refrain_low_s2.json | no section marked as refrain: Clip 1 (highest median) taken as the refrain; median lift +5.0 semitones; 1 refrain(s) lowered 3 scale degrees |
| real01 | k4_top_unstressed | 1 | no | — | no syllable stresses in the record |
| real01 | k4_top_unstressed | 2 | no | — | no syllable stresses in the record |
| real01 | k5_even_rhythm | 1 | yes | outside the repo: real01/real01__k5_even_rhythm_s1.json |  |
| real01 | k5_even_rhythm | 2 | yes | outside the repo: real01/real01__k5_even_rhythm_s2.json |  |
| real01 | k6_random_pitch | 1 | yes | outside the repo: real01/real01__k6_random_pitch_s1.json |  |
| real01 | k6_random_pitch | 2 | yes | outside the repo: real01/real01__k6_random_pitch_s2.json |  |
| real01 | k7_title_returns | 1 | no | — | no words in the record |
| real01 | k7_title_returns | 2 | no | — | no words in the record |
| real01 | k8a_held_chord | 1 | no | — | no accompaniment parts in the record |
| real01 | k8a_held_chord | 2 | no | — | no accompaniment parts in the record |
| real01 | k8b_same_figure | 1 | no | — | no accompaniment parts in the record |
| real01 | k8b_same_figure | 2 | no | — | no accompaniment parts in the record |
| real01 | k9a_tonic | 1 | yes | outside the repo: real01/real01__k9a_tonic_s1.json | 10 bars set to the tonic chord; the parts still play the old harmony |
| real01 | k9a_tonic | 2 | yes | outside the repo: real01/real01__k9a_tonic_s2.json | 18 bars set to the tonic chord; the parts still play the old harmony |
| real01 | k9b_chords_shuf | 1 | yes | outside the repo: real01/real01__k9b_chords_shuf_s1.json | the parts still play the old harmony |
| real01 | k9b_chords_shuf | 2 | yes | outside the repo: real01/real01__k9b_chords_shuf_s2.json | the parts still play the old harmony |
| real01 | k10_keyword_passing | 1 | no | — | no words or stresses in the record |
| real01 | k10_keyword_passing | 2 | no | — | no words or stresses in the record |
| real01 | k11_refrain_under | 1 | no | — | fewer than two refrains |
| real01 | k11_refrain_under | 2 | no | — | fewer than two refrains |
| real01 | k12_line_flat | 1 | partly | outside the repo: real01/real01__k12_line_flat_s1.json | no section marked as refrain: Clip 1 (highest median) taken as the refrain; FALLBACK: no title line sung: the first refrain's first line used; 1 line(s) flattened to two pitches |
| real01 | k12_line_flat | 2 | yes | outside the repo: real01/real01__k12_line_flat_s2.json | no section marked as refrain: Clip 1 (highest median) taken as the refrain; 3 line(s) flattened to two pitches |
| real01 | k13_return_removed | 1 | no | — | no 8-bar return in the song (fix 181's finding for the engine's songs) |
| real01 | k13_return_removed | 2 | no | — | no 8-bar return in the song (fix 181's finding for the engine's songs) |
| real02 | k1_lines | 1 | yes | outside the repo: real02/real02__k1_lines_s1.json |  |
| real02 | k1_lines | 2 | partly | outside the repo: real02/real02__k1_lines_s2.json | LEFT: Clip 1: no arrangement moves every line into a slot it fits; LEFT: Clip 2: no arrangement moves every line into a slot it fits |
| real02 | k2_sections | 1 | yes | outside the repo: real02/real02__k2_sections_s1.json |  |
| real02 | k2_sections | 2 | yes | outside the repo: real02/real02__k2_sections_s2.json |  |
| real02 | k3_refrain_low | 1 | yes | outside the repo: real02/real02__k3_refrain_low_s1.json | no section marked as refrain: Clip 3 (highest median) taken as the refrain; median lift +4.0 semitones; 1 refrain(s) lowered 1 scale degree |
| real02 | k3_refrain_low | 2 | yes | outside the repo: real02/real02__k3_refrain_low_s2.json | no section marked as refrain: Clip 3 (highest median) taken as the refrain; median lift +4.0 semitones; 1 refrain(s) lowered 2 scale degrees |
| real02 | k4_top_unstressed | 1 | no | — | no syllable stresses in the record |
| real02 | k4_top_unstressed | 2 | no | — | no syllable stresses in the record |
| real02 | k5_even_rhythm | 1 | yes | outside the repo: real02/real02__k5_even_rhythm_s1.json |  |
| real02 | k5_even_rhythm | 2 | yes | outside the repo: real02/real02__k5_even_rhythm_s2.json |  |
| real02 | k6_random_pitch | 1 | yes | outside the repo: real02/real02__k6_random_pitch_s1.json |  |
| real02 | k6_random_pitch | 2 | yes | outside the repo: real02/real02__k6_random_pitch_s2.json |  |
| real02 | k7_title_returns | 1 | no | — | no words in the record |
| real02 | k7_title_returns | 2 | no | — | no words in the record |
| real02 | k8a_held_chord | 1 | no | — | no accompaniment parts in the record |
| real02 | k8a_held_chord | 2 | no | — | no accompaniment parts in the record |
| real02 | k8b_same_figure | 1 | no | — | no accompaniment parts in the record |
| real02 | k8b_same_figure | 2 | no | — | no accompaniment parts in the record |
| real02 | k9a_tonic | 1 | yes | outside the repo: real02/real02__k9a_tonic_s1.json | 10 bars set to the tonic chord; the parts still play the old harmony |
| real02 | k9a_tonic | 2 | yes | outside the repo: real02/real02__k9a_tonic_s2.json | 34 bars set to the tonic chord; the parts still play the old harmony |
| real02 | k9b_chords_shuf | 1 | yes | outside the repo: real02/real02__k9b_chords_shuf_s1.json | the parts still play the old harmony |
| real02 | k9b_chords_shuf | 2 | yes | outside the repo: real02/real02__k9b_chords_shuf_s2.json | the parts still play the old harmony |
| real02 | k10_keyword_passing | 1 | no | — | no words or stresses in the record |
| real02 | k10_keyword_passing | 2 | no | — | no words or stresses in the record |
| real02 | k11_refrain_under | 1 | no | — | fewer than two refrains |
| real02 | k11_refrain_under | 2 | no | — | fewer than two refrains |
| real02 | k12_line_flat | 1 | partly | outside the repo: real02/real02__k12_line_flat_s1.json | no section marked as refrain: Clip 3 (highest median) taken as the refrain; FALLBACK: no title line sung: the first refrain's first line used; 1 line(s) flattened to two pitches |
| real02 | k12_line_flat | 2 | yes | outside the repo: real02/real02__k12_line_flat_s2.json | no section marked as refrain: Clip 3 (highest median) taken as the refrain; 3 line(s) flattened to two pitches |
| real02 | k13_return_removed | 1 | no | — | no 8-bar return in the song (fix 181's finding for the engine's songs) |
| real02 | k13_return_removed | 2 | no | — | no 8-bar return in the song (fix 181's finding for the engine's songs) |
| real03 | k1_lines | 1 | yes | outside the repo: real03/real03__k1_lines_s1.json |  |
| real03 | k1_lines | 2 | no | — | LEFT: Clip 2: no arrangement moves every line into a slot it fits |
| real03 | k2_sections | 1 | yes | outside the repo: real03/real03__k2_sections_s1.json |  |
| real03 | k2_sections | 2 | yes | outside the repo: real03/real03__k2_sections_s2.json |  |
| real03 | k3_refrain_low | 1 | yes | outside the repo: real03/real03__k3_refrain_low_s1.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; median lift +6.0 semitones; 1 refrain(s) lowered 2 scale degrees |
| real03 | k3_refrain_low | 2 | yes | outside the repo: real03/real03__k3_refrain_low_s2.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; median lift +6.0 semitones; 1 refrain(s) lowered 4 scale degrees |
| real03 | k4_top_unstressed | 1 | no | — | no syllable stresses in the record |
| real03 | k4_top_unstressed | 2 | no | — | no syllable stresses in the record |
| real03 | k5_even_rhythm | 1 | yes | outside the repo: real03/real03__k5_even_rhythm_s1.json |  |
| real03 | k5_even_rhythm | 2 | yes | outside the repo: real03/real03__k5_even_rhythm_s2.json |  |
| real03 | k6_random_pitch | 1 | yes | outside the repo: real03/real03__k6_random_pitch_s1.json |  |
| real03 | k6_random_pitch | 2 | yes | outside the repo: real03/real03__k6_random_pitch_s2.json |  |
| real03 | k7_title_returns | 1 | no | — | no words in the record |
| real03 | k7_title_returns | 2 | no | — | no words in the record |
| real03 | k8a_held_chord | 1 | no | — | no accompaniment parts in the record |
| real03 | k8a_held_chord | 2 | no | — | no accompaniment parts in the record |
| real03 | k8b_same_figure | 1 | no | — | no accompaniment parts in the record |
| real03 | k8b_same_figure | 2 | no | — | no accompaniment parts in the record |
| real03 | k9a_tonic | 1 | yes | outside the repo: real03/real03__k9a_tonic_s1.json | 16 bars set to the tonic chord; the parts still play the old harmony |
| real03 | k9a_tonic | 2 | yes | outside the repo: real03/real03__k9a_tonic_s2.json | 24 bars set to the tonic chord; the parts still play the old harmony |
| real03 | k9b_chords_shuf | 1 | yes | outside the repo: real03/real03__k9b_chords_shuf_s1.json | the parts still play the old harmony |
| real03 | k9b_chords_shuf | 2 | yes | outside the repo: real03/real03__k9b_chords_shuf_s2.json | the parts still play the old harmony |
| real03 | k10_keyword_passing | 1 | no | — | no words or stresses in the record |
| real03 | k10_keyword_passing | 2 | no | — | no words or stresses in the record |
| real03 | k11_refrain_under | 1 | no | — | fewer than two refrains |
| real03 | k11_refrain_under | 2 | no | — | fewer than two refrains |
| real03 | k12_line_flat | 1 | no | — | no section marked as refrain: Clip 2 (highest median) taken as the refrain; FALLBACK: no title line sung: the first refrain's first line used; 0 line(s) flattened to two pitches |
| real03 | k12_line_flat | 2 | yes | outside the repo: real03/real03__k12_line_flat_s2.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; 3 line(s) flattened to two pitches |
| real03 | k13_return_removed | 1 | no | — | no 8-bar return in the song (fix 181's finding for the engine's songs) |
| real03 | k13_return_removed | 2 | no | — | no 8-bar return in the song (fix 181's finding for the engine's songs) |
| real04 | k1_lines | 1 | yes | outside the repo: real04/real04__k1_lines_s1.json |  |
| real04 | k1_lines | 2 | no | — | LEFT: Clip 1: no arrangement moves every line into a slot it fits; LEFT: Clip 2: no arrangement moves every line into a slot it fits |
| real04 | k2_sections | 1 | yes | outside the repo: real04/real04__k2_sections_s1.json |  |
| real04 | k2_sections | 2 | yes | outside the repo: real04/real04__k2_sections_s2.json |  |
| real04 | k3_refrain_low | 1 | partly | outside the repo: real04/real04__k3_refrain_low_s1.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; FALLBACK: the lift is 1 scale degree, so half of it cannot be made; every other refrain lowered by all of it; median lift +2.0 semitones; 1 refrain(s) lowered 1 scale degree |
| real04 | k3_refrain_low | 2 | yes | outside the repo: real04/real04__k3_refrain_low_s2.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; median lift +2.0 semitones; 1 refrain(s) lowered 1 scale degree |
| real04 | k4_top_unstressed | 1 | no | — | no syllable stresses in the record |
| real04 | k4_top_unstressed | 2 | no | — | no syllable stresses in the record |
| real04 | k5_even_rhythm | 1 | yes | outside the repo: real04/real04__k5_even_rhythm_s1.json |  |
| real04 | k5_even_rhythm | 2 | yes | outside the repo: real04/real04__k5_even_rhythm_s2.json |  |
| real04 | k6_random_pitch | 1 | yes | outside the repo: real04/real04__k6_random_pitch_s1.json |  |
| real04 | k6_random_pitch | 2 | yes | outside the repo: real04/real04__k6_random_pitch_s2.json |  |
| real04 | k7_title_returns | 1 | no | — | no words in the record |
| real04 | k7_title_returns | 2 | no | — | no words in the record |
| real04 | k8a_held_chord | 1 | no | — | no accompaniment parts in the record |
| real04 | k8a_held_chord | 2 | no | — | no accompaniment parts in the record |
| real04 | k8b_same_figure | 1 | no | — | no accompaniment parts in the record |
| real04 | k8b_same_figure | 2 | no | — | no accompaniment parts in the record |
| real04 | k9a_tonic | 1 | yes | outside the repo: real04/real04__k9a_tonic_s1.json | 16 bars set to the tonic chord; the parts still play the old harmony |
| real04 | k9a_tonic | 2 | yes | outside the repo: real04/real04__k9a_tonic_s2.json | 37 bars set to the tonic chord; the parts still play the old harmony |
| real04 | k9b_chords_shuf | 1 | yes | outside the repo: real04/real04__k9b_chords_shuf_s1.json | the parts still play the old harmony |
| real04 | k9b_chords_shuf | 2 | yes | outside the repo: real04/real04__k9b_chords_shuf_s2.json | the parts still play the old harmony |
| real04 | k10_keyword_passing | 1 | no | — | no words or stresses in the record |
| real04 | k10_keyword_passing | 2 | no | — | no words or stresses in the record |
| real04 | k11_refrain_under | 1 | no | — | fewer than two refrains |
| real04 | k11_refrain_under | 2 | no | — | fewer than two refrains |
| real04 | k12_line_flat | 1 | partly | outside the repo: real04/real04__k12_line_flat_s1.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; FALLBACK: no title line sung: the first refrain's first line used; 1 line(s) flattened to two pitches |
| real04 | k12_line_flat | 2 | yes | outside the repo: real04/real04__k12_line_flat_s2.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; 5 line(s) flattened to two pitches |
| real04 | k13_return_removed | 1 | no | — | no 8-bar return in the song (fix 181's finding for the engine's songs) |
| real04 | k13_return_removed | 2 | no | — | no 8-bar return in the song (fix 181's finding for the engine's songs) |
| real05 | k1_lines | 1 | no | — | nothing to change |
| real05 | k1_lines | 2 | no | — | nothing to change |
| real05 | k2_sections | 1 | yes | outside the repo: real05/real05__k2_sections_s1.json |  |
| real05 | k2_sections | 2 | yes | outside the repo: real05/real05__k2_sections_s2.json |  |
| real05 | k3_refrain_low | 1 | yes | outside the repo: real05/real05__k3_refrain_low_s1.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; median lift +9.0 semitones; 1 refrain(s) lowered 3 scale degrees |
| real05 | k3_refrain_low | 2 | yes | outside the repo: real05/real05__k3_refrain_low_s2.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; median lift +9.0 semitones; 1 refrain(s) lowered 5 scale degrees |
| real05 | k4_top_unstressed | 1 | no | — | no syllable stresses in the record |
| real05 | k4_top_unstressed | 2 | no | — | no syllable stresses in the record |
| real05 | k5_even_rhythm | 1 | yes | outside the repo: real05/real05__k5_even_rhythm_s1.json |  |
| real05 | k5_even_rhythm | 2 | yes | outside the repo: real05/real05__k5_even_rhythm_s2.json |  |
| real05 | k6_random_pitch | 1 | yes | outside the repo: real05/real05__k6_random_pitch_s1.json |  |
| real05 | k6_random_pitch | 2 | yes | outside the repo: real05/real05__k6_random_pitch_s2.json |  |
| real05 | k7_title_returns | 1 | no | — | no words in the record |
| real05 | k7_title_returns | 2 | no | — | no words in the record |
| real05 | k8a_held_chord | 1 | no | — | no accompaniment parts in the record |
| real05 | k8a_held_chord | 2 | no | — | no accompaniment parts in the record |
| real05 | k8b_same_figure | 1 | no | — | no accompaniment parts in the record |
| real05 | k8b_same_figure | 2 | no | — | no accompaniment parts in the record |
| real05 | k9a_tonic | 1 | yes | outside the repo: real05/real05__k9a_tonic_s1.json | 4 bars set to the tonic chord; the parts still play the old harmony |
| real05 | k9a_tonic | 2 | yes | outside the repo: real05/real05__k9a_tonic_s2.json | 12 bars set to the tonic chord; the parts still play the old harmony |
| real05 | k9b_chords_shuf | 1 | yes | outside the repo: real05/real05__k9b_chords_shuf_s1.json | the parts still play the old harmony |
| real05 | k9b_chords_shuf | 2 | yes | outside the repo: real05/real05__k9b_chords_shuf_s2.json | the parts still play the old harmony |
| real05 | k10_keyword_passing | 1 | no | — | no words or stresses in the record |
| real05 | k10_keyword_passing | 2 | no | — | no words or stresses in the record |
| real05 | k11_refrain_under | 1 | no | — | fewer than two refrains |
| real05 | k11_refrain_under | 2 | no | — | fewer than two refrains |
| real05 | k12_line_flat | 1 | partly | outside the repo: real05/real05__k12_line_flat_s1.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; FALLBACK: no title line sung: the first refrain's first line used; 1 line(s) flattened to two pitches |
| real05 | k12_line_flat | 2 | yes | outside the repo: real05/real05__k12_line_flat_s2.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; 1 line(s) flattened to two pitches |
| real05 | k13_return_removed | 1 | no | — | no 8-bar return in the song (fix 181's finding for the engine's songs) |
| real05 | k13_return_removed | 2 | no | — | no 8-bar return in the song (fix 181's finding for the engine's songs) |
| real06 | k1_lines | 1 | partly | outside the repo: real06/real06__k1_lines_s1.json | LEFT: Clip 1: no two different lines fit each other's slots |
| real06 | k1_lines | 2 | partly | outside the repo: real06/real06__k1_lines_s2.json | LEFT: Clip 1: no arrangement moves every line into a slot it fits |
| real06 | k2_sections | 1 | yes | outside the repo: real06/real06__k2_sections_s1.json |  |
| real06 | k2_sections | 2 | yes | outside the repo: real06/real06__k2_sections_s2.json |  |
| real06 | k3_refrain_low | 1 | yes | outside the repo: real06/real06__k3_refrain_low_s1.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; median lift +5.0 semitones; 1 refrain(s) lowered 1 scale degree |
| real06 | k3_refrain_low | 2 | yes | outside the repo: real06/real06__k3_refrain_low_s2.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; median lift +5.0 semitones; 1 refrain(s) lowered 3 scale degrees |
| real06 | k4_top_unstressed | 1 | no | — | no syllable stresses in the record |
| real06 | k4_top_unstressed | 2 | no | — | no syllable stresses in the record |
| real06 | k5_even_rhythm | 1 | yes | outside the repo: real06/real06__k5_even_rhythm_s1.json |  |
| real06 | k5_even_rhythm | 2 | yes | outside the repo: real06/real06__k5_even_rhythm_s2.json |  |
| real06 | k6_random_pitch | 1 | yes | outside the repo: real06/real06__k6_random_pitch_s1.json |  |
| real06 | k6_random_pitch | 2 | yes | outside the repo: real06/real06__k6_random_pitch_s2.json |  |
| real06 | k7_title_returns | 1 | no | — | no words in the record |
| real06 | k7_title_returns | 2 | no | — | no words in the record |
| real06 | k8a_held_chord | 1 | no | — | no accompaniment parts in the record |
| real06 | k8a_held_chord | 2 | no | — | no accompaniment parts in the record |
| real06 | k8b_same_figure | 1 | no | — | no accompaniment parts in the record |
| real06 | k8b_same_figure | 2 | no | — | no accompaniment parts in the record |
| real06 | k9a_tonic | 1 | yes | outside the repo: real06/real06__k9a_tonic_s1.json | 8 bars set to the tonic chord; the parts still play the old harmony |
| real06 | k9a_tonic | 2 | yes | outside the repo: real06/real06__k9a_tonic_s2.json | 15 bars set to the tonic chord; the parts still play the old harmony |
| real06 | k9b_chords_shuf | 1 | yes | outside the repo: real06/real06__k9b_chords_shuf_s1.json | the parts still play the old harmony |
| real06 | k9b_chords_shuf | 2 | yes | outside the repo: real06/real06__k9b_chords_shuf_s2.json | the parts still play the old harmony |
| real06 | k10_keyword_passing | 1 | no | — | no words or stresses in the record |
| real06 | k10_keyword_passing | 2 | no | — | no words or stresses in the record |
| real06 | k11_refrain_under | 1 | no | — | fewer than two refrains |
| real06 | k11_refrain_under | 2 | no | — | fewer than two refrains |
| real06 | k12_line_flat | 1 | partly | outside the repo: real06/real06__k12_line_flat_s1.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; FALLBACK: no title line sung: the first refrain's first line used; 1 line(s) flattened to two pitches |
| real06 | k12_line_flat | 2 | yes | outside the repo: real06/real06__k12_line_flat_s2.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; 2 line(s) flattened to two pitches |
| real06 | k13_return_removed | 1 | no | — | no 8-bar return in the song (fix 181's finding for the engine's songs) |
| real06 | k13_return_removed | 2 | no | — | no 8-bar return in the song (fix 181's finding for the engine's songs) |
| real07 | k1_lines | 1 | partly | outside the repo: real07/real07__k1_lines_s1.json | LEFT: Clip 1: no two different lines fit each other's slots; LEFT: Clip 2: no two different lines fit each other's slots; LEFT: Clip 3: no two different lines fit each other's slots |
| real07 | k1_lines | 2 | no | — | LEFT: Clip 1: no arrangement moves every line into a slot it fits; LEFT: Clip 2: no arrangement moves every line into a slot it fits; LEFT: Clip 3: no arrangement moves every line into a slot it fits; LEFT: Clip 4: no arrangement moves every line into a slot it fits |
| real07 | k2_sections | 1 | yes | outside the repo: real07/real07__k2_sections_s1.json |  |
| real07 | k2_sections | 2 | yes | outside the repo: real07/real07__k2_sections_s2.json |  |
| real07 | k3_refrain_low | 1 | partly | outside the repo: real07/real07__k3_refrain_low_s1.json | no section marked as refrain: Clip 1 (highest median) taken as the refrain; FALLBACK: the lift is 1 scale degree, so half of it cannot be made; every other refrain lowered by all of it; median lift +2.0 semitones; 1 refrain(s) lowered 1 scale degree |
| real07 | k3_refrain_low | 2 | yes | outside the repo: real07/real07__k3_refrain_low_s2.json | no section marked as refrain: Clip 1 (highest median) taken as the refrain; median lift +2.0 semitones; 1 refrain(s) lowered 1 scale degree |
| real07 | k4_top_unstressed | 1 | no | — | no syllable stresses in the record |
| real07 | k4_top_unstressed | 2 | no | — | no syllable stresses in the record |
| real07 | k5_even_rhythm | 1 | yes | outside the repo: real07/real07__k5_even_rhythm_s1.json |  |
| real07 | k5_even_rhythm | 2 | yes | outside the repo: real07/real07__k5_even_rhythm_s2.json |  |
| real07 | k6_random_pitch | 1 | yes | outside the repo: real07/real07__k6_random_pitch_s1.json |  |
| real07 | k6_random_pitch | 2 | yes | outside the repo: real07/real07__k6_random_pitch_s2.json |  |
| real07 | k7_title_returns | 1 | no | — | no words in the record |
| real07 | k7_title_returns | 2 | no | — | no words in the record |
| real07 | k8a_held_chord | 1 | no | — | no accompaniment parts in the record |
| real07 | k8a_held_chord | 2 | no | — | no accompaniment parts in the record |
| real07 | k8b_same_figure | 1 | no | — | no accompaniment parts in the record |
| real07 | k8b_same_figure | 2 | no | — | no accompaniment parts in the record |
| real07 | k9a_tonic | 1 | yes | outside the repo: real07/real07__k9a_tonic_s1.json | 24 bars set to the tonic chord; the parts still play the old harmony |
| real07 | k9a_tonic | 2 | yes | outside the repo: real07/real07__k9a_tonic_s2.json | 48 bars set to the tonic chord; the parts still play the old harmony |
| real07 | k9b_chords_shuf | 1 | yes | outside the repo: real07/real07__k9b_chords_shuf_s1.json | the parts still play the old harmony |
| real07 | k9b_chords_shuf | 2 | yes | outside the repo: real07/real07__k9b_chords_shuf_s2.json | the parts still play the old harmony |
| real07 | k10_keyword_passing | 1 | no | — | no words or stresses in the record |
| real07 | k10_keyword_passing | 2 | no | — | no words or stresses in the record |
| real07 | k11_refrain_under | 1 | no | — | fewer than two refrains |
| real07 | k11_refrain_under | 2 | no | — | fewer than two refrains |
| real07 | k12_line_flat | 1 | partly | outside the repo: real07/real07__k12_line_flat_s1.json | no section marked as refrain: Clip 1 (highest median) taken as the refrain; FALLBACK: no title line sung: the first refrain's first line used; 1 line(s) flattened to two pitches |
| real07 | k12_line_flat | 2 | yes | outside the repo: real07/real07__k12_line_flat_s2.json | no section marked as refrain: Clip 1 (highest median) taken as the refrain; 3 line(s) flattened to two pitches |
| real07 | k13_return_removed | 1 | no | — | no 8-bar return in the song (fix 181's finding for the engine's songs) |
| real07 | k13_return_removed | 2 | no | — | no 8-bar return in the song (fix 181's finding for the engine's songs) |
| real08 | k1_lines | 1 | no | — | nothing to change |
| real08 | k1_lines | 2 | no | — | nothing to change |
| real08 | k2_sections | 1 | yes | outside the repo: real08/real08__k2_sections_s1.json |  |
| real08 | k2_sections | 2 | yes | outside the repo: real08/real08__k2_sections_s2.json |  |
| real08 | k3_refrain_low | 1 | yes | outside the repo: real08/real08__k3_refrain_low_s1.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; median lift +6.0 semitones; 1 refrain(s) lowered 2 scale degrees |
| real08 | k3_refrain_low | 2 | yes | outside the repo: real08/real08__k3_refrain_low_s2.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; median lift +6.0 semitones; 1 refrain(s) lowered 4 scale degrees |
| real08 | k4_top_unstressed | 1 | no | — | no syllable stresses in the record |
| real08 | k4_top_unstressed | 2 | no | — | no syllable stresses in the record |
| real08 | k5_even_rhythm | 1 | yes | outside the repo: real08/real08__k5_even_rhythm_s1.json |  |
| real08 | k5_even_rhythm | 2 | yes | outside the repo: real08/real08__k5_even_rhythm_s2.json |  |
| real08 | k6_random_pitch | 1 | yes | outside the repo: real08/real08__k6_random_pitch_s1.json |  |
| real08 | k6_random_pitch | 2 | yes | outside the repo: real08/real08__k6_random_pitch_s2.json |  |
| real08 | k7_title_returns | 1 | no | — | no words in the record |
| real08 | k7_title_returns | 2 | no | — | no words in the record |
| real08 | k8a_held_chord | 1 | no | — | no accompaniment parts in the record |
| real08 | k8a_held_chord | 2 | no | — | no accompaniment parts in the record |
| real08 | k8b_same_figure | 1 | no | — | no accompaniment parts in the record |
| real08 | k8b_same_figure | 2 | no | — | no accompaniment parts in the record |
| real08 | k9a_tonic | 1 | yes | outside the repo: real08/real08__k9a_tonic_s1.json | 8 bars set to the tonic chord; the parts still play the old harmony |
| real08 | k9a_tonic | 2 | yes | outside the repo: real08/real08__k9a_tonic_s2.json | 16 bars set to the tonic chord; the parts still play the old harmony |
| real08 | k9b_chords_shuf | 1 | yes | outside the repo: real08/real08__k9b_chords_shuf_s1.json | the parts still play the old harmony |
| real08 | k9b_chords_shuf | 2 | yes | outside the repo: real08/real08__k9b_chords_shuf_s2.json | the parts still play the old harmony |
| real08 | k10_keyword_passing | 1 | no | — | no words or stresses in the record |
| real08 | k10_keyword_passing | 2 | no | — | no words or stresses in the record |
| real08 | k11_refrain_under | 1 | no | — | fewer than two refrains |
| real08 | k11_refrain_under | 2 | no | — | fewer than two refrains |
| real08 | k12_line_flat | 1 | partly | outside the repo: real08/real08__k12_line_flat_s1.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; FALLBACK: no title line sung: the first refrain's first line used; 1 line(s) flattened to two pitches |
| real08 | k12_line_flat | 2 | yes | outside the repo: real08/real08__k12_line_flat_s2.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; 1 line(s) flattened to two pitches |
| real08 | k13_return_removed | 1 | no | — | no 8-bar return in the song (fix 181's finding for the engine's songs) |
| real08 | k13_return_removed | 2 | no | — | no 8-bar return in the song (fix 181's finding for the engine's songs) |
| real09 | k1_lines | 1 | no | — | LEFT: Clip 1: no two different lines fit each other's slots |
| real09 | k1_lines | 2 | no | — | LEFT: Clip 1: no arrangement moves every line into a slot it fits |
| real09 | k2_sections | 1 | yes | outside the repo: real09/real09__k2_sections_s1.json |  |
| real09 | k2_sections | 2 | yes | outside the repo: real09/real09__k2_sections_s2.json |  |
| real09 | k3_refrain_low | 1 | yes | outside the repo: real09/real09__k3_refrain_low_s1.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; median lift +3.0 semitones; 1 refrain(s) lowered 1 scale degree |
| real09 | k3_refrain_low | 2 | yes | outside the repo: real09/real09__k3_refrain_low_s2.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; median lift +3.0 semitones; 1 refrain(s) lowered 2 scale degrees |
| real09 | k4_top_unstressed | 1 | no | — | no syllable stresses in the record |
| real09 | k4_top_unstressed | 2 | no | — | no syllable stresses in the record |
| real09 | k5_even_rhythm | 1 | yes | outside the repo: real09/real09__k5_even_rhythm_s1.json |  |
| real09 | k5_even_rhythm | 2 | yes | outside the repo: real09/real09__k5_even_rhythm_s2.json |  |
| real09 | k6_random_pitch | 1 | yes | outside the repo: real09/real09__k6_random_pitch_s1.json |  |
| real09 | k6_random_pitch | 2 | yes | outside the repo: real09/real09__k6_random_pitch_s2.json |  |
| real09 | k7_title_returns | 1 | no | — | no words in the record |
| real09 | k7_title_returns | 2 | no | — | no words in the record |
| real09 | k8a_held_chord | 1 | no | — | no accompaniment parts in the record |
| real09 | k8a_held_chord | 2 | no | — | no accompaniment parts in the record |
| real09 | k8b_same_figure | 1 | no | — | no accompaniment parts in the record |
| real09 | k8b_same_figure | 2 | no | — | no accompaniment parts in the record |
| real09 | k9a_tonic | 1 | yes | outside the repo: real09/real09__k9a_tonic_s1.json | 8 bars set to the tonic chord; the parts still play the old harmony |
| real09 | k9a_tonic | 2 | yes | outside the repo: real09/real09__k9a_tonic_s2.json | 16 bars set to the tonic chord; the parts still play the old harmony |
| real09 | k9b_chords_shuf | 1 | yes | outside the repo: real09/real09__k9b_chords_shuf_s1.json | the parts still play the old harmony |
| real09 | k9b_chords_shuf | 2 | yes | outside the repo: real09/real09__k9b_chords_shuf_s2.json | the parts still play the old harmony |
| real09 | k10_keyword_passing | 1 | no | — | no words or stresses in the record |
| real09 | k10_keyword_passing | 2 | no | — | no words or stresses in the record |
| real09 | k11_refrain_under | 1 | no | — | fewer than two refrains |
| real09 | k11_refrain_under | 2 | no | — | fewer than two refrains |
| real09 | k12_line_flat | 1 | partly | outside the repo: real09/real09__k12_line_flat_s1.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; FALLBACK: no title line sung: the first refrain's first line used; 1 line(s) flattened to two pitches |
| real09 | k12_line_flat | 2 | yes | outside the repo: real09/real09__k12_line_flat_s2.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; 1 line(s) flattened to two pitches |
| real09 | k13_return_removed | 1 | no | — | no 8-bar return in the song (fix 181's finding for the engine's songs) |
| real09 | k13_return_removed | 2 | no | — | no 8-bar return in the song (fix 181's finding for the engine's songs) |
| real10 | k1_lines | 1 | yes | outside the repo: real10/real10__k1_lines_s1.json |  |
| real10 | k1_lines | 2 | yes | outside the repo: real10/real10__k1_lines_s2.json |  |
| real10 | k2_sections | 1 | yes | outside the repo: real10/real10__k2_sections_s1.json |  |
| real10 | k2_sections | 2 | yes | outside the repo: real10/real10__k2_sections_s2.json |  |
| real10 | k3_refrain_low | 1 | yes | outside the repo: real10/real10__k3_refrain_low_s1.json | no section marked as refrain: Clip 1 (highest median) taken as the refrain; median lift +3.5 semitones; 1 refrain(s) lowered 1 scale degree |
| real10 | k3_refrain_low | 2 | yes | outside the repo: real10/real10__k3_refrain_low_s2.json | no section marked as refrain: Clip 1 (highest median) taken as the refrain; median lift +3.5 semitones; 1 refrain(s) lowered 2 scale degrees |
| real10 | k4_top_unstressed | 1 | no | — | no syllable stresses in the record |
| real10 | k4_top_unstressed | 2 | no | — | no syllable stresses in the record |
| real10 | k5_even_rhythm | 1 | yes | outside the repo: real10/real10__k5_even_rhythm_s1.json |  |
| real10 | k5_even_rhythm | 2 | yes | outside the repo: real10/real10__k5_even_rhythm_s2.json |  |
| real10 | k6_random_pitch | 1 | yes | outside the repo: real10/real10__k6_random_pitch_s1.json |  |
| real10 | k6_random_pitch | 2 | yes | outside the repo: real10/real10__k6_random_pitch_s2.json |  |
| real10 | k7_title_returns | 1 | no | — | no words in the record |
| real10 | k7_title_returns | 2 | no | — | no words in the record |
| real10 | k8a_held_chord | 1 | no | — | no accompaniment parts in the record |
| real10 | k8a_held_chord | 2 | no | — | no accompaniment parts in the record |
| real10 | k8b_same_figure | 1 | no | — | no accompaniment parts in the record |
| real10 | k8b_same_figure | 2 | no | — | no accompaniment parts in the record |
| real10 | k9a_tonic | 1 | yes | outside the repo: real10/real10__k9a_tonic_s1.json | 10 bars set to the tonic chord; the parts still play the old harmony |
| real10 | k9a_tonic | 2 | yes | outside the repo: real10/real10__k9a_tonic_s2.json | 18 bars set to the tonic chord; the parts still play the old harmony |
| real10 | k9b_chords_shuf | 1 | yes | outside the repo: real10/real10__k9b_chords_shuf_s1.json | the parts still play the old harmony |
| real10 | k9b_chords_shuf | 2 | yes | outside the repo: real10/real10__k9b_chords_shuf_s2.json | the parts still play the old harmony |
| real10 | k10_keyword_passing | 1 | no | — | no words or stresses in the record |
| real10 | k10_keyword_passing | 2 | no | — | no words or stresses in the record |
| real10 | k11_refrain_under | 1 | no | — | fewer than two refrains |
| real10 | k11_refrain_under | 2 | no | — | fewer than two refrains |
| real10 | k12_line_flat | 1 | partly | outside the repo: real10/real10__k12_line_flat_s1.json | no section marked as refrain: Clip 1 (highest median) taken as the refrain; FALLBACK: no title line sung: the first refrain's first line used; 1 line(s) flattened to two pitches |
| real10 | k12_line_flat | 2 | yes | outside the repo: real10/real10__k12_line_flat_s2.json | no section marked as refrain: Clip 1 (highest median) taken as the refrain; 2 line(s) flattened to two pitches |
| real10 | k13_return_removed | 1 | no | — | no 8-bar return in the song (fix 181's finding for the engine's songs) |
| real10 | k13_return_removed | 2 | no | — | no 8-bar return in the song (fix 181's finding for the engine's songs) |
| real11 | k1_lines | 1 | no | — | nothing to change |
| real11 | k1_lines | 2 | no | — | nothing to change |
| real11 | k2_sections | 1 | yes | outside the repo: real11/real11__k2_sections_s1.json |  |
| real11 | k2_sections | 2 | yes | outside the repo: real11/real11__k2_sections_s2.json |  |
| real11 | k3_refrain_low | 1 | yes | outside the repo: real11/real11__k3_refrain_low_s1.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; median lift +3.0 semitones; 1 refrain(s) lowered 1 scale degree |
| real11 | k3_refrain_low | 2 | yes | outside the repo: real11/real11__k3_refrain_low_s2.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; median lift +3.0 semitones; 1 refrain(s) lowered 2 scale degrees |
| real11 | k4_top_unstressed | 1 | no | — | no syllable stresses in the record |
| real11 | k4_top_unstressed | 2 | no | — | no syllable stresses in the record |
| real11 | k5_even_rhythm | 1 | yes | outside the repo: real11/real11__k5_even_rhythm_s1.json |  |
| real11 | k5_even_rhythm | 2 | yes | outside the repo: real11/real11__k5_even_rhythm_s2.json |  |
| real11 | k6_random_pitch | 1 | yes | outside the repo: real11/real11__k6_random_pitch_s1.json |  |
| real11 | k6_random_pitch | 2 | yes | outside the repo: real11/real11__k6_random_pitch_s2.json |  |
| real11 | k7_title_returns | 1 | no | — | no words in the record |
| real11 | k7_title_returns | 2 | no | — | no words in the record |
| real11 | k8a_held_chord | 1 | no | — | no accompaniment parts in the record |
| real11 | k8a_held_chord | 2 | no | — | no accompaniment parts in the record |
| real11 | k8b_same_figure | 1 | no | — | no accompaniment parts in the record |
| real11 | k8b_same_figure | 2 | no | — | no accompaniment parts in the record |
| real11 | k9a_tonic | 1 | yes | outside the repo: real11/real11__k9a_tonic_s1.json | 19 bars set to the tonic chord; the parts still play the old harmony |
| real11 | k9a_tonic | 2 | yes | outside the repo: real11/real11__k9a_tonic_s2.json | 41 bars set to the tonic chord; the parts still play the old harmony |
| real11 | k9b_chords_shuf | 1 | yes | outside the repo: real11/real11__k9b_chords_shuf_s1.json | the parts still play the old harmony |
| real11 | k9b_chords_shuf | 2 | yes | outside the repo: real11/real11__k9b_chords_shuf_s2.json | the parts still play the old harmony |
| real11 | k10_keyword_passing | 1 | no | — | no words or stresses in the record |
| real11 | k10_keyword_passing | 2 | no | — | no words or stresses in the record |
| real11 | k11_refrain_under | 1 | no | — | fewer than two refrains |
| real11 | k11_refrain_under | 2 | no | — | fewer than two refrains |
| real11 | k12_line_flat | 1 | partly | outside the repo: real11/real11__k12_line_flat_s1.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; FALLBACK: no title line sung: the first refrain's first line used; 1 line(s) flattened to two pitches |
| real11 | k12_line_flat | 2 | yes | outside the repo: real11/real11__k12_line_flat_s2.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; 1 line(s) flattened to two pitches |
| real11 | k13_return_removed | 1 | no | — | no 8-bar return in the song (fix 181's finding for the engine's songs) |
| real11 | k13_return_removed | 2 | no | — | no 8-bar return in the song (fix 181's finding for the engine's songs) |
| real12 | k1_lines | 1 | partly | outside the repo: real12/real12__k1_lines_s1.json | LEFT: Clip 2: no two different lines fit each other's slots |
| real12 | k1_lines | 2 | no | — | LEFT: Clip 1: no arrangement moves every line into a slot it fits; LEFT: Clip 2: no arrangement moves every line into a slot it fits |
| real12 | k2_sections | 1 | yes | outside the repo: real12/real12__k2_sections_s1.json |  |
| real12 | k2_sections | 2 | yes | outside the repo: real12/real12__k2_sections_s2.json |  |
| real12 | k3_refrain_low | 1 | no | — | the refrain sits no higher than the verse (median lift +1.0 semitones): no lift to remove |
| real12 | k3_refrain_low | 2 | no | — | the refrain sits no higher than the verse (median lift +1.0 semitones): no lift to remove |
| real12 | k4_top_unstressed | 1 | no | — | no syllable stresses in the record |
| real12 | k4_top_unstressed | 2 | no | — | no syllable stresses in the record |
| real12 | k5_even_rhythm | 1 | yes | outside the repo: real12/real12__k5_even_rhythm_s1.json |  |
| real12 | k5_even_rhythm | 2 | yes | outside the repo: real12/real12__k5_even_rhythm_s2.json |  |
| real12 | k6_random_pitch | 1 | yes | outside the repo: real12/real12__k6_random_pitch_s1.json |  |
| real12 | k6_random_pitch | 2 | yes | outside the repo: real12/real12__k6_random_pitch_s2.json |  |
| real12 | k7_title_returns | 1 | no | — | no words in the record |
| real12 | k7_title_returns | 2 | no | — | no words in the record |
| real12 | k8a_held_chord | 1 | no | — | no accompaniment parts in the record |
| real12 | k8a_held_chord | 2 | no | — | no accompaniment parts in the record |
| real12 | k8b_same_figure | 1 | no | — | no accompaniment parts in the record |
| real12 | k8b_same_figure | 2 | no | — | no accompaniment parts in the record |
| real12 | k9a_tonic | 1 | yes | outside the repo: real12/real12__k9a_tonic_s1.json | 8 bars set to the tonic chord; the parts still play the old harmony |
| real12 | k9a_tonic | 2 | yes | outside the repo: real12/real12__k9a_tonic_s2.json | 26 bars set to the tonic chord; the parts still play the old harmony |
| real12 | k9b_chords_shuf | 1 | yes | outside the repo: real12/real12__k9b_chords_shuf_s1.json | the parts still play the old harmony |
| real12 | k9b_chords_shuf | 2 | yes | outside the repo: real12/real12__k9b_chords_shuf_s2.json | the parts still play the old harmony |
| real12 | k10_keyword_passing | 1 | no | — | no words or stresses in the record |
| real12 | k10_keyword_passing | 2 | no | — | no words or stresses in the record |
| real12 | k11_refrain_under | 1 | no | — | fewer than two refrains |
| real12 | k11_refrain_under | 2 | no | — | fewer than two refrains |
| real12 | k12_line_flat | 1 | partly | outside the repo: real12/real12__k12_line_flat_s1.json | no section marked as refrain: Clip 3 (highest median) taken as the refrain; FALLBACK: no title line sung: the first refrain's first line used; 1 line(s) flattened to two pitches |
| real12 | k12_line_flat | 2 | yes | outside the repo: real12/real12__k12_line_flat_s2.json | no section marked as refrain: Clip 3 (highest median) taken as the refrain; 1 line(s) flattened to two pitches |
| real12 | k13_return_removed | 1 | no | — | no 8-bar return in the song (fix 181's finding for the engine's songs) |
| real12 | k13_return_removed | 2 | no | — | no 8-bar return in the song (fix 181's finding for the engine's songs) |
| real13 | k1_lines | 1 | yes | outside the repo: real13/real13__k1_lines_s1.json |  |
| real13 | k1_lines | 2 | partly | outside the repo: real13/real13__k1_lines_s2.json | LEFT: Clip 1: no arrangement moves every line into a slot it fits |
| real13 | k2_sections | 1 | yes | outside the repo: real13/real13__k2_sections_s1.json |  |
| real13 | k2_sections | 2 | yes | outside the repo: real13/real13__k2_sections_s2.json |  |
| real13 | k3_refrain_low | 1 | yes | outside the repo: real13/real13__k3_refrain_low_s1.json | no section marked as refrain: Clip 3 (highest median) taken as the refrain; median lift +7.0 semitones; 1 refrain(s) lowered 2 scale degrees |
| real13 | k3_refrain_low | 2 | yes | outside the repo: real13/real13__k3_refrain_low_s2.json | no section marked as refrain: Clip 3 (highest median) taken as the refrain; median lift +7.0 semitones; 1 refrain(s) lowered 4 scale degrees |
| real13 | k4_top_unstressed | 1 | no | — | no syllable stresses in the record |
| real13 | k4_top_unstressed | 2 | no | — | no syllable stresses in the record |
| real13 | k5_even_rhythm | 1 | yes | outside the repo: real13/real13__k5_even_rhythm_s1.json |  |
| real13 | k5_even_rhythm | 2 | yes | outside the repo: real13/real13__k5_even_rhythm_s2.json |  |
| real13 | k6_random_pitch | 1 | yes | outside the repo: real13/real13__k6_random_pitch_s1.json |  |
| real13 | k6_random_pitch | 2 | yes | outside the repo: real13/real13__k6_random_pitch_s2.json |  |
| real13 | k7_title_returns | 1 | no | — | no words in the record |
| real13 | k7_title_returns | 2 | no | — | no words in the record |
| real13 | k8a_held_chord | 1 | no | — | no accompaniment parts in the record |
| real13 | k8a_held_chord | 2 | no | — | no accompaniment parts in the record |
| real13 | k8b_same_figure | 1 | no | — | no accompaniment parts in the record |
| real13 | k8b_same_figure | 2 | no | — | no accompaniment parts in the record |
| real13 | k9a_tonic | 1 | yes | outside the repo: real13/real13__k9a_tonic_s1.json | 4 bars set to the tonic chord; the parts still play the old harmony |
| real13 | k9a_tonic | 2 | yes | outside the repo: real13/real13__k9a_tonic_s2.json | 42 bars set to the tonic chord; the parts still play the old harmony |
| real13 | k9b_chords_shuf | 1 | yes | outside the repo: real13/real13__k9b_chords_shuf_s1.json | the parts still play the old harmony |
| real13 | k9b_chords_shuf | 2 | yes | outside the repo: real13/real13__k9b_chords_shuf_s2.json | the parts still play the old harmony |
| real13 | k10_keyword_passing | 1 | no | — | no words or stresses in the record |
| real13 | k10_keyword_passing | 2 | no | — | no words or stresses in the record |
| real13 | k11_refrain_under | 1 | no | — | fewer than two refrains |
| real13 | k11_refrain_under | 2 | no | — | fewer than two refrains |
| real13 | k12_line_flat | 1 | partly | outside the repo: real13/real13__k12_line_flat_s1.json | no section marked as refrain: Clip 3 (highest median) taken as the refrain; FALLBACK: no title line sung: the first refrain's first line used; 1 line(s) flattened to two pitches |
| real13 | k12_line_flat | 2 | yes | outside the repo: real13/real13__k12_line_flat_s2.json | no section marked as refrain: Clip 3 (highest median) taken as the refrain; 1 line(s) flattened to two pitches |
| real13 | k13_return_removed | 1 | no | — | no 8-bar return in the song (fix 181's finding for the engine's songs) |
| real13 | k13_return_removed | 2 | no | — | no 8-bar return in the song (fix 181's finding for the engine's songs) |
| real14 | k1_lines | 1 | yes | outside the repo: real14/real14__k1_lines_s1.json |  |
| real14 | k1_lines | 2 | yes | outside the repo: real14/real14__k1_lines_s2.json |  |
| real14 | k2_sections | 1 | yes | outside the repo: real14/real14__k2_sections_s1.json |  |
| real14 | k2_sections | 2 | yes | outside the repo: real14/real14__k2_sections_s2.json |  |
| real14 | k3_refrain_low | 1 | yes | outside the repo: real14/real14__k3_refrain_low_s1.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; median lift +7.0 semitones; 1 refrain(s) lowered 2 scale degrees |
| real14 | k3_refrain_low | 2 | yes | outside the repo: real14/real14__k3_refrain_low_s2.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; median lift +7.0 semitones; 1 refrain(s) lowered 4 scale degrees |
| real14 | k4_top_unstressed | 1 | no | — | no syllable stresses in the record |
| real14 | k4_top_unstressed | 2 | no | — | no syllable stresses in the record |
| real14 | k5_even_rhythm | 1 | yes | outside the repo: real14/real14__k5_even_rhythm_s1.json |  |
| real14 | k5_even_rhythm | 2 | yes | outside the repo: real14/real14__k5_even_rhythm_s2.json |  |
| real14 | k6_random_pitch | 1 | yes | outside the repo: real14/real14__k6_random_pitch_s1.json |  |
| real14 | k6_random_pitch | 2 | yes | outside the repo: real14/real14__k6_random_pitch_s2.json |  |
| real14 | k7_title_returns | 1 | no | — | no words in the record |
| real14 | k7_title_returns | 2 | no | — | no words in the record |
| real14 | k8a_held_chord | 1 | no | — | no accompaniment parts in the record |
| real14 | k8a_held_chord | 2 | no | — | no accompaniment parts in the record |
| real14 | k8b_same_figure | 1 | no | — | no accompaniment parts in the record |
| real14 | k8b_same_figure | 2 | no | — | no accompaniment parts in the record |
| real14 | k9a_tonic | 1 | yes | outside the repo: real14/real14__k9a_tonic_s1.json | 16 bars set to the tonic chord; the parts still play the old harmony |
| real14 | k9a_tonic | 2 | yes | outside the repo: real14/real14__k9a_tonic_s2.json | 32 bars set to the tonic chord; the parts still play the old harmony |
| real14 | k9b_chords_shuf | 1 | yes | outside the repo: real14/real14__k9b_chords_shuf_s1.json | the parts still play the old harmony |
| real14 | k9b_chords_shuf | 2 | yes | outside the repo: real14/real14__k9b_chords_shuf_s2.json | the parts still play the old harmony |
| real14 | k10_keyword_passing | 1 | no | — | no words or stresses in the record |
| real14 | k10_keyword_passing | 2 | no | — | no words or stresses in the record |
| real14 | k11_refrain_under | 1 | no | — | fewer than two refrains |
| real14 | k11_refrain_under | 2 | no | — | fewer than two refrains |
| real14 | k12_line_flat | 1 | partly | outside the repo: real14/real14__k12_line_flat_s1.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; FALLBACK: no title line sung: the first refrain's first line used; 1 line(s) flattened to two pitches |
| real14 | k12_line_flat | 2 | yes | outside the repo: real14/real14__k12_line_flat_s2.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; 1 line(s) flattened to two pitches |
| real14 | k13_return_removed | 1 | no | — | no 8-bar return in the song (fix 181's finding for the engine's songs) |
| real14 | k13_return_removed | 2 | no | — | no 8-bar return in the song (fix 181's finding for the engine's songs) |
| real15 | k1_lines | 1 | partly | outside the repo: real15/real15__k1_lines_s1.json | LEFT: Clip 1: no two different lines fit each other's slots; LEFT: Clip 4: no two different lines fit each other's slots |
| real15 | k1_lines | 2 | partly | outside the repo: real15/real15__k1_lines_s2.json | LEFT: Clip 1: no arrangement moves every line into a slot it fits; LEFT: Clip 4: no arrangement moves every line into a slot it fits |
| real15 | k2_sections | 1 | yes | outside the repo: real15/real15__k2_sections_s1.json |  |
| real15 | k2_sections | 2 | yes | outside the repo: real15/real15__k2_sections_s2.json |  |
| real15 | k3_refrain_low | 1 | yes | outside the repo: real15/real15__k3_refrain_low_s1.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; median lift +5.0 semitones; 1 refrain(s) lowered 1 scale degree |
| real15 | k3_refrain_low | 2 | yes | outside the repo: real15/real15__k3_refrain_low_s2.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; median lift +5.0 semitones; 1 refrain(s) lowered 3 scale degrees |
| real15 | k4_top_unstressed | 1 | no | — | no syllable stresses in the record |
| real15 | k4_top_unstressed | 2 | no | — | no syllable stresses in the record |
| real15 | k5_even_rhythm | 1 | yes | outside the repo: real15/real15__k5_even_rhythm_s1.json |  |
| real15 | k5_even_rhythm | 2 | yes | outside the repo: real15/real15__k5_even_rhythm_s2.json |  |
| real15 | k6_random_pitch | 1 | yes | outside the repo: real15/real15__k6_random_pitch_s1.json |  |
| real15 | k6_random_pitch | 2 | yes | outside the repo: real15/real15__k6_random_pitch_s2.json |  |
| real15 | k7_title_returns | 1 | no | — | no words in the record |
| real15 | k7_title_returns | 2 | no | — | no words in the record |
| real15 | k8a_held_chord | 1 | no | — | no accompaniment parts in the record |
| real15 | k8a_held_chord | 2 | no | — | no accompaniment parts in the record |
| real15 | k8b_same_figure | 1 | no | — | no accompaniment parts in the record |
| real15 | k8b_same_figure | 2 | no | — | no accompaniment parts in the record |
| real15 | k9a_tonic | 1 | yes | outside the repo: real15/real15__k9a_tonic_s1.json | 12 bars set to the tonic chord; the parts still play the old harmony |
| real15 | k9a_tonic | 2 | yes | outside the repo: real15/real15__k9a_tonic_s2.json | 28 bars set to the tonic chord; the parts still play the old harmony |
| real15 | k9b_chords_shuf | 1 | yes | outside the repo: real15/real15__k9b_chords_shuf_s1.json | the parts still play the old harmony |
| real15 | k9b_chords_shuf | 2 | yes | outside the repo: real15/real15__k9b_chords_shuf_s2.json | the parts still play the old harmony |
| real15 | k10_keyword_passing | 1 | no | — | no words or stresses in the record |
| real15 | k10_keyword_passing | 2 | no | — | no words or stresses in the record |
| real15 | k11_refrain_under | 1 | no | — | fewer than two refrains |
| real15 | k11_refrain_under | 2 | no | — | fewer than two refrains |
| real15 | k12_line_flat | 1 | partly | outside the repo: real15/real15__k12_line_flat_s1.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; FALLBACK: no title line sung: the first refrain's first line used; 1 line(s) flattened to two pitches |
| real15 | k12_line_flat | 2 | yes | outside the repo: real15/real15__k12_line_flat_s2.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; 1 line(s) flattened to two pitches |
| real15 | k13_return_removed | 1 | no | — | no 8-bar return in the song (fix 181's finding for the engine's songs) |
| real15 | k13_return_removed | 2 | no | — | no 8-bar return in the song (fix 181's finding for the engine's songs) |
| real16 | k1_lines | 1 | no | — | LEFT: Clip 2: no two different lines fit each other's slots |
| real16 | k1_lines | 2 | no | — | LEFT: Clip 2: no arrangement moves every line into a slot it fits |
| real16 | k2_sections | 1 | yes | outside the repo: real16/real16__k2_sections_s1.json |  |
| real16 | k2_sections | 2 | yes | outside the repo: real16/real16__k2_sections_s2.json |  |
| real16 | k3_refrain_low | 1 | partly | outside the repo: real16/real16__k3_refrain_low_s1.json | no section marked as refrain: Clip 3 (highest median) taken as the refrain; FALLBACK: the lift is 1 scale degree, so half of it cannot be made; every other refrain lowered by all of it; median lift +2.0 semitones; 1 refrain(s) lowered 1 scale degree |
| real16 | k3_refrain_low | 2 | yes | outside the repo: real16/real16__k3_refrain_low_s2.json | no section marked as refrain: Clip 3 (highest median) taken as the refrain; median lift +2.0 semitones; 1 refrain(s) lowered 1 scale degree |
| real16 | k4_top_unstressed | 1 | no | — | no syllable stresses in the record |
| real16 | k4_top_unstressed | 2 | no | — | no syllable stresses in the record |
| real16 | k5_even_rhythm | 1 | yes | outside the repo: real16/real16__k5_even_rhythm_s1.json |  |
| real16 | k5_even_rhythm | 2 | yes | outside the repo: real16/real16__k5_even_rhythm_s2.json |  |
| real16 | k6_random_pitch | 1 | yes | outside the repo: real16/real16__k6_random_pitch_s1.json |  |
| real16 | k6_random_pitch | 2 | yes | outside the repo: real16/real16__k6_random_pitch_s2.json |  |
| real16 | k7_title_returns | 1 | no | — | no words in the record |
| real16 | k7_title_returns | 2 | no | — | no words in the record |
| real16 | k8a_held_chord | 1 | no | — | no accompaniment parts in the record |
| real16 | k8a_held_chord | 2 | no | — | no accompaniment parts in the record |
| real16 | k8b_same_figure | 1 | no | — | no accompaniment parts in the record |
| real16 | k8b_same_figure | 2 | no | — | no accompaniment parts in the record |
| real16 | k9a_tonic | 1 | yes | outside the repo: real16/real16__k9a_tonic_s1.json | 16 bars set to the tonic chord; the parts still play the old harmony |
| real16 | k9a_tonic | 2 | yes | outside the repo: real16/real16__k9a_tonic_s2.json | 32 bars set to the tonic chord; the parts still play the old harmony |
| real16 | k9b_chords_shuf | 1 | yes | outside the repo: real16/real16__k9b_chords_shuf_s1.json | the parts still play the old harmony |
| real16 | k9b_chords_shuf | 2 | yes | outside the repo: real16/real16__k9b_chords_shuf_s2.json | the parts still play the old harmony |
| real16 | k10_keyword_passing | 1 | no | — | no words or stresses in the record |
| real16 | k10_keyword_passing | 2 | no | — | no words or stresses in the record |
| real16 | k11_refrain_under | 1 | no | — | fewer than two refrains |
| real16 | k11_refrain_under | 2 | no | — | fewer than two refrains |
| real16 | k12_line_flat | 1 | partly | outside the repo: real16/real16__k12_line_flat_s1.json | no section marked as refrain: Clip 3 (highest median) taken as the refrain; FALLBACK: no title line sung: the first refrain's first line used; 1 line(s) flattened to two pitches |
| real16 | k12_line_flat | 2 | yes | outside the repo: real16/real16__k12_line_flat_s2.json | no section marked as refrain: Clip 3 (highest median) taken as the refrain; 1 line(s) flattened to two pitches |
| real16 | k13_return_removed | 1 | no | — | no 8-bar return in the song (fix 181's finding for the engine's songs) |
| real16 | k13_return_removed | 2 | no | — | no 8-bar return in the song (fix 181's finding for the engine's songs) |
| real17 | k1_lines | 1 | no | — | LEFT: Clip 1: no two different lines fit each other's slots; LEFT: Clip 2: no two different lines fit each other's slots |
| real17 | k1_lines | 2 | no | — | LEFT: Clip 1: no arrangement moves every line into a slot it fits; LEFT: Clip 2: no arrangement moves every line into a slot it fits |
| real17 | k2_sections | 1 | yes | outside the repo: real17/real17__k2_sections_s1.json |  |
| real17 | k2_sections | 2 | yes | outside the repo: real17/real17__k2_sections_s2.json |  |
| real17 | k3_refrain_low | 1 | yes | outside the repo: real17/real17__k3_refrain_low_s1.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; median lift +7.0 semitones; 1 refrain(s) lowered 2 scale degrees |
| real17 | k3_refrain_low | 2 | yes | outside the repo: real17/real17__k3_refrain_low_s2.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; median lift +7.0 semitones; 1 refrain(s) lowered 4 scale degrees |
| real17 | k4_top_unstressed | 1 | no | — | no syllable stresses in the record |
| real17 | k4_top_unstressed | 2 | no | — | no syllable stresses in the record |
| real17 | k5_even_rhythm | 1 | yes | outside the repo: real17/real17__k5_even_rhythm_s1.json |  |
| real17 | k5_even_rhythm | 2 | yes | outside the repo: real17/real17__k5_even_rhythm_s2.json |  |
| real17 | k6_random_pitch | 1 | yes | outside the repo: real17/real17__k6_random_pitch_s1.json |  |
| real17 | k6_random_pitch | 2 | yes | outside the repo: real17/real17__k6_random_pitch_s2.json |  |
| real17 | k7_title_returns | 1 | no | — | no words in the record |
| real17 | k7_title_returns | 2 | no | — | no words in the record |
| real17 | k8a_held_chord | 1 | no | — | no accompaniment parts in the record |
| real17 | k8a_held_chord | 2 | no | — | no accompaniment parts in the record |
| real17 | k8b_same_figure | 1 | no | — | no accompaniment parts in the record |
| real17 | k8b_same_figure | 2 | no | — | no accompaniment parts in the record |
| real17 | k9a_tonic | 1 | yes | outside the repo: real17/real17__k9a_tonic_s1.json | 16 bars set to the tonic chord; the parts still play the old harmony |
| real17 | k9a_tonic | 2 | yes | outside the repo: real17/real17__k9a_tonic_s2.json | 35 bars set to the tonic chord; the parts still play the old harmony |
| real17 | k9b_chords_shuf | 1 | yes | outside the repo: real17/real17__k9b_chords_shuf_s1.json | the parts still play the old harmony |
| real17 | k9b_chords_shuf | 2 | yes | outside the repo: real17/real17__k9b_chords_shuf_s2.json | the parts still play the old harmony |
| real17 | k10_keyword_passing | 1 | no | — | no words or stresses in the record |
| real17 | k10_keyword_passing | 2 | no | — | no words or stresses in the record |
| real17 | k11_refrain_under | 1 | no | — | fewer than two refrains |
| real17 | k11_refrain_under | 2 | no | — | fewer than two refrains |
| real17 | k12_line_flat | 1 | partly | outside the repo: real17/real17__k12_line_flat_s1.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; FALLBACK: no title line sung: the first refrain's first line used; 1 line(s) flattened to two pitches |
| real17 | k12_line_flat | 2 | yes | outside the repo: real17/real17__k12_line_flat_s2.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; 1 line(s) flattened to two pitches |
| real17 | k13_return_removed | 1 | yes | outside the repo: real17/real17__k13_return_removed_s1.json | 1 8-bar return(s) found; 1 given a new contour; 0 left |
| real17 | k13_return_removed | 2 | yes | outside the repo: real17/real17__k13_return_removed_s2.json | 1 8-bar return(s) found; 1 given a new contour; 0 left |
| real18 | k1_lines | 1 | yes | outside the repo: real18/real18__k1_lines_s1.json |  |
| real18 | k1_lines | 2 | yes | outside the repo: real18/real18__k1_lines_s2.json |  |
| real18 | k2_sections | 1 | yes | outside the repo: real18/real18__k2_sections_s1.json |  |
| real18 | k2_sections | 2 | yes | outside the repo: real18/real18__k2_sections_s2.json |  |
| real18 | k3_refrain_low | 1 | yes | outside the repo: real18/real18__k3_refrain_low_s1.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; median lift +5.0 semitones; 1 refrain(s) lowered 1 scale degree |
| real18 | k3_refrain_low | 2 | yes | outside the repo: real18/real18__k3_refrain_low_s2.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; median lift +5.0 semitones; 1 refrain(s) lowered 3 scale degrees |
| real18 | k4_top_unstressed | 1 | no | — | no syllable stresses in the record |
| real18 | k4_top_unstressed | 2 | no | — | no syllable stresses in the record |
| real18 | k5_even_rhythm | 1 | yes | outside the repo: real18/real18__k5_even_rhythm_s1.json |  |
| real18 | k5_even_rhythm | 2 | yes | outside the repo: real18/real18__k5_even_rhythm_s2.json |  |
| real18 | k6_random_pitch | 1 | yes | outside the repo: real18/real18__k6_random_pitch_s1.json |  |
| real18 | k6_random_pitch | 2 | yes | outside the repo: real18/real18__k6_random_pitch_s2.json |  |
| real18 | k7_title_returns | 1 | no | — | no words in the record |
| real18 | k7_title_returns | 2 | no | — | no words in the record |
| real18 | k8a_held_chord | 1 | no | — | no accompaniment parts in the record |
| real18 | k8a_held_chord | 2 | no | — | no accompaniment parts in the record |
| real18 | k8b_same_figure | 1 | no | — | no accompaniment parts in the record |
| real18 | k8b_same_figure | 2 | no | — | no accompaniment parts in the record |
| real18 | k9a_tonic | 1 | yes | outside the repo: real18/real18__k9a_tonic_s1.json | 8 bars set to the tonic chord; the parts still play the old harmony |
| real18 | k9a_tonic | 2 | yes | outside the repo: real18/real18__k9a_tonic_s2.json | 16 bars set to the tonic chord; the parts still play the old harmony |
| real18 | k9b_chords_shuf | 1 | yes | outside the repo: real18/real18__k9b_chords_shuf_s1.json | the parts still play the old harmony |
| real18 | k9b_chords_shuf | 2 | yes | outside the repo: real18/real18__k9b_chords_shuf_s2.json | the parts still play the old harmony |
| real18 | k10_keyword_passing | 1 | no | — | no words or stresses in the record |
| real18 | k10_keyword_passing | 2 | no | — | no words or stresses in the record |
| real18 | k11_refrain_under | 1 | no | — | fewer than two refrains |
| real18 | k11_refrain_under | 2 | no | — | fewer than two refrains |
| real18 | k12_line_flat | 1 | partly | outside the repo: real18/real18__k12_line_flat_s1.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; FALLBACK: no title line sung: the first refrain's first line used; 1 line(s) flattened to two pitches |
| real18 | k12_line_flat | 2 | yes | outside the repo: real18/real18__k12_line_flat_s2.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; 1 line(s) flattened to two pitches |
| real18 | k13_return_removed | 1 | no | — | no 8-bar return in the song (fix 181's finding for the engine's songs) |
| real18 | k13_return_removed | 2 | no | — | no 8-bar return in the song (fix 181's finding for the engine's songs) |
| real19 | k1_lines | 1 | yes | outside the repo: real19/real19__k1_lines_s1.json |  |
| real19 | k1_lines | 2 | no | — | LEFT: Clip 1: no arrangement moves every line into a slot it fits; LEFT: Clip 4: no arrangement moves every line into a slot it fits |
| real19 | k2_sections | 1 | yes | outside the repo: real19/real19__k2_sections_s1.json |  |
| real19 | k2_sections | 2 | yes | outside the repo: real19/real19__k2_sections_s2.json |  |
| real19 | k3_refrain_low | 1 | yes | outside the repo: real19/real19__k3_refrain_low_s1.json | no section marked as refrain: Clip 4 (highest median) taken as the refrain; median lift +6.0 semitones; 1 refrain(s) lowered 2 scale degrees |
| real19 | k3_refrain_low | 2 | yes | outside the repo: real19/real19__k3_refrain_low_s2.json | no section marked as refrain: Clip 4 (highest median) taken as the refrain; median lift +6.0 semitones; 1 refrain(s) lowered 4 scale degrees |
| real19 | k4_top_unstressed | 1 | no | — | no syllable stresses in the record |
| real19 | k4_top_unstressed | 2 | no | — | no syllable stresses in the record |
| real19 | k5_even_rhythm | 1 | yes | outside the repo: real19/real19__k5_even_rhythm_s1.json |  |
| real19 | k5_even_rhythm | 2 | yes | outside the repo: real19/real19__k5_even_rhythm_s2.json |  |
| real19 | k6_random_pitch | 1 | yes | outside the repo: real19/real19__k6_random_pitch_s1.json |  |
| real19 | k6_random_pitch | 2 | yes | outside the repo: real19/real19__k6_random_pitch_s2.json |  |
| real19 | k7_title_returns | 1 | no | — | no words in the record |
| real19 | k7_title_returns | 2 | no | — | no words in the record |
| real19 | k8a_held_chord | 1 | no | — | no accompaniment parts in the record |
| real19 | k8a_held_chord | 2 | no | — | no accompaniment parts in the record |
| real19 | k8b_same_figure | 1 | no | — | no accompaniment parts in the record |
| real19 | k8b_same_figure | 2 | no | — | no accompaniment parts in the record |
| real19 | k9a_tonic | 1 | yes | outside the repo: real19/real19__k9a_tonic_s1.json | 21 bars set to the tonic chord; the parts still play the old harmony |
| real19 | k9a_tonic | 2 | yes | outside the repo: real19/real19__k9a_tonic_s2.json | 37 bars set to the tonic chord; the parts still play the old harmony |
| real19 | k9b_chords_shuf | 1 | yes | outside the repo: real19/real19__k9b_chords_shuf_s1.json | the parts still play the old harmony |
| real19 | k9b_chords_shuf | 2 | yes | outside the repo: real19/real19__k9b_chords_shuf_s2.json | the parts still play the old harmony |
| real19 | k10_keyword_passing | 1 | no | — | no words or stresses in the record |
| real19 | k10_keyword_passing | 2 | no | — | no words or stresses in the record |
| real19 | k11_refrain_under | 1 | no | — | fewer than two refrains |
| real19 | k11_refrain_under | 2 | no | — | fewer than two refrains |
| real19 | k12_line_flat | 1 | partly | outside the repo: real19/real19__k12_line_flat_s1.json | no section marked as refrain: Clip 4 (highest median) taken as the refrain; FALLBACK: no title line sung: the first refrain's first line used; 1 line(s) flattened to two pitches |
| real19 | k12_line_flat | 2 | yes | outside the repo: real19/real19__k12_line_flat_s2.json | no section marked as refrain: Clip 4 (highest median) taken as the refrain; 3 line(s) flattened to two pitches |
| real19 | k13_return_removed | 1 | no | — | no 8-bar return in the song (fix 181's finding for the engine's songs) |
| real19 | k13_return_removed | 2 | no | — | no 8-bar return in the song (fix 181's finding for the engine's songs) |
| real20 | k1_lines | 1 | yes | outside the repo: real20/real20__k1_lines_s1.json |  |
| real20 | k1_lines | 2 | no | — | LEFT: Clip 2: no arrangement moves every line into a slot it fits |
| real20 | k2_sections | 1 | yes | outside the repo: real20/real20__k2_sections_s1.json |  |
| real20 | k2_sections | 2 | yes | outside the repo: real20/real20__k2_sections_s2.json |  |
| real20 | k3_refrain_low | 1 | partly | outside the repo: real20/real20__k3_refrain_low_s1.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; FALLBACK: the lift is 1 scale degree, so half of it cannot be made; every other refrain lowered by all of it; median lift +2.0 semitones; 1 refrain(s) lowered 1 scale degree |
| real20 | k3_refrain_low | 2 | yes | outside the repo: real20/real20__k3_refrain_low_s2.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; median lift +2.0 semitones; 1 refrain(s) lowered 1 scale degree |
| real20 | k4_top_unstressed | 1 | no | — | no syllable stresses in the record |
| real20 | k4_top_unstressed | 2 | no | — | no syllable stresses in the record |
| real20 | k5_even_rhythm | 1 | yes | outside the repo: real20/real20__k5_even_rhythm_s1.json |  |
| real20 | k5_even_rhythm | 2 | yes | outside the repo: real20/real20__k5_even_rhythm_s2.json |  |
| real20 | k6_random_pitch | 1 | yes | outside the repo: real20/real20__k6_random_pitch_s1.json |  |
| real20 | k6_random_pitch | 2 | yes | outside the repo: real20/real20__k6_random_pitch_s2.json |  |
| real20 | k7_title_returns | 1 | no | — | no words in the record |
| real20 | k7_title_returns | 2 | no | — | no words in the record |
| real20 | k8a_held_chord | 1 | no | — | no accompaniment parts in the record |
| real20 | k8a_held_chord | 2 | no | — | no accompaniment parts in the record |
| real20 | k8b_same_figure | 1 | no | — | no accompaniment parts in the record |
| real20 | k8b_same_figure | 2 | no | — | no accompaniment parts in the record |
| real20 | k9a_tonic | 1 | yes | outside the repo: real20/real20__k9a_tonic_s1.json | 13 bars set to the tonic chord; the parts still play the old harmony |
| real20 | k9a_tonic | 2 | yes | outside the repo: real20/real20__k9a_tonic_s2.json | 31 bars set to the tonic chord; the parts still play the old harmony |
| real20 | k9b_chords_shuf | 1 | yes | outside the repo: real20/real20__k9b_chords_shuf_s1.json | the parts still play the old harmony |
| real20 | k9b_chords_shuf | 2 | yes | outside the repo: real20/real20__k9b_chords_shuf_s2.json | the parts still play the old harmony |
| real20 | k10_keyword_passing | 1 | no | — | no words or stresses in the record |
| real20 | k10_keyword_passing | 2 | no | — | no words or stresses in the record |
| real20 | k11_refrain_under | 1 | no | — | fewer than two refrains |
| real20 | k11_refrain_under | 2 | no | — | fewer than two refrains |
| real20 | k12_line_flat | 1 | partly | outside the repo: real20/real20__k12_line_flat_s1.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; FALLBACK: no title line sung: the first refrain's first line used; 1 line(s) flattened to two pitches |
| real20 | k12_line_flat | 2 | yes | outside the repo: real20/real20__k12_line_flat_s2.json | no section marked as refrain: Clip 2 (highest median) taken as the refrain; 3 line(s) flattened to two pitches |
| real20 | k13_return_removed | 1 | no | — | no 8-bar return in the song (fix 181's finding for the engine's songs) |
| real20 | k13_return_removed | 2 | no | — | no 8-bar return in the song (fix 181's finding for the engine's songs) |
