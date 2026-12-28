# IDEA_second_cycle — why the second close is not an end (audited draft)

28 Dec 2026. Self-chosen under direction to remain active, after the second reading: load fall broke on A B C A B C A, line 7 falling only 0.10 bits. It marks the first closing of a cycle; it does not hear a phrase end.

## Three plain sentences

The first return of A discharges pending material whose continuation was still in doubt: the listener did not yet know a cycle existed. By the second cycle the continuation is foretold, phase is known, and almost nothing is pending, so the same notes close almost nothing. A phrase end is not a return; it is a discharge of doubt, and doubt, once settled, cannot be discharged twice.

## One formula, in bits

Run the same listener twice on the same notes. One is told nothing. The other is told only the phase: where it stands in the cycle, nothing about the notes. Endness at line t is the difference of their load falls:

E_t = fall_untold(t) − fall_phase-told(t), in bits.

No new constant, and no product. The phase-told listener still carries and puts down known material, so its fall is the confirmation part; subtracting it leaves the part of the fall that was doubt being settled. That is the decomposition the product form (fall × H_phase) was reaching for, without squaring bits or charging doubt twice: H_phase is gone, and with it the invented log2 3.

What is counted and what is not. Counted falls, untold listener: A B C A, 4.67 bits at line 4; A B C A B C A, 0.10 at line 7; A A A A, 0.07; A B C B, 2.21; A B C D, a rise of 1.76. The phase-told falls are not counted yet, so E itself has no numbers yet and its ordering is unproven. The claim to count is an ordering: E at the first close large, E at the second close near 0, E on A A A A near 0, E on A B C B below E on A B C A, E on A B C D at or below 0. If the phase-told fall at line 4 turns out to be most of the 4.67, this page is wrong and fall alone was the end all along.

## Prediction and falsification

Break the second cycle — A B C A B D A — and endness should return at the final A, not at the break itself: D reopens phase doubt (is the cycle broken, or varied?), and the returning A settles it. A break with no return after it, A B C A B C X, should show no end at X, only reopened doubt. Lengthen the first cycle before any return and the first close should end more, not less, because more phase readings were live. If a counted pair of listeners shows equal E at first and second closes, or no recovery at the A after a broken second cycle, this is wrong.

Strongest doubt: "told the phase" may smuggle in the answer. Phase is defined by the cycle the untold listener is still discovering, so the oracle may be told exactly the thing whose discovery is being priced, making E large at the first close by construction. The defence is that the same construction gives near 0 at the second close and on A A A A, where there is nothing to discover; but if E is large wherever an oracle could be defined, it measures oracle advantage, not endness. That is where I would attack it.

## Why it must be so

Not because phrases do it. A finite participant settles each doubt once; a cycle learned is a doubt settled, and its second closing is confirmation, not resolution. Ends live where pending doubt and carried load fall together, which is why the first close ends and the second merely continues. The one bound already charges doubt by the readings held, log2 N; this page only asks that the fall be split into the part that was doubt and the part that was confirmation, by the cheapest experiment there is: tell one listener the phase and see what fall remains.

## Against the ledger (28 Dec)

This is F1 in reports/FINDINGS_LEDGER.md: what makes a listener hear a phrase has ended, a cycle closing not being a phrase ending. A2, a loop has no end, is the symmetry half: forget the beginning and every place is alike. This page is the other half: memory of the beginning is exactly the phase doubt, and it is spent at the first close, which is why the second close, with the beginning now known rather than forgotten, is also not an end. A11 is the nearest rival: returns past the best share teach nothing more, so a loop may end there; E says the opposite about the close itself, that it ends least where it teaches least, and an end must be made by breaking the cycle and returning. C2's correction stands over the numbers used here: the five falls were counted, not forecast, and at 56 notes the object is uncertified, so E's ordering is a forecast to be written before the phase-told count, not a reading of it.
