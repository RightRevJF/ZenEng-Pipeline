"""Research vectors, 26 Dec (the maintainer's ruling of 21:03, item 4): the opening pointer counted TOGETHER with the
bound, on made-up line patterns only. Prices as in opening_pointer_two_levels.py. The bound (test songs' section;
THE_ONE_STATE section 6): what is held open at once may not pass C_hold bits. A heard line is held as a chunk, a
pointer among the line types so far, log2(M + 1) bits; so an open phrase holds the sum of its lines' pointers, and a
phrase whose pointers sum past C_hold cannot be held and must be cut before. C_hold = 17 bits (test songs' rough
figure; the ruling's condition is under about 27) and 27 are both run. Every cut set that keeps the bound is counted
exactly; the cut chance after each line and the best reading are given, without and with the pointer. No signs."""
import math
from opening_pointer_two_levels import cost, PATTERNS
def held_ok(lines, cuts, C):
    M = {}; a = 0
    for b in list(cuts) + [len(lines)]:
        h = 0.0
        for x in lines[a:b]:
            h += math.log2(sum(M.values()) + 1); M[x] = M.get(x, 0) + 1
        if h > C: return False
        a = b
    return True
def cut_chances(lines, pointer, C):
    n = len(lines); tot = 0.0; per = [0.0] * (n - 1); best = None; allowed = 0
    for mask in range(1 << (n - 1)):
        cuts = [i + 1 for i in range(n - 1) if mask >> i & 1]
        if not held_ok(lines, cuts, C): continue
        allowed += 1; c = cost(lines, cuts, pointer); p = 2.0 ** (-c); tot += p
        for i in range(n - 1):
            if mask >> i & 1: per[i] += p
        if best is None or c < best[0] - 1e-12: best = (c, cuts)
    return [x / tot for x in per], best, allowed
if __name__ == "__main__":
    for C in (17.0, 27.0):
        print(f"==== C_hold = {C:.0f} bits")
        for name, pat in PATTERNS.items():
            print(name)
            for ptr in (False, True):
                ch, (c, cuts), k = cut_chances(list(pat), ptr, C)
                best = " | ".join(pat[a:b] for a, b in zip([0] + cuts, cuts + [len(pat)]))
                print(f"   {'with the pointer' if ptr else 'without         '}: {' '.join(f'{x:.2f}' for x in ch)}; best {best} ({c:.1f} bits; {k} cut sets keep the bound)")
