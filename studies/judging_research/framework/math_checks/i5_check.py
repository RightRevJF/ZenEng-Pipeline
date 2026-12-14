"""Judging research, 14 Dec 2026 (18:17 pass): checking I5's steps (I5 and i5_share.py on main at 4dd3d855).

Usage: python3 i5_check.py <dir holding i5_share.py and i1_frame.py as committed on main>
(spaCy 3.8 and en_core_web_sm installed outside the repository). Made-up lines only; no song read.

 A. The axioms (2 and step 2) make the interference cost CO = sum S_w T_w. AVOID divides by the
    chance level E, which grows with every unstable note, wherever it falls. So an unstable note
    on a word of no syntactic cost raises AVOID while CO, the cost, is unchanged.
 B. Step 3 says the tune is fixed and the setting only decides which words meet which notes. A P1
    pair that "differs in the tonal cost of a word" changes the tune, so the premise does not hold
    on the falsifier's own pairs. Every one-note change on a word with S > 0, from two made-up
    settings, is counted: does AVOID order the pair as CO does?
"""
import itertools
import os
import sys

sys.path.insert(0, sys.argv[1])
import i5_share as i5  # noqa: E402

words = "the reporter who the senator attacked admitted the error".split()
S = i5.syntactic_costs(words)
print("S per word:", " ".join(f"{w} {s:g}" for w, s in zip(words, S)))
reg = [(0, 0, "major")]


def read(pitches):
    notes = i5._line(words, pitches, 0)
    r = i5.avoid(notes, reg, [[0]])
    co = r["per_line"][0]["CO"]
    e = r["per_line"][0]["E"]
    return co, e, r["AVOID"]


stable = [60, 64, 67, 60, 64, 67, 60, 64, 60]
print("A.")
for name, p in (("stable tune (C E G only)", stable),
                ("F# on the second 'the' (S 0)", stable[:7] + [66] + stable[8:]),
                ("F# on 'who' and both later 'the's (S 0)", stable[:2] + [66] + [66] + stable[4:7] + [66] + stable[8:]),
                ("F# on 'admitted' (S 3)", stable[:6] + [66] + stable[7:])):
    co, e, a = read(p)
    print(f"   {name:42s} CO {co:.3f}  E {e:.3f}  AVOID {a:+.3f}")

print("B. every one-note change on a word with S > 0 (to any of the 12 pitch classes, same octave)")
on_verb = stable[:6] + [66] + stable[7:]
for bname, base in (("stable tune", stable), ("F# on 'admitted' (the selftest's collision)", on_verb)):
    co0, e0, a0 = read(base)
    n = agree = disagree = tie_co = 0
    example = None
    for i, pc in itertools.product(range(len(words)), range(12)):
        if S[i] <= 0:
            continue
        p = list(base)
        p[i] = 60 + pc
        if abs(i5.tonal_cost(p[i], 0, "major") - i5.tonal_cost(base[i], 0, "major")) < 1e-12:
            continue
        co, e, a = read(p)
        n += 1
        # the axioms: lower CO is better; the law: higher AVOID is better
        if abs(co - co0) < 1e-12:
            tie_co += 1
        elif (co < co0) == (a > a0):
            agree += 1
        else:
            disagree += 1
            if example is None:
                example = (words[i], base[i], p[i], co0, co, a0, a)
    print(f"   from the {bname} (CO {co0:.3f}, AVOID {a0:+.3f}): {n} qualifying changes; AVOID orders as CO in {agree}, "
          f"against CO in {disagree}")
    if example:
        w, f, t, c0, c1, a0_, a1 = example
        print(f"     e.g. '{w}' moved {f} -> {t}: CO {c0:.3f} -> {c1:.3f} ({'less' if c1 < c0 else 'more'} interference), "
              f"AVOID {a0_:+.3f} -> {a1:+.3f} (read as {'better' if a1 > a0_ else 'worse'})")
