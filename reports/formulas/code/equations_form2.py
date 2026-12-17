"""What order of sections do the equations write? Second reading, with whole songs (formulas window, 17 Dec 2026).
The first reading (equations_form.py) used the section scale alone and a memory that never faded; its expectation failed.
Here: for every order of 4, 5 and 6 sections, the solver (equations.write) writes 8 songs, the whole quantity Q reads
them, and the orders are ranked by their mean. No song but the solver's own; no corpus.

WHAT I EXPECT, written before this run. (Seen already, in equations_output.txt: five orders, 40 songs each:
A A A A 0.895, A A B A 0.890, A B A B C B 0.877, A B A B 0.870, A B C D E F 0.857; sd about 0.03.)
  Orders in which a section comes again stand above orders of all-new sections.
  A A B A and A B A B C B stand in the top quarter of their lengths.
  The differences among orders are small beside the spread among songs of one order (about one sd from best to worst):
  the quantity as it stands says little about the order of sections.
  A A A A at or near the top would be a mark AGAINST the heard ladder as I built it (nothing ever leaves in it after
  the start), not a finding about strophic song.

THIRD RUN, 17 Dec about 19:00, with the heard ladder withdrawn (HEARD = 0) and each kind of section written at its own
level (equations.best_levels). The two runs above are kept as equations_form2_output_heard_*.txt.
WHAT I EXPECT of this run, written before it: the ranking follows equations_form3's one-scale reading, since the
written songs now differ by order only through the levels: orders that make a journey of sections (some kinds away,
the last at home) read highest; one section sung throughout (A A A A) reads lowest, having no journey of sections;
A A B A in the lower half; A B A B C B in the lower half; all-new orders (A B C D) no worse than the rest, since
nothing now tells new matter from heard. The spread from best to worst: larger than before, several sds.
"""
import numpy as np
import equations as E
from equations_form import orders, name

if __name__ == "__main__":
    for n in (4, 5, 6):
        rows = []
        for o in orders(n):
            s = "".join("ABCDEF"[k] for k in o)
            v = [E.Q(E.write(s, 5000 + i, key=i % 5)) for i in range(8)]
            rows.append((float(np.mean(v)), float(np.std(v)), o))
        rows.sort(reverse=True)
        print(f"\n{n} sections, {len(rows)} orders, 8 songs each. Best ten and worst three (mean Q, sd):")
        for m, sd, o in rows[:10] + rows[-3:]:
            print(f"   {m:.3f} {sd:.3f}   {name(o)}")
        rank = {name(o): (i + 1, m) for i, (m, sd, o) in enumerate(rows)}
        for nm in {4: ["A A B A", "A B A B", "A B C D", "A A A A", "A B C A"], 5: ["A B A B A", "A A B A A", "A B A C A"],
                   6: ["A B A B C B", "A A B A B A", "A B A C A D", "A B C D E F", "A B A B A B", "A A A A A A"]}[n]:
            print(f"   ... {nm:12s} stands {rank[nm][0]} of {len(rows)} with {rank[nm][1]:.3f}")
        kinds = {}
        for m, sd, o in rows:
            kinds.setdefault(max(o) + 1, []).append(m)
        print("   by the number of different sections: " + ", ".join(f"{k}: {np.mean(v):.3f}" for k, v in sorted(kinds.items())))
