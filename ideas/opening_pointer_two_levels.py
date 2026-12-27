"""Research vectors, 26 Dec: the third mend for THE_ONE_STATE's hole on G_R, counted on MADE-UP line patterns only
(judging research's generators are not opened). Two levels: lines are named units (a letter each); phrases are made of
lines. Every way of cutting the song into phrases is counted exactly, each priced one-way, left to right:
- a line met before costs log2((M + 1) / count) and a new one log2(M + 1) + S, with S = 20 bits for its notes;
- a phrase met before costs log2((N + 1) / count); a new one log2(N + 1) plus its lines;
- WITH the opening pointer: a new phrase whose first line is the first line of a phrase met before may instead cost
  log2(N + 1) + log2((F + 1) / count of that opening) plus its other lines (its first line is not paid again).
The chance of a phrase cut after each line is the sum of 2^-cost over the cut sets that cut there, normalised.
No signs. Touches no gated file."""
import math, itertools
S = 20.0
def cost(lines, cuts, pointer):
    M = {}; N = {}; F = {}; c = 0.0; a = 0
    for b in list(cuts) + [len(lines)]:
        ph = tuple(lines[a:b]); nN = sum(N.values()); nF = sum(F.values())
        def line_cost(x, M):
            m = sum(M.values()); v = math.log2((m + 1) / M[x]) if x in M else math.log2(m + 1) + S; M[x] = M.get(x, 0) + 1; return v
        if ph in N:
            c += math.log2((nN + 1) / N[ph]); [M.__setitem__(x, M.get(x, 0) + 1) for x in ph]
        else:
            M1 = dict(M); plain = math.log2(nN + 1) + sum(line_cost(x, M1) for x in ph)
            best, Mb = plain, M1
            if pointer and ph[0] in F:
                M2 = dict(M); M2[ph[0]] = M2.get(ph[0], 0) + 1
                alt = math.log2(nN + 1) + math.log2((nF + 1) / F[ph[0]]) + sum(line_cost(x, M2) for x in ph[1:])
                if alt < best: best, Mb = alt, M2
            c += best; M = Mb
        N[ph] = N.get(ph, 0) + 1; F[ph[0]] = F.get(ph[0], 0) + 1; a = b
    return c
def cut_chances(lines, pointer):
    n = len(lines); tot = 0.0; per = [0.0] * (n - 1); best = None
    for mask in range(1 << (n - 1)):
        cuts = [i + 1 for i in range(n - 1) if mask >> i & 1]; c = cost(lines, cuts, pointer); p = 2.0 ** (-c)
        tot += p
        for i in range(n - 1):
            if mask >> i & 1: per[i] += p
        if best is None or c < best[0]: best = (c, cuts)
    return [x / tot for x in per], best
PATTERNS = {
    "A B C A D E A F G (the opening A returns; no phrase returns)": "ABCADEAFG",
    "A B C D E F G H I (nothing returns)": "ABCDEFGHI",
    "A B A C A D (the opening every two lines)": "ABACAD",
    "A B C A B D A B E (a two-line opening returns)": "ABCABDABE",
    "A B C A B C (a whole phrase returns)": "ABCABC",
}
if __name__ == "__main__":
    for name, pat in PATTERNS.items():
        print(name)
        for ptr in (False, True):
            ch, (c, cuts) = cut_chances(list(pat), ptr)
            best = " | ".join("".join(pat[a:b]) for a, b in zip([0] + cuts, cuts + [len(pat)]))
            print(f"   {'with the opening pointer' if ptr else 'without it              '}: cut chance after each line {' '.join(f'{x:.2f}' for x in ch)}; best {best} ({c:.1f} bits)")
