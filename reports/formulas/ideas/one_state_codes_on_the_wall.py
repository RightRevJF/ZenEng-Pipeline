"""Codes' two measures put to the 505 (the maintainer's order of 31 Dec 12:18 ET: "put codes' two
measures to the 505, rule and forecast first: how many pairs does 'has a tie beyond copies'
part?").  Made-up lines only.  No song opened.

THE MEASURES (reports/codes/PAGE_01 and PAGE_02, branch codes, read whole):
  gain = k x d / n   (k free parts, d the fewest that must be lost before the song cannot be
                      put back, n parts sung; par is 1, that is k x d = n);
  arrow = sum over the joins of log2[forwards / backwards]  (what must be carried each way).
THE 505: songs A A B A; a line is the six heights 0..5 in some order; A one of the 5 lines
with 1 dear pair, B one of the 101 with 7 (ledger A40).

THE RULE, stated before the run:
  1. LINES AS WHOLES.  A tie of two is one line being the other moved up or down, upside
     down, backwards, or both.
  2. CELLS.  Page 1 says its proof holds "for halves of lines, or cells of any size".  Main
     reading: each line is two halves of three notes, so a song is eight cells
     a1 a2 a1 a2 b1 b2 a1 a2.  Side reading: three cells of two notes, twelve cells.
  3. Two cells are TIED if one is the other, the other moved, upside down, backwards, or
     upside down and backwards (moved by any amount).  The same cell met in A and in B counts.
  4. The cells fall into FAMILIES of tied cells.  k = the number of families, d = the size of
     the smallest.  The score is k x d (par is 8 for halves, 12 for thirds).
  5. A TIE OF THREE (halves): the four cells are all different and b2 - b1 = a2 - a1, note
     for note ("b2 is to b1 as a2 is to a1"), or b1 - b2 = a2 - a1.
  6. A song HAS A TIE BEYOND COPIES if a cell of B is tied to a cell of A, or it has a tie
     of three.
  7. Twins are two songs alike in every part of the cost as recounted on 30 Dec (413 pairs).
     The measure PARTS a pair if the two songs differ in (k x d, tie of three).

FORECASTS (written 31 Dec 13:1x ET, before any run):
  F1  by hand: with lines as wholes no B is tied to any A (a move leaves the set of notes
      only if it is no move; backwards or upside down turn 1 dear pair into 14; both together
      leave 1; B has 7).  So every one of the 505 scores k x d = 2 x 1, and none is parted.
  F2  halves: a half of B is tied to a half of A in 40 to 70 in 100 of the 505.
  F3  halves: (k x d, tie of three) takes at most 8 values and parts 20 to 60 in 100 of the
      413 pairs of twins.
  F4  halves: the tie of three is in fewer than 10 songs.
  F5  the arrow is nothing in all 505: every tie found is one-to-one, so every join is square
      (page 2, 3 (ii)).  By proof; the run only confirms that no tie with an IF was counted.
  F6  thirds: a cell of B is tied to a cell of A in at least 95 in 100, and the score parts
      fewer pairs of twins than with halves.

RESULT (one run, 31 Dec 13:01 ET, at 81e5223f4, which is when the forecasts were written too;
F1, F3, F4, F5 held; F2 FAILED; F6 failed in its first half; neither is re-formed):
  F1 held: no B is tied to any A as a whole line.  All 505 score 2 x 1; none parted.
  F2 FAILED: with halves, a cell of B is tied to a cell of A in 111 songs, 22 in 100 and not
      the 40 to 70 I forecast.
  F3 held: five values.  k x d = 2 in 14 songs, 3 in 170, 4 in 268, 6 in 52, and 8 in one.
      It parts 206 of the 413 pairs of twins (50 in 100); yes-or-no alone parts 100.
  F4 held: the tie of three is in ONE song, A = 5 4 2 3 1 0 with B = 2 4 5 0 1 3.  It is also
      the only song at par: all its eight cells are one cell in four guises (k = 1, d = 8).
  F5 held, by proof: nothing with an IF was counted, so the arrow is nothing in all 505.
  F6: with cells of two, tied in 375 (74 in 100, not the 95 I forecast: FAILED); it parts
      168 of the 413, fewer than halves (held).  Seven values, and 10 songs reach par (12).
What it says:
  - Read on whole lines, as page 1 and page 2 are written, codes' measures are blind to the
    wall: one score for all 505 and no arrow.
  - Read on halves, the gain parts half the twins.  But NOT ONE of the 505 is above par, and
    one alone reaches it.  Page 1's proof says why: every tie found is a tie of two.  The
    wall has no song with a middle in codes' sense.
  - And the score does not rise with ties.  A song with no tie between B and A scores 4; with
    one, 3; only when the ties close whole families does it climb, to 6 or 8.  "Has a tie
    beyond copies" is not "scores higher".
  - It turns on the size of the cell, which the page leaves free: halves part 206 pairs,
    thirds 168, whole lines none.
"""
import itertools

