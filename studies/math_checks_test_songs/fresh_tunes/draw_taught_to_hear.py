"""Draw the lines of RULE_taught_to_hear.md (rule written first) and check what it claims of them.
Six-note orders of heights 0..5, taken in sorted order. Figure F1: three notes stepping +2 then -1 (as 1 3 2).
Figure F2: -2 then +1 (as 3 1 2). A line 'has' a figure if three notes in a row make it."""
import itertools
def dear(p): return sum(1 for i in range(6) for j in range(i + 1, 6) if p[j] > p[i])
def has(p, f): return any((p[i + 1] - p[i], p[i + 2] - p[i + 1]) == f for i in range(4))
F1, F2 = (2, -1), (-2, 1)
perms = [p for p in itertools.permutations(range(6)) if p[-1] == 0]
only1 = [p for p in perms if has(p, F1) and not has(p, F2)]
only2 = [p for p in perms if has(p, F2) and not has(p, F1)]
# the two dear lines: the highest dear count at which both kinds exist
top = max(d for d in range(16) if any(dear(p) == d for p in only1) and any(dear(p) == d for p in only2))
x1 = next(p for p in only1 if dear(p) == top); x2 = next(p for p in only2 if dear(p) == top)
# each song: the first seven plain lines of its kind (dear count 5 or less), other than its x
S1 = [p for p in only1 if dear(p) <= 5 and p != x1][:7]; S2 = [p for p in only2 if dear(p) <= 5 and p != x2][:7]
show = lambda p: " ".join(map(str, p))
print(f"x1 (F1) {show(x1)} dear {dear(x1)} | x2 (F2) {show(x2)} dear {dear(x2)}")
for n, S in (("S1", S1), ("S2", S2)):
    print(f"{n}: " + " | ".join(show(p) for p in S))
    print(f"    lines {len(S)}; dear counts {[dear(p) for p in S]}, mean {sum(map(dear, S)) / len(S):.2f}")
print("every S1 line has F1 and not F2:", all(has(p, F1) and not has(p, F2) for p in S1))
print("every S2 line has F2 and not F1:", all(has(p, F2) and not has(p, F1) for p in S2))
print("x1 has F1 only, x2 F2 only:", has(x1, F1) and not has(x1, F2), has(x2, F2) and not has(x2, F1))
print("x1, x2 dearer than every song line:", dear(x1) > max(map(dear, S1 + S2)))
print("x1, x2 not in either song:", x1 not in S1 + S2 and x2 not in S1 + S2)
print("all lines end on home:", all(p[-1] == 0 for p in S1 + S2 + [x1, x2]))
