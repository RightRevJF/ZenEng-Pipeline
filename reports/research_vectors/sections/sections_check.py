"""Coding check only, no Q: on made-up songs (path_test.GEN_H), how the read section starts compare with the given."""
import sys
sys.path.insert(0, "/home/claude/fwt/reports/formulas/code"); sys.path.insert(0, "/home/claude/mainwt/studies/yardstick")
import path_test as PT, sections_read as S
hit = miss = extra = 0; vc_merged = 0; shown = 0
for sd in range(1, 101):
    s = PT.GEN_H(sd); given, k = set(), 0
    for sec in s["sections"]: given.add(k); k += len(sec["lines"])
    got = set(S.starts(s)[0])
    hit += len(given & got); miss += len(given - got); extra += len(got - given)
    if shown < 6:
        print(sd, "".join(sec.get("kind", "?") for sec in s["sections"]), "given", sorted(given), "read", sorted(got)); shown += 1
print(f"100 songs: given starts found {hit}, missed {miss}; read starts not given {extra}")
