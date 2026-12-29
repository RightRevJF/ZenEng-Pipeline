"""one_state_rival_end.py: the endness E on test songs' four rival-end forms, with the instrument as it stands.
(29 Dec, 16:35 ET wake.  Asked by test songs, 15:30, and the maintainer, 16:07: "Formulas owes its E on the four
forms."  The rule is studies/math_checks_test_songs/fresh_tunes/RULE_rival_end.md, committed at 917446e4 before
anything was computed.  Nothing in one_state_endness.py or one_state_closure_load.py is changed.)

The forms (a letter is a whole line):
    H10 = A A A A B B B B A A        S10 = A A A A B B B B B B
    H12 = A A A A B B B B A A A A    S12 = A A A A B B B B B B B B
Read at line 9 (where home returns in H and not in S) and at the last line.

THE RULE'S FORECAST FOR C12 (test songs', written before any count): E(H) > E(S) at line 9, in both pairs.
Forbidden to it: E(H, line 9) <= E(S, line 9) in either pair.
MINE, BY HAND, before the count: at line 9 of S the line is one more B after four, so the untold fall is small and E is
under 0.3 bits; at line 9 of H the opening comes back and E is between 1 and 6 bits.  At the last line E is under 1
bit in all four (each is a repeat of the line before it).
No song is opened.  Run once.

THE COUNT, added after it (29 Dec 16:36 ET; forecast committed at 191447bdc).  E, bits:
    H10: line 9  0.15, line 10 -0.20.     S10: line 9  0.02, line 10 -0.23.
    H12: line 9  0.15, line 12 -0.14.     S12: line 9  0.02, line 12 -0.16.
  The phase-told fall is 0.00 everywhere; the untold listener's best cutting takes every line as a unit of its own.
  THE RULE'S FORECAST FOR C12 HOLDS IN SIGN, in both pairs: E(H) > E(S) at line 9 (0.15 against 0.02).
  MINE BY HAND: "S under 0.3" HELD.  "H between 1 and 6 bits" FAILED (0.15).  "Last line under 1 bit" HELD (all
  four are below nothing).
  SAID PLAINLY: 0.13 bits is next to nothing.  On forms made of runs of one line, this instrument cuts every line
  apart, so the opening's return is one more line met before and closes nothing.  C12's "the end is heard where the
  opening returns" was counted on forms whose lines are strangers (A B C A: 4.67).  Here it is nearly silent, and at
  the last line it hears no end in H or in S.
"""
import one_state_closure_load as CL
from one_state_endness import told

FORMS = (("H10", "AAAABBBBAA"), ("S10", "AAAABBBBBB"), ("H12", "AAAABBBBAAAA"), ("S12", "AAAABBBBBBBB"))

if __name__ == "__main__":
    print("\n\n===== THE RIVAL ENDS: E on test songs' four forms =====")
    print("   %-5s %-26s %-5s %8s %11s %7s   %s" % ("form", "lines", "line", "untold", "phase told", "E", "the phase told"))
    for name, pat in FORMS:
        un = [x[2] for x in CL.run(pat)]
        tl, txt = told(pat)
        for i in (9, len(pat)):
            fu, ft = un[i - 2] - un[i - 1], tl[i - 2] - tl[i - 1]
            print("   %-5s %-26s %-5d %8.2f %11.2f %7.2f   %s" % (name, " ".join(pat), i, fu, ft, fu - ft, txt))
