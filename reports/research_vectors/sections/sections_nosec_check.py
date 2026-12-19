"""Coding check only, no Q: the object Q receives is the same however a song's lines are grouped into sections."""
import sys, json, random
sys.path.insert(0, "/home/claude/mainwt/studies/yardstick")
import path_test as PT, equations_join_nosections as N
def regroup(song, rng):
    L = [(l, c) for sec in song["sections"] for l, c in zip(sec["lines"], sec.get("chords", [[]] * len(sec["lines"])))]
    cuts = sorted(rng.sample(range(1, len(L)), min(3, len(L) - 1))); secs, a = [], 0
    for b in cuts + [len(L)]: secs.append({"lines": [x[0] for x in L[a:b]], "chords": [x[1] for x in L[a:b]]}); a = b
    return dict(song, sections=secs)
same = 0
for sd in range(1, 101):
    s = PT.GEN_H(sd); r = regroup(s, random.Random(sd))
    same += json.dumps(N.one_section(s), sort_keys=True) == json.dumps(N.one_section(r), sort_keys=True)
print(f"100 made-up songs regrouped at random: object identical on {same}")
