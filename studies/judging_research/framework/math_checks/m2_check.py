"""Judging research, 14 Dec 2026 (18:17 pass): the second reading of M2's steps
(M2's page and code on research-vectors at 89989d85; test songs' M2_CHECK.md on main at c738d508).

Usage: python3 -I m2_check.py <dir holding m2_carried_share.py and m1_spacing_optimum.py from
origin/research-vectors:reports/research_vectors/code/>
Made-up slot labels only; no song and no Meertens record is read.

 A. Length. At a fixed form, CARRY rises with the song's length (returns spaced further apart).
    The Meertens falsifier repeats each stanza a fixed number of times, so a stanza's CARRY reads
    its length. BALANCE (the page's own normalised quantity) runs the other way.
 B. Form at a fixed length: four 8-slot stanzas, each sung four times. The two fitted sets order them
    differently.
 C. Test songs' fault 2 (rest breaks) split: how much of the rise is the rest slots counted, and how
    much is the breaks spacing the returns (which survives the mend "count only sung slots").
"""
import importlib.util
import os
import sys

d = sys.argv[1]
spec = importlib.util.spec_from_file_location("m1_spacing_optimum", os.path.join(d, "m1_spacing_optimum.py"))
sys.modules["m1_spacing_optimum"] = importlib.util.module_from_spec(spec)
spec = importlib.util.spec_from_file_location("m2", os.path.join(d, "m2_carried_share.py"))
m2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m2)
L, R = 8.0, 7


def best(S, P):
    return max(m2.carry(m2.round_robin(S, k), L, R, P)[0] for k in range(1, S + 1))


for name, P in m2.m1.SETS.items():
    print(f"=== {name}")
    print("A. the same form (three units, interleaved), longer song:",
          "  ".join(f"{S * 8:.0f} s {m2.carry(m2.round_robin(S, 3), L, R, P)[0]:.3f}" for S in (12, 18, 24, 30)))
    row = []
    for S0 in (2, 3, 4, 6, 8, 12):
        c = m2.carry(list(range(S0)) * 4, L, R, P)[0]
        row.append(f"{S0:2d} slots: CARRY {c:.3f} BALANCE {c / best(S0 * 4, P):.3f}")
    print("A. a stanza of all-distinct 2-bar slots, sung 4 times, by stanza length:")
    for r in row:
        print("     " + r)
    print("B. 8-slot stanzas sung 4 times (256 s):",
          "  ".join(f"{lab} {m2.carry(list(st.replace(' ', '')) * 4, L, R, P)[0]:.3f}"
                    for lab, st in (("ABCDEFGH", "ABCDEFGH"), ("AABA AABA", "AABA AABA"),
                                    ("ABAB CDCD", "ABAB CDCD"), ("AAAA BBBB", "AAAA BBBB"))))
    V = [f"v{i}" for i in range(8)]
    C = ["c0", "c1", "c2", "c3", "c0", "c1", "c4", "c5"]
    B = ["b0", "b1", "b2", "b3"]
    Rr = ["r", "r"]

    def slots(b):
        b = b + (["pad"] if len(b) % 2 else [])
        return [tuple(b[i:i + 2]) for i in range(0, len(b), 2)]
    song = slots(V + C + V + C + B + C + C)
    gaps = slots(V + Rr + C + Rr + V + Rr + C + Rr + B + Rr + C + C)
    c, p = m2.carry(gaps, L, R, P)
    sung = [t for t in gaps if t != ("r", "r")]
    print(f"C. test songs' song: no breaks {m2.carry(song, L, R, P)[0]:.4f}; four rest breaks, rests counted {c:.4f}; "
          f"rest slots left out of the mean, their time kept {sum(p[t] for t in sung) / len(sung):.4f}")