N = 6
ORD = list(itertools.permutations(range(N)))
dear = lambda x: sum(1 for s in range(N) for t in range(s + 1, N) if x[s] < x[t])
place = lambda x: sum(t * h for t, h in enumerate(x))
steps = lambda x: sum(abs(b - a) for a, b in zip(x, x[1:]))
squares = lambda x: sum((b - a) ** 2 for a, b in zip(x, x[1:]))
line_key = lambda x: (dear(x), place(x), steps(x), squares(x))
join = lambda a, b: (abs(b[0] - a[-1]), (b[0] - a[-1]) ** 2)
cost_key = lambda a, b: (line_key(a), line_key(b), join(a, a), join(a, b), join(b, a))

def shape(c):
    """One name for a cell and all its moved, upside-down and backwards kin."""
    iv = tuple(b - a for a, b in zip(c, c[1:]))
    kin = [iv, tuple(-x for x in iv), tuple(-x for x in reversed(iv)), tuple(reversed(iv))]
    return min(kin)

def cells(line, size): return [line[i:i + size] for i in range(0, N, size)]

def score(a, b, size):
    ca, cb = cells(a, size), cells(b, size)
    allc = ca + ca + cb + ca
    fam = {}
    for c in allc: fam[shape(c)] = fam.get(shape(c), 0) + 1
    k = len(fam); d = min(fam.values())
    tied = any(shape(x) == shape(y) for x in cb for y in ca)
    three = False
    if size == 3:
        a1, a2 = ca; b1, b2 = cb
        da = tuple(y - x for x, y in zip(a1, a2))
        if len({a1, a2, b1, b2}) == 4:
            three = tuple(y - x for x, y in zip(b1, b2)) == da or tuple(x - y for x, y in zip(b1, b2)) == da
    return k * d, three, tied

def whole_tied(a, b):
    inv = lambda x: tuple(N - 1 - h for h in x)
    return b in (a, a[::-1], inv(a), inv(a)[::-1])

def main():
    A = [x for x in ORD if dear(x) == 1]; B = [x for x in ORD if dear(x) == 7]
    songs = [(a, b) for a in A for b in B]
    ck = {}
    for s in songs: ck.setdefault(cost_key(*s), []).append(s)
    twins = [(s, t) for v in ck.values() for s, t in itertools.combinations(v, 2)]
    print(f"F1 lines as wholes: songs with B tied to A: {sum(whole_tied(a, b) for a, b in songs)} of {len(songs)}; twin pairs {len(twins)}")
    for size in (3, 2):
        res = {s: score(s[0], s[1], size) for s in songs}
        vals = {}
        for s, (kd, three, tied) in res.items(): vals[(kd, three)] = vals.get((kd, three), 0) + 1
        parted = sum(1 for s, t in twins if res[s][:2] != res[t][:2])
        partedb = sum(1 for s, t in twins if (res[s][2] or res[s][1]) != (res[t][2] or res[t][1]))
        ntied = sum(1 for r in res.values() if r[2]); n3 = sum(1 for r in res.values() if r[1])
        print(f"cells of {size}: a cell of B tied to a cell of A in {ntied} ({100 * ntied / len(songs):.0f} in 100); tie of three in {n3};"
              f" values of (k x d, three): {dict(sorted(vals.items()))}; twin pairs parted {parted} of {len(twins)} ({100 * parted / len(twins):.0f} in 100);"
              f" by yes-or-no alone {partedb}")
        if size == 3:
            print("   within A:", {a: (shape(a[:3]) == shape(a[3:])) for a in A})
            print("   the tie-of-three songs:", [s for s, r in res.items() if r[1]][:6])
            top = max(r[0] for r in res.values())
            print(f"   at the top score {top}: {sum(1 for r in res.values() if r[0] == top)} songs; at par (8) or over: {sum(1 for r in res.values() if r[0] >= 8)}")

if __name__ == "__main__":
    main()
