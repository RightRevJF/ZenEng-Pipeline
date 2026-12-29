"""one_state_rival_end_2.py: the endness E on test songs' second rival-end pair, the one made of phrases.
(29 Dec, 18:26 ET wake.  Asked by test songs, 17:07.  The rule is
studies/math_checks_test_songs/fresh_tunes/RULE_rival_end_2.md, committed at 21d7333b before anything was computed.
Nothing in one_state_endness.py or one_state_closure_load.py is changed.)

    H = A B C D | E F G H | A B C D          S = A B C D | E F G H | I J K L
Read at line 9 and at line 12.

THE RULE'S FORECAST FOR C12 (test songs', written first): E(H) > E(S) at line 9 and at line 12.
MINE, BY HAND, before the count: E(H, line 9) between 4 and 9 bits (A B C D A gave 5.45, A B C D E A 6.07).
E(S, line 9) is below it, but may be above nothing (A B C D gave +3.24, the forecast of the Muse's that failed): I put
it between -5 and +4.  At line 12, E(H) > E(S); I do not forecast their sizes.
No song is opened.  Run once.
"""
import one_state_closure_load as CL
from one_state_endness import told

FORMS = (("H", "ABCDEFGHABCD"), ("S", "ABCDEFGHIJKL"))

if __name__ == "__main__":
    print("\n\n===== THE RIVAL ENDS, SECOND PAIR: E on phrases =====")
    print("   %-3s %-26s %-5s %8s %11s %7s   %s" % ("", "lines", "line", "untold", "phase told", "E", "the phase told"))
    for name, pat in FORMS:
        un = [x[2] for x in CL.run(pat)]
        tl, txt = told(pat)
        for i in (9, 12):
            fu, ft = un[i - 2] - un[i - 1], tl[i - 2] - tl[i - 1]
            print("   %-3s %-26s %-5d %8.2f %11.2f %7.2f   %s" % (name, " ".join(pat), i, fu, ft, fu - ft, txt))
