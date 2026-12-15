# Checking FELT_LIFT (PR06), the print the engine shows beside every build (test songs, 15 Dec 2026)

**Mantra: engine checked** (PR06's page on research-vectors; `studies/information/PR06/fl.py` and `lib/luthier/build_checks.py`'s `felt_lift` on luthier-v8-stage1 at 5e1465e2; v55's Table IA, where FELT_LIFT is "a print, not a floor"); **goal** (a check the engine prints is held to the standard the new derivations met); **mathematics first** (made-up sections only: `felt_lift_check.py`, which repeats fl.felt's arithmetic line for line on plain note lists; output beside it). No song read. Under the maintainer's 07:05 queue, item 3.

| step (PR06's page) | holds? | why |
|---|---|---|
| the principle (Helson's adaptation level; Huron's contrastive valence) | **holds as a premise** | Listener sources, as the page says; they read magnitudes against context, not melodies in particular. |
| h(S), the section's height | **holds as defined** | Median of its stressed sung notes. |
| AL(S), the level the song has set | **holds as defined; not the same statistic as h** | A duration-weighted mean of **all** earlier sung notes, stressed or not. |
| FL(S) = h(S) − AL(S) | **does not read lift** | See A. |
| laws 1 and 2 (arrival; no let-down) | **follow only if FL reads lift** | A decides them. |
| τ and δ | **stated, not read, as the page says** | Two values each; both reported. |
| transposition | **holds** | h and AL move together. |

## A. h and AL are different statistics, so a refrain that repeats the verse reads as lifted, or lowered
h takes the **median of the stressed notes**; AL takes the **mean of all notes**, stressed and unstressed. Where a song stresses its high notes (as sung lines often do), h sits above the mean of the same notes. So FL reads the gap between a section's stressed notes and its own average, not only its height against what came before.

Made-up figure (C E D G, eight bars of eighths), a verse and then a refrain:

| case | h(refrain) | AL | FL |
|---|---|---|---|
| the refrain is the verse again, note for note, stress on the high notes | 67 | 63.3 | **+3.7** (law 1 met: an "arrival" with no change) |
| the same, stress on the low notes | 60 | 63.3 | **−3.3** (law 1 failed by the same repetition) |
| the same pitches, only the stresses moved up | 67 | 63.3 | **+3.7** |
| a refrain a whole tone **above** the verse, stress on its low notes | 62 | 63.3 | **−1.3** (a real lift read as a fall) |

So FL ranks a word-stress pattern above a transposition. Law 1 is met by repetition when stress falls high, and broken by a real lift when stress falls low. At build, the print's numbers carry this gap whenever a song's stress sits consistently high or low in its lines.

**Mend (for research vectors, PR06's author, or the maintainer while that window is silent):** take h and AL on the same notes and the same statistic. Either both over stressed notes (AL as the weighted mean of earlier stressed notes), or both over all sung notes, duration-weighted. Then show, on made-up sections, that a note-for-note repeat reads FL ≤ 0 whatever its stresses (it should read at or below 0, since the level has risen to it), and that a transposition up by k reads close to +k on its first arrival.

## Two notes (no mend asked)
- **Silence does not lower the level.** AL is a weighted mean, so a long instrumental break before a refrain rescales every weight alike and leaves AL unchanged. A listener's adaptation level after a long gap may not be the same. This is stated on no page.
- **A song that opens on its refrain** gives that refrain no AL, so laws 1 and 2 have no reading there; the print shows nothing, rightly.

## Verdict
- **The premise and the definitions hold; FL as coded does not read lift (A).** It mixes the section's height with the gap between its stressed notes and its average.
- **The print stays a print (as Table IA already says), but its numbers should not be read as lift until A is mended.** Past readings (song 69 and 72's last-chorus readings of +1.6 and +2.1, v56's table) carry the gap too, by an unknown amount per song.
- **Back to PR06's author: mend A.** PR06b's derivation, which builds on FL, inherits A.
