"""one_state_endness.py: the Muse's "endness", counted once, as its author wrote it (28 Dec; the maintainer's ask of 18:58;
reports/muse/IDEA_second_cycle.md on branch muse, read in full, 883 words).

    E at a line  =  the fall in the present's load there for a listener told nothing
                    less the same fall for the same listener told only the phase.

The instrument is the one the figures on that page came from (one_state_closure_load.py, no bound: a letter is a line, a
unit is a phrase of lines, the load is Open averaged over the readings plus Pending, the doubt over where phrases are cut).

WHAT "TOLD ONLY THE PHASE" IS HERE, fixed before the count.  The author writes: "Phase is defined by the cycle the untold
listener is still discovering."  So the phase-told listener is the same listener held, from the first line, to the one
way of cutting that the untold listener holds as best when the pattern is over.  It is told nothing about the notes:
every line and phrase is priced as before.  Its doubt over the cuts is then nothing, and its load is Open alone.

THE AUTHOR'S FORECAST (its page, before any count): E large at the first close; near 0 at the second close and on
A A A A; E on A B C B below E on A B C A; E on A B C D at or below 0.  It fails if the phase-told fall at line 4 is most
of the 4.67.  And: break the second cycle (A B C A B D A) and endness returns at the final A; a break with no return
(A B C A B C D) shows no end at the last line; a longer first cycle ends more at its first close.

MINE, BY HAND, also before the count: a told cut leaves nothing open, and the opening come back after it is explained by
the stored phrase, so the phase-told load is nothing at both places and its fall at a return is exactly 0.  If so, E is
the untold fall itself at every return, the ordering holds, and E says nothing the fall did not.
No song is opened.  Run once.

THE COUNT, added after it (nothing above is changed).  E, bits:  A B C A line 4: 4.67.  A B C A B C A: 4.67 at line 4,
0.11 at line 7.  A A A A: 2.05, 0.85, 0.07 at lines 2, 3, 4.  A B C B: 2.21.  A B C D: +3.24.  A B C A B D A: -4.10 at
the break, 2.66 at the final A.  A B C A B C D: -3.27 at the last line.  A B C D A: 5.45.  A B C D E A: 6.07.
The phase-told fall at line 4 is 0.00, so the page does not fail by its own test.  Six of its seven forecasts HOLD.
ONE FAILS: E on A B C D is +3.24, not at or below 0 (told the phase, that listener carries the whole phrase open and its
load rises 5 bits a line, more than the untold listener's 1.76).
My note by hand HOLDS: the phase-told fall is exactly 0 at every return, so at a return E is the untold fall itself.
"""
import math
import one_state_closure_load as CL          # its own tables print on import; the functions are what is used


def told(pat):
    """Load after each line for the listener held to the untold listener's best cutting at the end."""
    tune = [ord(c) - 65 for c in pat]
    n = len(tune)
    Wt = CL.W.weights(tune, [0] * n, n)
    best = max(Wt, key=Wt.get)
    out = []
    for t in range(1, n + 1):
        g = best[:t]
        out.append(CL.open_avg(tune[:t], g))
    units, u = CL.parts(tune, best)
    txt = " | ".join("".join(chr(65 + x) for x in un) for un in units + [u]) + (" |" if best[-1] else " ..")
    return out, txt


if __name__ == "__main__":
    print("\n\n===== THE MUSE'S ENDNESS, counted once =====")
    print("fall = the load after the line before, less the load after this line.  Bits.\n")
    print("   %-15s %-6s %9s %12s %8s   %s" % ("pattern", "line", "untold", "phase told", "E", "the phase told (the untold listener's best cutting at the end)"))
    rows = (("ABCA", (4,)), ("ABCABCA", (4, 7)), ("AAAA", (2, 3, 4)), ("ABCB", (4,)), ("ABCD", (4,)),
            ("ABCABDA", (6, 7)), ("ABCABCD", (7,)), ("ABCDA", (5,)), ("ABCDEA", (6,)))
    for pat, lines in rows:
        un = [x[2] for x in CL.run(pat)]
        tl, txt = told(pat)
        for i in lines:
            fu, ft = un[i - 2] - un[i - 1], tl[i - 2] - tl[i - 1]
            print("   %-15s %-6d %9.2f %12.2f %8.2f   %s" % (" ".join(pat), i, fu, ft, fu - ft, txt))
