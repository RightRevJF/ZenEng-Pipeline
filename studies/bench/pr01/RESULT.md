# PR01 through the bench: the protected voice (result; judging research, 11 Dec 2026)

**Mantra: engine checked** (Module 9.14, 27.42, 27.43, vector 65's MASK, as in the rule file); **goal** (know from the notes alone that the music works: does the first part-writing law from hearing see its own law, and does it say anything about the songs an ear has judged?); **mathematics first** (rule `PREDICTION.md` and BENCH.md's amendment at 78eccfa1; code `bench2.py` and `pr01.py` at 4605761f, both pushed before anything was joined; one run, `result.json`).

## What was predicted and what came out

| check | predicted | came out | verdict by the rule |
|---|---|---|---|
| **B2 CLEAR** (P01_band s1, s2; control an octave down, tolerance 0.01) | passes | breaks: **14 of 14 right, all 7 songs tell** (p .0078, power 0.21); control: **moved on 5 of 7** (52 −0.13, 54 +0.10, 55 +0.23, 70 −0.14, 76 −0.34; the two Gardeners within 0.01) | **out (moves on its control)** |
| **B2 OVER** (P01_fourth s1, s2; control an octave doubling, unchanged) | passes, but not on a song with one accompaniment stream | breaks: 10 of 14, 5 of 7 tell (the two Gardeners tie: their piano, cello and strings merge into one stream, so one added part makes three, not four); control: **moved on 2 of 7** (54 −0.40, 55 −0.44) | **out (moves on its control)** |
| **B1** P1's places | out for want of parts; readable 1 | readable 1 (pair 16, song 60); **wrong there**: the set-aside side is the clearer (cost 0.04 against 0.23). 0 of 11 | **out** (the bench's B1 cannot carry PR01) |
| B3 | not read | not read | (no claim; CoCoPops has no parts) |
| **B4** the rated seven | no prediction | CLEAR costs: 70 0.16, 52 0.31, 76 0.37, V3 0.50, original 0.51, **54 0.53, 55 0.57**; 4 of 12 relations. OVER: 54 0.62, 55 0.58, 52 0.30, every other song 0 | **fails** on both channels |

## In plain words

**CLEAR sees exactly what it was written to see:** move the colour part into the voice's critical band and the cost rises on every song at both strengths. **But its control was not a change the law calls harmless.** An octave down moves a part out of the voice's band only when the part sat above or level with the voice; under a low voice (songs 54 and 55, both baritone country songs) an octave down moves it *into* the band, and over a high voice (52, 70, 76) it moves it clear. The law is register-dependent by construction, so an octave move is not neutral for it. By the rule the reading is out; the fault, said in the rule file before the run, is the control's design, not the law. A fair control for this law keeps every accompaniment note's distance from the sung pitch (for example, a change of rhythm outside sung time, or an octave move away from the voice in each place).

**OVER's control moved for a reason that is mine, not test songs':** the rule merged streams transitively over the whole song, so the doubling part, within an octave of two other parts on shared onsets, chained them into one stream and lowered OVER on 54 and 55. That is in the rule as written, so the run stands; a non-transitive merge would be a new rule file.

**On the songs an ear judged, PR01 as written is no judge.** The rated nines cover the voice most (54 and 55: over half their sung time has a part inside the voice's band), because their production arrangements are full; song 70, a sparse engine arrangement, is the clearest. Loudness and timbre are not in the notes, so a quiet pad and a loud guitar in the band cost the same; songwriting's 20:55 point (the verse guitar the writer approved on song 67) is the same finding from the other side. The law may be a floor (the page says it is not a rank), but nothing we hold yet shows that an ear minds what it forbids.

## How firm, and what it cannot say

B2 is seven songs at two strengths; the break result is as clean as it can be at that size. The control failure is a design fault in the probe pair (and, for OVER, in this rule's merge), so it says nothing for or against the law. B1 has one readable pair. B4 is seven songs whose production differs as well as their notes; it can rule a reading out as a judge, never in.

**Standing:** out on the bench as written (B2 by its controls, B1 unreadable, B4 fails). What would be worth a new rule file: CLEAR with a register-neutral control, and a loudness or attack term before it meets B4 again (songwriting's suggestion).
