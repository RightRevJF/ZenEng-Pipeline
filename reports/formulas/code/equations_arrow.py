"""equations_arrow.py (formulas window, 23 Dec 2026): THE CANDIDATE for coord/ORDER_the_debate.md, seat "for".
The paper is reports/formulas/debate/FOR_the_arrow.md, committed before this was read on anything.

NOT the module of record and not a change to it. Q and P below are the module of record (equations_join_nobar at
be156c00), read as it stands. A is a separate quantity beside it: the arrow of a song, positive = forward.

    A(song) = the mean over the song's lines of   [ c(the line's first note) - c(its last note) ] / (2 c_bar)

    c(note)  = the squares of the three streams' heights at that note, added (harmony, between, tune: the set's own
               effort density at that moment, measured from home, as the module's path gives it)
    c_bar    = the time-mean of c over the song (sounding time)

No constant. Nothing is read of lengths except through c_bar. It must be told what the set is already told: the key,
the mode, the chords and the lines. Sections are not used. A(song turned round) = -A(song) exactly.
"""
import numpy as np
import equations as E
import equations_join_nobar as M            # the module of record: sets the record's switches; not changed here

Q = M.Q
P = M.Q


def line_terms(song):
    """for each line: (c at its first sounding note, c at its last sounding note), and the song's c_bar"""
    on, dur, X, scales = E.path(song)
    on, dur, X = np.asarray(on, float), np.asarray(dur, float), np.asarray(X, float)
    if len(on) == 0:
        return [], 0.0
    c = (X * X).sum(1)
    T = float(dur.sum())
    cbar = float((c * dur).sum() / T) if T > 0 else 0.0
    lb = np.asarray(dict(scales)["line"], float)
    out = []
    for i in range(len(lb) - 1):
        idx = np.where((on >= lb[i] - 1e-9) & (on < lb[i + 1] - 1e-9))[0]
        if len(idx):
            out.append((float(c[idx[0]]), float(c[idx[-1]])))
    return out, cbar


def A(song):
    terms, cbar = line_terms(song)
    if not terms or cbar <= 0:
        return 0.0
    return float(np.mean([(a - b) / (2.0 * cbar) for a, b in terms]))
