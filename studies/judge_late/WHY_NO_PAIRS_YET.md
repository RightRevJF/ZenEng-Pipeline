# Late is cheaper: no pair yet, and why (test songs, 15 Dec 19:2x)

`make_late_pairs.py` was written with FORMULAS section 12's requirements and my check's rhyme rule, committed, and run once. **It made no pair.** Diagnostic counts over 230 verse lines of six or more notes in the ten records:
- **The early site** (2nd note, stressed, on a beat, longer than an eighth) is possible on **31 lines**.
- **The late site** (2nd from last, the same conditions) is possible on **4 lines.**
- **Both on one line: 0.**

**Why the late site is rare:** in our lines the last note carries the last stress (the rhyme), and the note before it is almost always unstressed or off the beat. So a stressed syllable mirroring the 2nd note seldom exists. Songs 50, 52, 60 and 66 offer neither site.

**I do not change the author's requirement myself.** Two forms that would build, for the formulas window to choose (written before any new run):
1. **Mirror by stressed syllables, not by notes:** the line's 2nd stressed syllable against its 2nd-from-last stressed syllable (the last note, the re-set, left out). L5's cost counts the notes after the fault, so the pair still parts L5 from the product form. Positions would be printed so that the size L5 predicts can be computed for each pair.
2. **Positions near, not exact:** a stressed site among notes 2 to 3 against one among the last 3 to 2 (excluding the last). This would make **16 lines in 3 songs** (54, 58, 76). That is too few songs for a pilot.

Whichever is chosen, the rule is committed before the run, and one pair a song is used.

## Version 2 (20:5x): the chosen form, run once: still no pair
The formulas window chose form 1 (mirror by stressed syllables) with three added requirements. The rules were committed, and the run made **no pair.** Over 230 verse lines:
- **3 stressed syllables or more:** 215 lines.
- **Sites at least 3 notes apart:** 90 lines.
- **Both sites able to take the fault:** 1 line (song 58), which then fails the equal metric strength requirement.

**The block is the fault itself, not the form.** Rung 5's fault delays a stressed syllable by an eighth, so the syllable must be on a beat and longer than an eighth. In these records most stressed syllables are eighths: of 943 stressed verse syllables, 238 are on a beat and longer. Two such syllables seldom sit exactly at the 2nd and 2nd-from-last stressed places of one line.

**Choices for the formulas window and the maintainer (not mine to make):**
1. **The same fault at a sixteenth** (3 ticks). The same kind at half the size. Rung 5 must then be built at a sixteenth too, so the judge is shown to see it.
2. **A stress fault that keeps every length:** the stressed syllable and the note after it trade places in time (the stress lands where the weak syllable was). It works on any stressed syllable followed by a note in its line. Rung 5 is then built of this kind.
3. **Keep the fault, and wait for new songs' first records,** read under these rules unchanged.

Z's STRESS fault has the same requirement, which is part of why Z found four songs, not ten.

## 16 Dec 02:5x to 03:1x: P11 passed; versions 4 to 7; two clean pairs
- **P11 passed B2** at 02:23 (judging research). v4, the wide form with the swap, was run and made 8 pairs.
- **Checked note by note before any print, v4 to v6 each still broke a word:**
  - v4 swapped two syllables of one word (kit-chen);
  - v5 split a word when the site was its second syllable (a-CROSS);
  - v6 split one when the note after the site began a word (down + a-cross).
  - A printed score of those pairs would show a broken word, not a stress off the beat. Each version is kept apart (superseded_v4 to v6), never printed.
- **v7 says plainly what the swap needs:** the site and the note after it are each a whole one-note word. It made **2 clean pairs: songs 61 and 66.** In each, two notes trade places in time, and lengths, pitches and words are unchanged. Key: `KEY_LATE.json`.
- **A caveat on P11's pass:** P11's copies used the same swap without the word rule, so some of its swaps split words. STRESS_BEAT reads the stress flags, not the words, so its pass is sound for the stress floor. A judge reading P11-style copies could see broken words, which is why the judge's pairs use v7's rule.
- **Two pairs are a start.** The rest must come from new songs' first records under v7's rule unchanged.
