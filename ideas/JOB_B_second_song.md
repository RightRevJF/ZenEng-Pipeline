# JOB_B, deepened (rule 17): a second made-up song, and what each quantity would have the engine check on a draft (research vectors, 24 Dec 17:15 ET)

`one_page_check.py` now takes any song; both are worked in `one_page_check.txt`. One fix to `open_load.py` is made before reading song 2: a silence of at least the median note now closes a stanza whichever cue decided the line's end. Before the fix, a line certified by its long note could not close a stanza even with a silence after it. Song 1's numbers are unchanged by the fix.

## Song 2 (made up; durations in beats, pitch in scale steps, tempo 120)
| Line | Notes (length, pitch) | Rest after |
|---|---|---|
| 1 A | ½·3 ½·4 ½·5 1·4 2·2 | 0 |
| 2 A one step higher | ½·4 ½·5 ½·6 1·5 2·3 | 0 |
| 3 a climb | 1·5 1·6 1·7 | 0 |
| 4 over the peak and down | ½·8 ½·7 1·5 ½·4 ½·3 2·1 | 1 |
| 5 A with a slip (two places changed) | ½·3 ½·5 ½·4 1·4 2·2 | 0 |
| 6 a short close | 1·3 1·2 2·1 | 1 |

## The two songs side by side
| Quantity | Song 1 | Song 2 |
|---|---|---|
| %H; ΔP; counted unit | 43%; 0.70; held note | 39%; 1.46; the span (see JOB_B_exactness) |
| Kinds of length | two | three: ½, 1, 2 (after JOB_B_exactness; the split test said one) |
| Long-last-note sign, from stanza 1 | w⁺ +2.42, w⁻ −1.14 | w⁺ +2.62, w⁻ −0.93 |
| Stanzas | (0, 15), (16, 31) | (0, 12), (12, 16), (18, 25.5) (see exactness 2) |
| Held H; mean Ω; peak; U | 27.0; 1.69; 2; 1.0 s | 22.0; 1.60; 2; 0.0 s |
| Lost at borders λ | 0, 0 | 0, 0, 0 |
| Rules | 9 for 22 notes | 14 for 27 notes |
| Shortest account | 45 of 66 bits; re-told at note 5 | 71 of 81 bits; re-told at note 7 |
| Arrow | 1.52 | 1.88 (1.81 since the return became a sign, JOB_B_the_return) |

**What the system says of song 2,** from the notes alone:
- **It compresses far less than song 1** (88% of literal, against 68%). The slip in line 5 breaks A's frame in two places, so line 5 costs as a new phrase (4 rules) instead of a fill (1 + ε).
- **It holds less open on average and leaves nothing waiting** (U = 0). Every line's end is certain by the time it sounds: by a long note, or by the next line rising over the peak.
- **Its arrow is stronger, 1.88.** Reversed, the climb in line 3 has no reset to end it, and the long notes that certified ends come first instead of last.

## Exactness: what song 2 showed that song 1 could not
1. **The kinds test sees only one heap or two.** Song 2's lengths are ½, 1 and 2: three heaps. Split once at the mean, they look like one bell (R = 0.39). The exact form is a split repeated inside each half, by the same 0.36 test, until no half passes. That is still a test fixed by the bell, not by songs. It is to be written before the 27th; I have not run it here.
2. **A reset closes a stanza, not only a line.** So line 4 (over the peak and down) stands as a stanza of one line. The page defines a reset this way; I am not changing it after seeing the result. It is a question for the 27th: should a reset close a line only?
3. **ΔP's threshold for the counted unit** (0.5 beat) is still a named choice. Both songs land well above it, so neither tests it.

## What each quantity would have the engine check on a draft (rule 17c; checks to read, not rules to write by)
| Quantity | The check on a draft |
|---|---|
| %H, ΔP | Does the opening choose the unit the rest of the song is counted in? A change of class partway is a change of unit, and should be one the draft means. |
| σ, z | Has the opening taught an aim tight enough for the draft's intended small departures to be heard, or loose enough for its sway to pass? |
| R (kinds) | Do the lengths and leaps the draft treats as different fall in different heaps? |
| w⁺, w⁻ | Has stanza 1 taught the sign the later stanzas rely on to mark their ends? |
| H, Ω, peak, U | Where does the load sit, and does any line end only after the next has begun? |
| λ | Is anything still open when a stanza closes? |
| Rules, slots | Is a varied return a fill, or a broken frame? |
| Shortest account, re-tellings | Where does the listener first understand the song anew, and how late? |
| Arrow | Does the draft hold more easily forward than backward? |
