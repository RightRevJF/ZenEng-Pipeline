"""Count, for RULE_exchange.md (rule written first), each opening's open passed-over notes and the order they were
opened, then each rival's verdict between the two offered third phrases.
Notes are scale steps from home (major scale, home = 0). A note is OPEN if it lies strictly between two notes sung one
after another in the same phrase and has not been sung yet (the Muse's definition)."""
R1 = [0, -1, 0, 1, 2, 1, 0]   # low first
R2 = [0, 1, 2, 1, 0, -1, 0]   # high first
OPENINGS = {"HL": [[0, 1, 3, 4], [1, 0, -2]], "LH": [[1, 0, -2], [0, 1, 3, 4]], "HL+1": [[0, 1, 3, 4], [1, 0, -2, 1]]}
def open_notes(phrases, move_on_cross):
    sung, stack = set(), []
    for ph in phrases:
        for a, b in zip(ph, ph[1:]):
            sung |= {a, b}; stack = [n for n in stack if n not in sung]
            lo, hi = sorted((a, b)); between = list(range(lo + 1, hi))
            between = between if b > a else between[::-1]          # in the order the leap crosses them
            for n in between:
                if n in sung: continue
                if n in stack:
                    if move_on_cross: stack.remove(n); stack.append(n)
                else: stack.append(n)
        sung |= set(ph); stack = [n for n in stack if n not in sung]
    return stack                                                     # oldest first, newest last
def settle_order(stack, cand):
    first = {n: cand.index(n) for n in stack}
    return sorted(stack, key=lambda n: first[n])
def reverse_pairs(stack, cand):
    o = settle_order(stack, cand); pos = {n: i for i, n in enumerate(o)}; P = [(x, y) for i, x in enumerate(stack) for y in stack[i + 1:]]
    return sum(1 for x, y in P if pos[y] < pos[x]), len(P)
def nearness(phrases, cand):
    return abs(cand[1] - phrases[-1][-1])                            # how far the reply's first move lands from where the tune stopped
for name, ph in OPENINGS.items():
    last = ph[-1][-1]
    for rule in (False, True):
        st = open_notes(ph, rule); r1, r2 = reverse_pairs(st, R1), reverse_pairs(st, R2)
        muse = "R1" if r1[0] > r2[0] else "R2" if r2[0] > r1[0] else "tie"
        print(f"{name:5s} cross-again-moves-to-top={rule!s:5s} open (oldest first) {st}; reverse pairs R1 {r1}, R2 {r2}; Muse picks {muse}")
    n1, n2 = nearness(ph, R1), nearness(ph, R2)
    print(f"{name:5s} stops on {last}; R1's first move lands {n1} away, R2's {n2}; nearness picks {'R1' if n1 < n2 else 'R2' if n2 < n1 else 'tie'}")
    span = [x for p in ph for x in p]; mid = (min(span) + max(span)) / 2
    print(f"{name:5s} range {min(span)}..{max(span)}, middle {mid}; R1 first moves {R1[1]-R1[0]:+d}, R2 {R2[1]-R2[0]:+d}")
same = sorted(R1) == sorted(R2) and R1[0] == R2[0] == R1[-1] == R2[-1] == 0 and min(R1) == min(R2) and max(R1) == max(R2)
steps = all(abs(a - b) == 1 for c in (R1, R2) for a, b in zip(c, c[1:]))
print(f"R1 and R2: same notes, start, end and range {same}; steps only {steps}")
