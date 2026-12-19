# Statement B's exam, step 1: what the songs carry, the rules that fill each gap, and the pairs (rule, committed before any song is converted)

*Judging research, 19 Dec 2026, the 10:17 ET pass. Under coord/RULING_statement_B.md (the writer, 08:43: "Yes, you may do the comparison the way you want"). This step reads no measure: the exam's module is not imported, nothing is scored. It converts songs into the module's record form, asks formulas' `told()` what each record fails to tell, and joins the outcome only to which songs can stand in a pair. The full rule file (PREDICTION.md) is written after this count and before any measure is read.*

**The one module:** `reports/formulas/code/equations_join_nobar.py` on branch `formulas` at `be156c004fc83343a284dfac14141b006fc676a5`, every switch off, nothing sent with it. Record form and silent defaults: `reports/formulas/MODULE_FOR_THE_EXAM.md` and `code/exam_check.py` on `formulas` at `63c9573c4c60115e0647c06c124c041624417baf`.

## 1. Which corpus can be examined at all

The ruling names three forms: same album, same artist, same artist and year. What the two corpora we hold carry decides which can be run.

- **Lakh (LPD-5 cleansed, the 5,901 within-artist songs of the bench count): it cannot be examined.** From run07/DATA.md: it has no separate tune (the melody is mixed into five instrument tracks), no key and no mode, no chord labels, no sections, no lines, and only a bar's start at step 0 (bars assumed 4/4). Of the eight things the module must be told it carries the tempo and nothing else for certain. **The set could not be examined on sections or chords**, in the ruling's words, and not on a tune either. No rule can fill a tune, a key, chords and sections at once without the filling being the reading. Its counts (21 same-album pairs; up to 1,048 same-artist; 211 same artist and year) stay as reported on 17 Dec and are not used.
- **Hooktheory (Sheet Sage's Hooktheory.json.gz, sha256 917b7cd5…e0c; run 04's 9,588 within-artist songs by 1,741 artists, run05/experiments/common.py rows): it carries a tune, chords with roots, a key and mode with any change, the bar's length, and each annotated part's place in its recording (so a tempo).** It carries no album and no release year for a song never covered (Discogs-VI gives `first_year` only for the covered). So **same album and same artist and year cannot be formed on it; same artist can.** That is the form this exam can run, and the only one.
- **What Hooktheory does not carry, said before anything is read:** the whole song. A TheoryTab annotates parts (an intro, a verse, a chorus), each usually once, and gives no part names. So the module is told each song's **distinct annotated parts, once each, in the order they sit in the recording**, not the song's form (which part returns, and how often). Many songs have one annotated part only.

## 2. The rules that fill each gap (fixed now, before any song is converted; code `exam_record.py`)

The eight things, and what is done for each:
1. **Sections:** each annotated part (clip) is a section; parts are ordered by their start time in the recording (the clip's alignment), Hooktheory's order where no alignment exists. Section kind is "part" (the module does not read it).
2. **Key and mode:** the song's key and mode are its first section's. A scale is read by its third: a major third is "major", a minor third "minor" (dorian, phrygian, harmonic minor read as minor; lydian, mixolydian as major). The count says how many songs hold any scale that is not plain major or natural minor.
3. **A key for any section that changes key:** a part whose key changes inside it is cut into sections at each change.
4. A section whose home note differs from the song's carries its own `key`.
5. **Lines:** Hooktheory has none. A line ends at a rest of a beat or more (J4's rule, `hooktheory_to_record.py`, unchanged). A line runs from its first note to the next line's first note, so its closing rest is its own; the section's first line starts at the section's start, its last ends at the section's end. Overlapping notes are cut at the next onset. Pitch = 60 + 12 × octave + pitch class, as transcribed.
6. **A chord root under every moment:** each chord's root as a degree of the section's scale (major or natural minor, the scale the module reads); a root off that scale takes the degree at or below it, as the module reads notes. Where no chord is annotated the record says None (the module will read home there; `told()` measures how much).
7. **The bar's length:** Hooktheory's beats per bar.
8. **Tempo:** beats a minute from the clip's alignment to its recording (median beat length of the refined alignment, else the user's two-point alignment); the song's tempo is the median over its parts.

## 3. What makes a song unexaminable (not scored, not filled in)
1. One annotated part only (formulas' offered line: the no-sections reading, which test songs found false).
2. No chord under more than a tenth of the sounding time, by `told()` (formulas' offered line).
3. More than one bar length anywhere in the song.
4. The mode, by its third, changes between sections (the module takes one mode for the song).
5. A part with no tune.
6. No tempo (no alignment to the recording).

## 4. The outcome and the pairs (joined to membership only)
1. Outcome: run 05's rule, unchanged (`load_outcomes`): covered = in a Discogs-VI clique holding a performer set sharing no name with the artist's own sets; the number of such sets (nf) is kept; never = not in Discogs-VI at all (this includes failed matches); own re-recordings only and dropped cliques stand on neither side.
2. Pairs: within one artist, one covered and one never song, **both examinable**; songs in md5(vid|"B1") order, artists in md5(artist|"B1") order; disjoint. Counted four ways: covered with nf ≥ 3 (wide gap, test songs' condition 1) or nf ≥ 1; at most one pair an artist, or all disjoint pairs.
3. The pair lists go outside the repository; the count file carries their sha256, so the batches the rule file names can be checked later.

## 5. Also counted, for the rule file
1. How many songs carry each of the eight things as Hooktheory gives them, before any rule fills a gap.
2. **Flag (test songs' condition 2):** a pair is flagged if either song is named in the repository's tracked markdown on main or luthier-v8-stage1 (its title words, joined by spaces or hyphens, within 300 characters of its artist's name), or is one of J4's 20 real songs. This is the only record held of which songs a window could name; it misses songs a window knows without having written them down.
3. The year: how many pairs' covered members have a first-release year. The never member has none. So **test songs' year condition cannot be met on this set**; said here before the count.

## What this step cannot say
Every one of the 9,588 songs has been joined to the cover outcome before (runs 04 to 18): they are seen songs. "Unseen" in THE PROBLEM's strict sense is not met; a formula fixed before today has not seen them, and the windows have seen aggregates over them.

Code: `exam_record.py` (the converter) and `count_b.py` (the count), committed with this file before either runs. Run once.

Credit: Hooktheory TheoryTab annotations via Sheet Sage (Donahue, Thickstun & Liang 2022), CC BY-NC-SA 3.0; Discogs-VI 20240701 (Araz, Serra & Bogdanov 2024), CC BY-SA 4.0; Lakh/LPD (CC BY 4.0).
