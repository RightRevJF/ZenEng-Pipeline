"""check_words_choose.py - test songs, 1 Jan 2027, 10:05 ET.
Counts RULE_words_choose.md section 5 on made-up lines only (no song, no hearers).
Written and committed before it is run."""
import itertools
from collections import Counter

N, TOP = 6, 4

def lines():
    for seq in itertools.product(range(TOP + 1), repeat=N):
        if seq[-1] != 0:
            continue
        if any(abs(a - b) > 2 for a, b in zip(seq, seq[1:])):
            continue
        yield seq

def H(x):  # last sounding of the highest pitch
    m = max(x)
    return max(i for i, v in enumerate(x) if v == m)

def settles_after(x, T):
    return all(x[i + 1] <= x[i] for i in range(T, N - 1))

def fits(x, T, s):
    if s == 'Q':
        return H(x) < T and settles_after(x, T)
    return H(x) >= T

def matched(a, b):
    return a != b and sum(u != v for u, v in zip(a, b)) <= 2 and max(a) == max(b)

L = list(lines())
pairs = [(a, b) for a, b in itertools.combinations(L, 2) if matched(a, b)]
print(f"lines {len(L)}, matched pairs {len(pairs)}, T from 1 to {N-2} (0-based)")
for s0, s1 in (('Q', 'W'), ('W', 'Q')):
    c = Counter(); kinds = Counter()
    for a, b in pairs:
        for T in range(1, N - 1):
            fa, fb = fits(a, T, s0), fits(b, T, s0)
            if fa == fb:
                continue
            win, lose = (a, b) if fa else (b, a)
            c['chosen'] += 1
            wa, wb = fits(win, T, s1), fits(lose, T, s1)
            if wb and not wa:
                c['swaps'] += 1
            elif wa == wb:
                c['tied'] += 1
                side = 'loser H before T' if H(lose) < T else 'loser H at/after T'
                kinds[('tied', side)] += 1
            else:
                c['same'] += 1
                kinds[('same', 'winner H before T' if H(win) < T else 'winner H at/after T')] += 1
            if s0 == 'Q':
                diff_side = (H(win) < T) != (H(lose) < T)
                c['diff side of H'] += diff_side
                c['diff side and swaps'] += diff_side and (wb and not wa)
    print(f"\n{s0} -> {s1}: " + ", ".join(f"{k} {v}" for k, v in c.items()))
    print(f"  share swapping: {c['swaps']/c['chosen']:.3f}")
    for k, v in sorted(kinds.items()):
        print(f"  not swapping: {k}: {v}")
