"""Where does Q want heard matter: at the home places or the away places? (formulas window, 17 Dec 2026; solver's songs.)

equations_copies.py failed my expectation: Q does not prefer a change made in every copy to the same change made in
one (0.38, 0.48). So Q does not want repetition as such. The heard ladder is a rung of DISTANCE: unheard matter is far.
If so, Q should want heard matter where the field is at home and new matter where it is away.

Five sections of four lines; the field makes line 4 of each section the home line, and section 5 the home section.
  (i)   every line of every section new                          (A B C D E, as written)
  (ii)  line 4 the same line in every section (a refrain line); lines 1 to 3 new
  (iii) lines 1 to 3 the same in every section; line 4 new each time (the mirror of ii)
  (iv)  every section the same (A A A A A)
  (v)   line 1 the same in every section; lines 2 to 4 new
40 songs each, the same 40 seeds.

WHAT I EXPECT, written before the run:  (ii) reads highest;  (ii) > (i) > (iii);  (ii) > (v);
  and (ii) above (i) on at least 0.8 of the seeds.
"""
import numpy as np
import equations as E

if __name__ == "__main__":
    rows = {k: [] for k in ("i", "ii", "iii", "iv", "v")}
    for i in range(40):
        s = E.write("ABCDE", 9000 + i, key=i % 5)
        first = s["sections"][0]

        def variant(keep):
            t = {**s, "sections": [dict(sec, lines=[list(x) for x in sec["lines"]], chords=[list(c) for c in sec["chords"]]) for sec in s["sections"]]}
            for sec in t["sections"][1:]:
                for l in keep:
                    sec["lines"][l] = list(first["lines"][l]); sec["chords"][l] = list(first["chords"][l])
            return E.Q(t)
        rows["i"].append(E.Q(s)); rows["ii"].append(variant([3])); rows["iii"].append(variant([0, 1, 2]))
        rows["iv"].append(variant([0, 1, 2, 3])); rows["v"].append(variant([0]))
    names = {"i": "every line new", "ii": "line 4 (the home line) the same in every section", "iii": "lines 1 to 3 the same, line 4 new",
             "iv": "every section the same", "v": "line 1 the same in every section"}
    for k, v in rows.items():
        print(f"  ({k:3s}) {names[k]:50s} Q {np.mean(v):.3f} (sd {np.std(v):.3f});  above (i) on {np.mean(np.array(v) > np.array(rows['i'])):.2f} of the seeds")
