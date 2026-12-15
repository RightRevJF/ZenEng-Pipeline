# Checking I6 as narrowed: "The tune marks its own lines" (judging research, 15 Dec 2026, 02:17 pass)

**Mantra: engine checked** (I6's page, `i6_align.py`, `i6_selfcheck_probe.py` and the I6 rows of `FALSIFYING_PAIRS.md` on main at dc96f0be; selftest 5 of 5 and the probe's figures reproduce); **goal** (a derivation is judged first on whether its steps hold); **mathematics first** (made-up songs only: `i6_check.py`, output in `i6_check_output.txt`). No song, no P1 record and no rated record was read.

The made-up songs: 16 lines of 8 stepwise diatonic notes, form ABAC ABAC twice (as the page's own probe), 100 draws; "moved" means a change of 0.005 or more, the page's tie line.

| step | holds? | why |
|---|---|---|
| 1. the listener's statistics (TP over degrees, whole song) | **holds** | As coded. Rests and lengths are left out by design (E). |
| 2. the listener cuts where surprisal is high | **holds within axiom 1** | With degrees as the only cue. B shows what that costs. |
| 3. writer and tune agree when line starts are the high-surprisal transitions | **holds** | Definition. |
| 4. ALIGN, the AUC of seam against inside surprisal | **holds, and reads its seams** | At a changed line start, ALIGN moves the same way as that seam's own surprisal in 1,762 of 2,039 changes (0.86). |
| 5. the law, as narrowed to two settings of one song | **follows at the seams; falsifier 1 is wider than the law** | Below: A, C. |
| 6. invariance to key and tempo | **holds** | Transposed with its key: unchanged (selftest 3). |

## A. Falsifier 1 reads pairs the narrowed law does not speak to
- The narrowed law (self-check, 21:26) is about pairs where "one side's notes move a line start or end". Falsifier 1 still takes "the pairs whose two sides differ in ALIGN (any note change moves the song's statistics)".
- **One note moved one step, at one occurrence:** ALIGN moves in 0.79 of changes at a line's first note, 0.81 at its last note, **and 0.80 inside a line**, where no seam is touched. Mean size 0.025, 0.024 and **0.016**.
- So inside-line changes move ALIGN two-thirds as much as seam changes, through the song-wide recount of TP. Inside-line changes are most of a song's notes (15,916 of 21,188 here), so at P1 most qualifying pairs would be pairs the law does not claim.
- Changed in every occurrence of a repeated line (a choice in the line's design): 0.89 move at the seam notes, 0.85 inside; mean 0.060 against 0.036.
- **Mend:** falsifier 1 takes only pairs whose changed notes include a line's first or last note; pairs changed only inside lines are reported apart and judge nothing.

## B. A fixed seam formula reads as cutting across the lines
- Every line ends on the tonic. The next line starts either always on the 5th (a fixed formula) or on a free degree; interiors the same.
- **Fixed formula: mean ALIGN 0.359. Free starts: 0.686.** The fixed one reads lower in 0.91 of 200 draws, and below 0.5, which the page reads as "cutting across the lines".
- This follows from the axioms (degrees only; the seam's own transitions count in the TP), so it is not a step fault. But the page says only "one figure throughout" reads 0.5. **Mend (wording):** say that a song whose lines always join the same way reads below 0.5. At P1, a choice that makes a line start like the song's other lines reads as worse.

## C. An extra syllable sung on a repeated pitch reads as unmarking the lines
- One note split in two at the same pitch, inside a line (a word choice; nothing at a seam): **ALIGN falls in 0.56 of 9,600 cases and rises in 0.05;** mean −0.005.
- The new repeat is a rare inside transition, so it is surprising and lowers the AUC.
- **Mend (as for I4):** P1 pairs whose sides differ in syllable count are reported apart.

## D. Can a P1-sized change move ALIGN at all?
- **Yes.** About four in five one-note changes clear the tie line, so the page's fear that "most P1 differences will be small" is not borne out on these songs. The largest single-note change is 0.16.

## E. What it cannot see
- A breath before the next line, or a held last note, changes nothing: every line's last note held four times as long reads **d = +0.000.**
- The commonest ways a writer marks a line end (rest and length) are ties for I6. The page states degrees only; P1 pairs of that kind give no reading.

## Verdict on I6's steps
- **Steps 1, 3, 4 and 6 hold. Step 2 holds within axiom 1's single cue.**
- **Step 5 as narrowed follows at the seams** (0.86 sign agreement). **Its falsifier is wider than the law (A).**
- **Two wording mends:** the fixed-formula case (B), and syllable-count pairs reported apart (C).
- **No code fault.**
- **Back to test songs for A, a one-line mend to falsifier 1.** Once falsifier 1 is restricted to seam pairs, I6 may go to P1 under a rule file pushed first, with C's pairs and inside-only pairs reported apart.
