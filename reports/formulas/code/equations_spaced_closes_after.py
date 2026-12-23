"""equations_spaced_closes_after.py (formulas window, 23 Dec 2026). AFTER THE RUN: a diagnosis, not an expectation.
Part 4 of equations_spaced_closes.py failed all three of its expectations. This prints, for the maintainer's three
made-up tunes in both orders: what the listener held of each line, the same reading with the listener off
(E.KNOWN = 0 set in this process only; the module's files are not touched), and the sounding beats (a rest is not
counted, and the bars are cut on sounding time)."""
import io, contextlib
import numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    import equations_spaced_closes as S
import equations as E
import equations_join_nobar as M

for t in S.TUNES:
    for order in ("ABRABR", "ABABRR"):
        s = S.song(t, order)
        q, parts = M.Q(s, detail=True)
        on, dur, X, scales = E.path(s)
        held = E._unit_means(on, dur, np.asarray(E.path.phi), dict(scales)["line"])
        E.KNOWN = 0
        q0, parts0 = M.Q(s, detail=True)
        E.KNOWN = 1
        print("tune %-5s %s  Q %.3f, listener off %.3f | held, line by line: %s | sounding beats %.0f"
              % (t, order, q, q0, " ".join("%.2f" % x for x in held), float(np.sum(dur))))
        print("      worth with the listener (and off): line %.1f (%.1f)   bar %.1f (%.1f)   note %.1f (%.1f)"
              % (parts["line"][0], parts0["line"][0], parts["bar"][0], parts0["bar"][0], parts["note"][0], parts0["note"][0]))
for order in ("ABRABR", "ABABRR"):
    s = S.bare(order, 100)
    M.Q(s)
    print("bare one-note lines %s: held, note by note: %s" % (order, " ".join("%.2f" % x for x in np.asarray(E.path.phi))))
