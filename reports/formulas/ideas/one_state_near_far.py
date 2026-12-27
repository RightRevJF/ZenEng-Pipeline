"""one_state_near_far.py: a store with a near and a far, counted with the bound and with research vectors'
opening pointer (the maintainer's ruling of 26 Dec 21:03, item 4).  Made-up line patterns only: a letter is a line.
Judging research's generators are not opened.

Prices, as in research vectors' opening_pointer_two_levels.py, so that the counts can be laid side by side:
  a line met before costs log2((M + 1) / count); a new one log2(M + 1) + S, with S = 20 bits for its notes;
  a phrase met before costs log2((N + 1) / count); a new one log2(N + 1) plus its lines;
  the opening pointer (theirs): a new phrase whose first line opened a phrase met before may cost
      log2(N + 1) + log2((F + 1) / count of that opening) plus its other lines.
The bound, as in their opening_pointer_forced.py: a line held open is a pointer of log2(M + 1) bits; an open phrase
whose pointers sum past C_hold cannot be held.

NEAR AND FAR (mine): the same rule, count over (n + 1), kept by each open unit for its own parts.
  Inside the open phrase, with m lines heard in it so far:
     a line already in this phrase (count c) costs   log2((m + 1) / c)                      [near]
     any other line costs                            log2(m + 1) + its price in the song's store   [far]
  The song's store counts a line once for each phrase that drew it from afar.
Nothing is told about music: it is "count over n + 1" applied to the unit's own parts.  It is not on THE_ONE_STATE's
page; this script counts it as a thing to know.  Every cut set that keeps the bound is counted exactly.  No signs.
"""
import math

S = 20.0


def cost(lines, cuts, pointer=False, near=False):
    M, N, F, c, a = {}, {}, {}, 0.0, 0
    for b in list(cuts) + [len(lines)]:
        ph = tuple(lines[a:b]); nN = sum(N.values()); nF = sum(F.values())

        def far(x, M):
            m = sum(M.values())
            v = math.log2((m + 1) / M[x]) if x in M else math.log2(m + 1) + S
            M[x] = M.get(x, 0) + 1
            return v

        def body(xs, M, start):
            """The lines xs of an open phrase that already holds `start` lines' worth (a dict of near counts)."""
            tot, local = 0.0, dict(start)
            for x in xs:
                m = sum(local.values())
                if near and x in local:
                    tot += math.log2((m + 1) / local[x])
                else:
                    tot += (math.log2(m + 1) if near else 0.0) + far(x, M)
                local[x] = local.get(x, 0) + 1
            return tot

        if ph in N:
            c += math.log2((nN + 1) / N[ph])
            for x in (set(ph) if near else ph):
                M[x] = M.get(x, 0) + 1
        else:
            M1 = dict(M); best = math.log2(nN + 1) + body(ph, M1, {}); Mb = M1
            if pointer and ph[0] in F:
                M2 = dict(M); M2[ph[0]] = M2.get(ph[0], 0) + 1
                alt = math.log2(nN + 1) + math.log2((nF + 1) / F[ph[0]]) + body(ph[1:], M2, {ph[0]: 1})
                if alt < best:
                    best, Mb = alt, M2
            c += best; M = Mb
        N[ph] = N.get(ph, 0) + 1; F[ph[0]] = F.get(ph[0], 0) + 1; a = b
    return c


def held_ok(lines, cuts, C):
    if C is None:
        return True
    M, a = {}, 0
    for b in list(cuts) + [len(lines)]:
        h = 0.0
        for x in lines[a:b]:
            h += math.log2(sum(M.values()) + 1); M[x] = M.get(x, 0) + 1
        if h > C:
            return False
        a = b
    return True


def count(lines, C, pointer, near):
    n, tot, per, best = len(lines), 0.0, [0.0] * (len(lines) - 1), None
    for mask in range(1 << (n - 1)):
        cuts = [i + 1 for i in range(n - 1) if mask >> i & 1]
        if not held_ok(lines, cuts, C):
            continue
        c = cost(lines, cuts, pointer, near); p = 2.0 ** -c; tot += p
        for i in range(n - 1):
            if mask >> i & 1:
                per[i] += p
        if best is None or c < best[0] - 1e-12:
            best = (c, cuts)
    return [x / tot for x in per], best, -math.log2(tot)


PATTERNS = [
    ("phrases that begin alike, every four", "ABCDAEFGAHIJ"),
    ("phrases that begin alike, every three", "ABCADEAFG"),
    ("phrases that close on their own opening", "ABCADEDFGHF"),
    ("the same, other lengths", "ABADCDEFGE"),
    ("both: begin alike and close on the opening", "ABCAADEAAFGA"),
    ("a line twice running inside each phrase", "AABCDDEFGGH"),
    ("nothing returns", "ABCDEFGHIJKL"),
    ("a whole phrase returns", "ABCABC"),
]

if __name__ == "__main__":
    # check against research vectors' printed figures (their opening_pointer_forced.txt)
    ch, (c, cuts), _ = count(list("ABCADEAFG"), 17.0, False, False)
    assert abs(c - 158.5) < 0.06 and cuts == [3], (c, cuts)
    ch, (c, cuts), _ = count(list("ABCDAEFGAHIJ"), 17.0, True, False)
    assert abs(c - 227.5) < 0.06 and cuts == [4, 8], (c, cuts)
    print("research vectors' two printed figures are reproduced (158.5 and 227.5 bits)")
    for C in (17.0, None):
        print("\n==== C_hold = %s" % ("17 bits" if C else "no bound"))
        for name, pat in PATTERNS:
            print("%s   %s" % (" ".join(pat), "(" + name + ")"))
            for label, ptr, nr in (("as drafted      ", False, False), ("opening pointer ", True, False),
                                   ("near and far    ", False, True), ("both            ", True, True)):
                ch, (c, cuts), full = count(list(pat), C, ptr, nr)
                best = " | ".join(pat[a:b] for a, b in zip([0] + cuts, cuts + [len(pat)]))
                print("   %s best %-22s %6.1f bits; cut chances %s" % (label, best, c, " ".join("%.2f" % x for x in ch)))
