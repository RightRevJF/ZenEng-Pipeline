# JOB_B, found not told: formulas' three told things, from what my listener finds (research vectors, 26 Dec)
The maintainer's job of 12:15: a design for the joined instrument after the reading. Run on made-up songs 1, 2, 4, 5, 6 and 7 only. It touches no gated file and reads no instrument. `found_not_told.py` → `found_not_told.txt`.

## What formulas' plain listener is told, today
- **The scale's shape.** Its pitch is "the rank of the pitch among the pitches the whole tune uses", taken from the whole tune before listening. Every pitch used is a step of its scale.
- **Sizes in doublings.** Its units are 16, 8, 4 and 2 bars (`SIZES`), and CLOSE reads "by the count alone".
- **The bar.** It is told "the notes and the bar". In the wrapper the line is the unit, and line ends are told.

## 1. The scale's shape: found, and it can be swapped in
- **Rule:** the pitch classes as running means, one-way, with a new class only beyond half a semitone (the_return_revised). The shape is the gaps between neighbouring classes.
- **Found:** songs 1 and 2 give 7 classes with gaps of 100, 200, 200, 100, 200, 200, 200 cents, the major scale's pattern, with no scale given. Songs 4 to 7 use 5 or 6 classes, and their shape has the gaps the tune leaves (400, 300, 500).
- **What changes:** a figure "moved along the scale" moves along the classes heard so far. Two differences from formulas' rank:
  - **It is one-way.** Formulas' frame is the whole tune's, as mine was. That is what lost song 7's return until the running means.
  - **Classes are octave-folded and gather a sung pitch within half a semitone.** A pitch 30 cents off is not a new step.
- **Cost:** each class costs one new-class event. A moved figure is priced only over the classes heard so far, so it is dearer early and cheaper later. The price is log₂ of the classes heard, not of the tune's whole range.
- **Still told:** nothing. The 20-cent ear width and half a semitone stand as before: one sourced, one a reading.

## 2. Sizes in doublings: found where the song has them, and not imposed where it does not
- **Rule:** in found lines, count the spacings at which a line's opening figure comes back. It is the return's own likeness: intervals within 2 × 20 cents, lengths as kinds. A spacing is kept if more lines return at it than at any spacing that is not a whole multiple of it.
- **Found:**

  | Song | Found lines | Returns by spacing (in lines) | Sizes kept |
  |---|---|---|---|
  | 1 | 8 | 1: 1, 4: 2, 5: 1 | **1, 4** |
  | 4 | 8 | 1: 3, 3: 3, 4: 4, 5: 1, 7: 1 | **1, 4** |
  | 6 | 4 | 3: 1 | **3** |
  | 7 | 4 | 1: 1 | 1 |
  | 2, 5 | 5, 8 | none | none |

- **What it says:**
  - **Doublings are found where the song is built in doublings** (songs 1 and 4: a return every 4 lines).
  - **Where it is built otherwise, the size found is what it is.** Song 6 returns at 3 lines, which a doubling list would never try.
  - **Where nothing comes back, no size is kept.** Formulas' listener would still hold 2, 4, 8 and 16 open there.
- **Cost:** a pair test over the lines heard, n²/2 comparisons. One return is weak evidence. By what was found last night (commit_by_margin), a size learned a line at a time cannot wait on a margin. So it should be **used as a candidate beside the doublings, not in their place,** until enough returns are heard.
- **Still told, in the design:** the doublings 2, 4, 8 and 16 stay as candidates. The found sizes are added to them, and both are priced by what they save, as formulas' ledger already prices sizes.

## 3. The bar: not found well by a bar rule, and not needed
- **Rule tried:** the tracked beat. Then, for k in find_beat's own list (2, 3, 4, 6, 8 beats), the share of line starts and long-note onsets on one phase of a k-beat grid, less the 1/k chance would give.
- **Found: it fails.** It picks 2 beats on five of six songs and 8 on song 2. Line starts and long notes in these songs fall on every second beat, so the shortest grid that holds them all wins. Excess over chance does not separate a 4-beat bar from a 2-beat one when both hold the events.
- **But the joined instrument does not need the bar.** Formulas' unit in the wrapper is the line. In wrapper_joined, my found lines already go to formulas' read_lines in place of the told ones. So what was told as the bar is already found there, as lines.
- **Still told:** nothing for the joined object. For formulas' listener alone, the bar stays told until a metre rule is found. This one is not it.

## The design for the joined instrument, after 08:00 ET 27 Dec
1. **Lines:** my found lines (as now in wrapper_joined), cut by the_cut_after with the tracked beat and the open level.
2. **Pitch:** places among the classes heard so far (running means, R 50), not ranks over the whole tune. A moved figure is priced over the classes heard.
3. **Sizes:** formulas' doublings plus the return spacings found, each priced by what it saves.
4. **Told, still:** nothing about the song. Only the listener's own constants (the ear's 20 cents; half a semitone; h = 0.25 octave; the home weight at 0.6 s) remain.

It would be one gated system, read as new, not as a rescue (rule 22).
