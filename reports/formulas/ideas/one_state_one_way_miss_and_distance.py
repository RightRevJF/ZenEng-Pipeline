"""A CHECK for handing on (its ask of 1 Jan 09:50): does seed one's one-way miss sit cleanly with
codes' distance d (the count of places where two lines differ, whichever way)?

Formulas window, 1 January 2027, 13:06 ET. Made-up lines only: every line of n notes on m heights. No song opened.

THE MISS (C18's premise, as the ledger words it): one note, not the first, falls ONE place nearer to the
note before it; the next note is sung true, so nothing else changes. A note equal to the note before it
cannot be missed.
CODES' LADDER (Hamming): one place apart, a slip may go unheard; two apart it is heard; three apart it
can be put right. That ladder is for a slip that can go either way.

WHAT I SAY BEFORE THE RUN (by hand):
 F1. Of the pairs of lines ONE place apart, the share that are one miss apart is exactly
     (n - 1)/n x 2/m:  40 in 100 for n = 5, m = 4;  25 in 100 for n = 4, m = 6.
     And in NO pair does a miss go both ways.
 F2. Of the pairs TWO places apart, Hamming says none can be put right after one slip.
     Under the one-way miss I say 90 to 95 in 100 can (n = 5, m = 4), and 95 to 99 (n = 4, m = 6):
     "can be put right" = the two lines have no line in common among themselves and what one miss makes of each.
 F3. No chain of misses brings a line back: at every miss the list of the sizes of the line's moves
     falls in dictionary order. Every miss, both sizes.
 F4. Hamming is never too lenient for one miss: every pair THREE places apart can be put right. All.
If F1 and F2 hold, the answer to handing on is: NOT CLEANLY. Codes' d is a safe floor under the one-way
miss and asks for more than that miss needs.

RESULT: (written after the one run)
"""
from itertools import product, combinations

def misses(x):
    out = []
    for t in range(1, len(x)):
        if x[t] != x[t - 1]:
            y = list(x); y[t] += 1 if x[t - 1] > x[t] else -1
            out.append(tuple(y))
    return out

def ham(x, y): return sum(a != b for a, b in zip(x, y))
def moves(x): return tuple(abs(b - a) for a, b in zip(x, x[1:]))

def run(n, m):
    lines = list(product(range(m), repeat=n))
    M = {x: set(misses(x)) for x in lines}
    one = two = three = 0; one_miss = both = two_safe = three_safe = 0
    for x, y in combinations(lines, 2):
        d = ham(x, y)
        if d == 1:
            one += 1; a, b = y in M[x], x in M[y]; one_miss += a or b; both += a and b
        elif d in (2, 3):
            safe = not (({x} | M[x]) & ({y} | M[y]))
            if d == 2: two += 1; two_safe += safe
            else: three += 1; three_safe += safe
    falls = sum(moves(y) < moves(x) for x in lines for y in M[x]); edges = sum(len(M[x]) for x in lines)
    print(f"n={n} m={m}: lines {len(lines)}")
    print(f"  F1 one apart: {one} pairs; one miss apart {one_miss} = {100 * one_miss / one:.1f} in 100; both ways {both}")
    print(f"  F2 two apart: {two} pairs; can be put right {two_safe} = {100 * two_safe / two:.1f} in 100")
    print(f"  F3 misses {edges}; moves fall in dictionary order at {falls}")
    print(f"  F4 three apart: {three} pairs; can be put right {three_safe}")

if __name__ == "__main__":
    run(5, 4); run(4, 6)
