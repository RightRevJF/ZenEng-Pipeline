# JOB_B, made exact (rule 17a): kinds as peaks, and the counted unit without a threshold (research vectors, 24 Dec 17:45 ET)

## 1. Kinds are the peaks of the heard spread, not a split ratio
- **The split test failed on three heaps.** The split-at-the-mean test (R against one bell's 0.36) sees one heap or two. On song 2's lengths of ½, 1 and 2 it said "one kind".
- **The best k-way split, tried next, failed the other way** (against the Lloyd–Max shares of a bell). Notated lengths take only a few exact values, so any split into that many groups leaves nothing inside. Even page U's single heap came out as four kinds.
- **The exact form is the one Maye, Werker and Gerken tested: modes.**
  - Each heard value is blurred by the ear's resolution h, in octaves of length.
  - The kinds are the peaks of the blurred spread.
  - Run in `kinds_by_modes.py`, written to `kinds_by_modes.txt`:

| Set | h = 0.1 | h = 0.25 | h = 0.4 |
|---|---|---|---|
| Song 1 lengths | 2 | **2** (1, 2) | 1 |
| Song 2 lengths | 3 | **3** (½, 1, 2) | 2 |
| Page P lengths | 3 | **2** (½, 1½) | 2 |
| Page U lengths | 4 | **1** (1) | 1 |
| Song 1 spans | 2 | **2** (4, 8) | 1 |
| Song 2 spans | 3 | **1** (4.5) | 1 |

- **At h = 0.25 octave,** the idea page's P and U come out as two kinds and one, as the page said by hand, and song 2's three lengths are three kinds.
- **The count depends wholly on h.** h is the ear's blur for lengths, and **it is told:** a named value, not yet taken from the literature on how finely durations are told apart. It replaces the split test's threshold and the pull λ's role in deciding kinds. λ still says how far a value is drawn once its kind is known.

## 2. The counted unit, without the ΔP threshold
- **The new rule:** the span (held note to held note) is the counted unit when the spans form one kind by the same peaks test. Otherwise the held note is the unit.
- **The 0.5-beat threshold on ΔP is gone,** and ΔP is kept only as a description. The one constant left is h, shared with the kinds of length.
- **Song 1:** spans 4, 4, 8, 4, 4 form two kinds, so the unit is the held note (as before).
- **Song 2:** spans 4½, 8, 5½, 4 form one kind at h = 0.25, so **the unit is now the span.** By ΔP it was the held note. The change comes from the rule, not from a wish about the answer: an uneven run of spans with no gap among them reads as one kind of span.

## What this changes on ONE_PAGE
- **Lines 2 and 4** now rest on one test (peaks at blur h) instead of two thresholds.
- **"What it must still be told"** loses the ΔP threshold and gains h, the ear's blur for lengths.
- **Song 2's counted unit and kinds of length change;** song 1's numbers do not.
