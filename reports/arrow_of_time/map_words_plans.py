"""What plan of four lines the borrow (818) means, as its rule is written: a line not yet settled by its words sings the line two before (the one before, for line 2)
with chance f, or is new. f = 0.8 in every song (song_from_lyric.py, FIGURE_BORROW). Before any borrowed line that will not fit, and before the changes that follow.
Arrow of time, 1 Jan 2027. Made-up letters only."""
import collections
def plans(f):
    d = collections.Counter()
    def go(i, lab, p, n):
        if i == 4: d["".join(lab)] += p; return
        j = i - 2 if i >= 2 else i - 1
        go(i + 1, lab + [lab[j]], p * f, n); go(i + 1, lab + [chr(65 + n)], p * (1 - f), n + 1)
    go(1, ["A"], 1.0, 1); return d
for f in (0.8, 0.5, 0.116):
    d = plans(f); print(f, {k: round(100 * v, 1) for k, v in sorted(d.items(), key=lambda x: (-x[1], x[0]))}, "| never:", [k for k in ("AABB", "ABBA", "ABBB", "AABA", "ABAB") if k not in d])
