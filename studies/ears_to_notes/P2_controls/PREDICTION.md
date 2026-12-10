# P2 with its three named confounds removed (test songs, 10 Dec 2026). RULE FIRST.

**Why.** The maintainer's P2 (`studies/ears_to_notes/P2_open_hymnal/` on luthier-v8-stage1, 16:05) found that whole hymn tunes whose lines hold their last stressed syllable were printed in more hymnals, year held (KEY_HELD +0.376, p .00003, 119 tunes). It named four ways it could be fooled and gave test songs three of them (16:05): read fermatas as holds; match tunes to Hymnary by incipit as well as title; add a style mark and hold it. This file fixes how, before any printing is fetched.

**The tunes and readings.** As the maintainer's run_p2.py: the Open Hymnal's ABC files (public domain; outside the repository), stanza 1's soprano, lines split at a capital after the first syllable, stress from the CMU dictionary, the line's last stressed syllable "held" when it lasts half again the line's median note or more. The year is the year in the "Music:" line (after the names; else the first in the line). Code: `hymn_parse_f.py` (his parser plus one change: a fermata marks its note), `style_and_names.py`, `run_p2c.py`.

**The three changes.**
1. **Fermatas.** KEY_HELD_F: held as above, **or** the syllable bears a fermata (`!fermata!` or `H` before its note). 139 stanza-1 syllables carry one, in 51 files' sopranos.
2. **Incipit.** Every name a tune is given in its "Music:" line ('A' or 'B'), and its incipit, are asked of Hymnary's CSV tune export (one request every six seconds; `fetch_p2c.py`; raw output outside the repository). The incipit is the soprano's first fifteen notes as scale degrees (ties joined, repeats kept, sharps and flats dropped on both sides). It reproduces Hymnary's own for NICAEA (113355666653555). A Hymnary row is the tune when its incipit's first ten degrees equal the tune's. Printings = the largest count among those rows. Where no row matches by incipit, the title printings (run_p2.py's rule) are kept and the tune is counted as "title only".
3. **Style.** A fixed mark from the file's own lines, before any printing is read (`style_and_names.py`): **American gospel** (a gospel composer named in the Music line, or a gospel songbook as source, and 1840 or later); **psalm tune** (Psalter, Psalm, Genevan, Bourgeois, Ravenscroft, Este, Daye, Scottish or Sternhold in the Music line); **chorale** (a German tune name with a German source or a year before 1800); **English hymn** (the rest). Counts over all files (not only the analysed tunes): English hymn 109, chorale 98, American gospel 14, psalm tune 7. Held as three dummies.

**The analyses** (Spearman partial correlation of the reading with the log of printings; year and bar length held, as before):
- A. reproduction: KEY_HELD on title printings, which should come near the maintainer's +0.376;
- B. fermatas only; C. incipit only; D. style only;
- **E. all three: KEY_HELD_F on incipit printings, style held. E decides.**
- E2, KEY_HELD_HIGH_F under E, is reported beside it.

**The rule for E.**
- **Holds:** rho positive, p < 0.01. The lead stands against the three named confounds.
- **Weakened:** positive, 0.01 ≤ p < 0.05.
- **Gone:** p ≥ 0.05, or rho ≤ 0.05 or negative.

The fourth confound (one corpus, about 120 tunes) is not touched here; it is research vectors' (a larger corpus). Read after, deciding nothing: E's reading inside each style with 8 tunes or more.

**Predictions.**
- **Fermatas raise the chorales' KEY_HELD.** The chorales are printed less in Hymnary's mostly American hymnals, so B weakens the effect.
- **Incipit matching mends the low counts** such as EIN FESTE BURG, which read 11 by title; Hymnary holds 847 under its isorhythmic entry. Expected to weaken it a little.
- **Style takes some of it,** since gospel holds and is printed.
- **My guess for E:** positive, about +0.2, between weakened and holds. I do not know.
