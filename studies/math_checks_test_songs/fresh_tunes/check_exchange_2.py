"""For RULE_exchange.md's amendment (deep reading 08:14, point 3, and the note to formulas): a third rival,
'the next phrase begins near where the last phrase BEGAN'. Both replies begin on home (0), so, as for nearness, the
reply's first move is what is counted: how far its second note lands from the first note of the last phrase."""
R1 = [0, -1, 0, 1, 2, 1, 0]; R2 = [0, 1, 2, 1, 0, -1, 0]
OPENINGS = {"HL": [[0, 1, 3, 4], [1, 0, -2]], "LH": [[1, 0, -2], [0, 1, 3, 4]], "HL+1": [[0, 1, 3, 4], [1, 0, -2, 1]]}
for name, ph in OPENINGS.items():
    for rule, target in (("stopped", ph[-1][-1]), ("began", ph[-1][0])):
        d1, d2 = abs(R1[1] - target), abs(R2[1] - target)
        print(f"{name:5s} near where the last phrase {rule:7s} ({target:+d}): R1 lands {d1}, R2 {d2}; picks {'R1' if d1 < d2 else 'R2' if d2 < d1 else 'tie'}")
