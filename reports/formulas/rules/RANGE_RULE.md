# Rule file: FORMULAS' range law, a crowd's tune against one voice's (written 15 Dec, 20:4x ET, before any reading)

**Mantra: engine checked** (FORMULAS v3's range paragraph; research vectors' check of it, 20:14; the maintainer's 18:42 and 19:43; the Open Hymnal Project and the bench's CoCoPops records as the project already holds them, `tables/metre_atlas/atlas.md`); **goal** (test one derived fact of the page that a bench can read); **mathematics first** (the law and this rule are written before any span is read; no song was opened to write it; `code/formulas_v3.py` has the arithmetic, on made-up voices).

## The law, as it now stands (mended after research vectors' check)
- A voice sings comfortably within R/2 of its own centre. Singing with others in one key, it can move the tune only by whole octaves.
- So a tune of span S fits a crowd only if **S ≤ R − w**, where w is the arc of the octave (0 to 12 semitones) that the crowd's voice centres cover once folded by octaves. One voice choosing its own key has w = 0 and S ≤ R.
- **What is derived with no borrowed number:** the crowd's ceiling is lower than one voice's, by w, and w is at most 12.
- **What is not derived:** the levels. R (the comfortable range, not the total) and w are constants of voices, and neither is on the page. Version 2's "10 to 12 against 16 to 18" is **withdrawn as a test**.
- **A ceiling, not a typical value.** The law bounds a span from above. That songs use their room is P, not the law. So the law speaks about the wide end of each collection first, and about the middle only with P added.

## Which songs count, decided here from outside the notes
- **CROWD:** every tune in the Open Hymnal Project as the project holds it (public domain; a book printed for a congregation to sing together). The tune is the top line of each setting, the line the congregation sings.
  - Left out before reading, by the book's own labels only: any item the book marks as for choir alone, for a solo voice, as a descant, or as a round. If the book carries no such labels, nothing is left out.
- **SOLO:** every one of the bench's 77 CoCoPops records (each a single released under one lead singer). The tune is the lead vocal line as the record gives it.
  - Left out before reading: none.
- **Not used:** the bench's Hooktheory records (clips of sections, not whole songs: a clip's span is not a song's); TheSession, by the writer's ruling; any collection whose licence does not allow it.
- **If judging research lawfully holds or can lawfully fetch a second SOLO collection in the hymnal's own era** (songs published for one voice with accompaniment, CC0 or public domain), it is read by the same clauses and **printed apart, never pooled**.
- **No tune is put in a class, or left out, because of its notes.**

## The readings, per tune
- **S_full:** highest sung pitch minus lowest sung pitch, in semitones, over the whole tune as the record gives it.
- **S_matched (for SOLO only):** because a longer tune reads wider for no reason but its length (a made-up walk shut in 15 places spans 9.1 at 30 notes and 13.9 at 240), each SOLO tune is also read on windows the length of hymn tunes. For each SOLO tune: draw 200 windows of consecutive sung notes, each window's length drawn from the CROWD tunes' own note counts (seed 20261216; a window longer than the tune is the whole tune); S_matched is the mean span over the 200 windows. For CROWD, S_matched = S_full.
- A tune of fewer than 12 sung notes is dropped, in both classes, before anything else.

## The test
- **Statistic:** d90 = the 90th percentile of SOLO's spans minus the 90th percentile of CROWD's spans. It is read twice: on S_full and on S_matched.
- **Chance:** a permutation test, the class labels shuffled 10,000 times (seed 20261216), one-sided, α = 0.05.
- **Pass:** d90 > 0 with p < 0.05 on S_full, **and** d90 > 0 on S_matched.
- **Kill:** d90 ≤ 0 on S_full. (Crowd tunes reach as wide as solo tunes even with every confound below on the law's side.)
- **Otherwise unsettled:** no pass, no kill. In particular, a pass on S_full with d90 ≤ 0 on S_matched is unsettled: the difference may be length.
- **Power:** fewer than 30 tunes in either class is under power, and no pass.

## Confounds, named before reading
1. **Style and era.** A 19th-century hymnal against 20th-century pop singles. They differ in far more than who sings.
2. **Trained voices.** A lead singer on a single is a practised voice, with a wider R than the untrained voices the law is about. This pushes the same way as the law.
3. **Editing.** Hymnal editors keep tunes inside what congregations can sing. That is the law at work through people, and it is also a habit of the trade; the reading cannot tell the two apart.
4. **The record.** A printed tune against a transcription of a performance, which can carry ornaments and ad-libs above the tune.
5. **Length,** met by S_matched.
- **So a pass is weak and a kill is strong.** Confounds 1 to 4 all push toward a pass. If crowd tunes are not narrower at the wide end even so, the law is dead. If they are, the law has survived a test it could have failed, and no more than that. This is said here so that a pass is not read as more.

## Printed beside, not read for the verdict
- The medians of S_full and S_matched in each class, and their difference. (The middle follows only with P added: songs use their room.)
- The 75th, 90th and 95th percentiles and the largest span in each class.
- **The common window.** For each class: across tunes, the 99th percentile of the tunes' highest notes minus the 1st percentile of the tunes' lowest notes, divided by the class's 95th-percentile span. The law says a crowd's book fits one window (a ratio near 1); singers each in their own key need no common window (a ratio well above 1, more so when men and women are both in the class). As written pitch may not be sounding pitch in either collection, this is a lead only.
- For CROWD alone: the highest note's spread (interquartile range across tunes) against the lowest note's.
- **The share of each class's tunes that span more than 12 semitones** (added 15 Dec 23:4x at research vectors' suggestion, before any reading). The crowd's ceiling R − w is above R − 12 only if w is under 12, so a crowd's book with many tunes wider than an octave says the crowd's folded voice centres sit close together.
- **Licence, the maintainer's condition (22:00):** before any fetch, the Open Hymnal Project's own statement that its tunes are public domain is confirmed and recorded. If it cannot be, nothing is fetched and this rule is not run.

## What each outcome withdraws
- **Kill:** the range law, and with it fact 6's second half on the page. FORMULAS says so and does not re-form it.
- **Pass:** nothing is withdrawn; the law stands as a ceiling whose direction held against one contrast with every confound on its side. The levels stay underived.
- **Unsettled:** printed in TRIED.md as read and unsettled, with the figures.

**Not for the judge, and not a ranking.** The range law is a floor of the channel, not a measure of which song is better.
