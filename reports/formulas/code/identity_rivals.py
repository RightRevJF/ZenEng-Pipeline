"""IDENTITY, four rival definitions of what makes a whole song itself and no other, run on MADE-UP songs only.

coord/ORDER_identity.md (16 Dec 2026). No song is read; nothing here is evidence about music. The toys exist to
check that each definition does what reports/formulas/IDENTITY.md says it does, and to show where the rivals part.

A made-up song is a list of lines; a line is a tuple of moves in scale steps (a transposed line is the same line).
    python3 reports/formulas/code/identity_rivals.py
"""
import math
import random
from collections import Counter

PTR = 3.0          # bits to point at something already stated
MINLEN = 4         # the shortest stretch that counts as "the same thing again" (3 gives chance matches on toys)


def bits(tok):
    """generic price of one move under a fixed lawful walk (not fitted to any song): log2(3) + |k| bits"""
    return math.log2(3) + abs(tok) if isinstance(tok, int) else PTR


def inv(seq):
    return tuple(-k for k in seq)


def canon(seq):
    """a stretch and its mirror (every move turned over) are one thing"""
    return min(seq, inv(seq)) if all(isinstance(k, int) for k in seq) else seq


# ------------------------------------------------------------------ the shared compressor (a small grammar by greed)
def compress(lines):
    """returns (own_law_bits, residual_bits, rules). own law = what the song states twice or more, counted once."""
    lines = [list(ln) for ln in lines]
    rules, nxt = {}, 0
    while True:
        occ = {}
        for li, ln in enumerate(lines):
            for i in range(len(ln)):
                for j in range(i + MINLEN, len(ln) + 1):
                    occ.setdefault(canon(tuple(ln[i:j])), []).append((li, i, j))
        best, best_save = None, 0.0
        for key, places in occ.items():
            places.sort()
            kept, last = [], (-1, -1)
            for li, i, j in places:                      # non-overlapping, left to right
                if li != last[0] or i >= last[1]:
                    kept.append((li, i, j))
                    last = (li, j)
            if len(kept) < 2:
                continue
            cost = sum(bits(t) for t in key)
            save = (len(kept) - 1) * cost - len(kept) * PTR
            if save > best_save + 1e-9:
                best, best_save, best_places = key, save, kept
        if best is None:
            break
        name = f"R{nxt}"
        nxt += 1
        rules[name] = best
        for li, i, j in sorted(best_places, reverse=True):
            lines[li][i:j] = [name]

    def rule_cost(key):
        return sum(bits(t) for t in key)
    own = sum(rule_cost(k) for k in rules.values())
    resid = sum(bits(t) for ln in lines for t in ln if isinstance(t, int))
    pointers = sum(PTR for ln in lines for t in ln if not isinstance(t, int))
    return own, resid, rules, own + resid + pointers


def stretches(lines):
    s = set()
    for ln in lines:
        for i in range(len(ln)):
            for j in range(i + MINLEN, len(ln) + 1):
                s.add(canon(tuple(ln[i:j])))
    return s


def unexplained(line, pool):
    """bits of a line not lying in any stretch (MINLEN moves or more) that is found in the pool.
    A move is explained if ANY found stretch covers it, so a larger pool never explains less
    (the first form took the longest stretch first and let it block shorter ones: fixed 16 Dec)."""
    n, covered = len(line), [False] * len(line)
    for i in range(n):
        for j in range(i + MINLEN, n + 1):
            if canon(tuple(line[i:j])) in pool:
                for t in range(i, j):
                    covered[t] = True
    return sum(bits(k) for k, c in zip(line, covered) if not c), sum(bits(k) for k in line)


# ------------------------------------------------------------------ the four rivals
def r1_own_law(song):
    own, resid, rules, total = compress(song)
    return own, resid


def r2_margin(song, others):
    """bits of the song's matter found in no other song of the reference set, each line type counted once"""
    pool = set()
    for o in others:
        pool |= stretches(o)
    types = list(dict.fromkeys(tuple(canon(tuple(ln))) for ln in song))
    return sum(unexplained(t, pool)[0] for t in types)


def r3_belonging(song, donors):
    """over the song's UNLIKE parts: how much each is explained by the rest, beyond what a foreign line would be"""
    types = list(dict.fromkeys(tuple(canon(tuple(ln))) for ln in song))
    tot, matter = 0.0, 0.0
    for i, u in enumerate(types):
        rest = stretches([t for j, t in enumerate(types) if j != i])
        un, full = unexplained(u, rest)
        own = full - un
        foreign = [d for d in donors if len(d) == len(u)] or donors
        base = sum((lambda r: r[1] - r[0])(unexplained(d, rest)) for d in foreign) / max(len(foreign), 1)
        tot += own - base
        matter += full
    return tot, (tot / matter if matter else 0.0)


def r4_walls(song):
    """partial symmetries (a shift in time, straight or mirrored) and the walls where each one breaks"""
    seq = [k for ln in song for k in ln]
    n = len(seq)
    freq = Counter(seq)
    chance = {1: sum((c / n) ** 2 for c in freq.values()), -1: sum(freq[k] * freq.get(-k, 0) for k in freq) / n ** 2}
    cands = []
    for tau in range(2, n // 2 + 1):
        for sign in (1, -1):
            hold = [seq[t + tau] == sign * seq[t] for t in range(n - tau)]
            m = sum(hold) / len(hold)
            se = math.sqrt(chance[sign] * (1 - chance[sign]) / len(hold))
            if m > chance[sign] + 3 * se:
                cands.append((m, tau, sign, hold))
    cands.sort(key=lambda c: (-c[0], c[1]))                # strongest first; on a tie the shortest shift (the fundamental)
    gens, wall_bits, closure = [], 0.0, set()
    for m, tau, sign, hold in cands:
        runs, i = [], 0                                   # domains: runs of 4 or more held moves
        while i < len(hold):
            if hold[i]:
                j = i
                while j < len(hold) and hold[j]:
                    j += 1
                if j - i >= 4:
                    runs.append((i, j))
                i = j
            else:
                i += 1
        if not runs:
            continue
        dom = set(t for a, b in runs for t in range(a, b))
        if (tau, sign) in closure:                         # a sum or difference of symmetries already taken says nothing new
            continue
        gens.append((tau, sign, dom))
        grew = True
        closure.add((tau, sign))
        while grew:                                        # close under composing two shifts (their signs multiply)
            grew = False
            for (a, sa) in list(closure):
                for (b, sb) in list(closure):
                    for c in (a + b, abs(a - b)):
                        if 0 < c <= n and (c, sa * sb) not in closure:
                            closure.add((c, sa * sb))
                            grew = True
        whole = len(runs) == 1 and runs[0] == (0, len(hold))
        wall_bits += math.log2(2 * n) + (0 if whole else 2 * len(runs) * math.log2(n))
    return wall_bits, len(gens)


# ------------------------------------------------------------------ made-up songs
def walk_line(rng, L=8, wild=False):
    sizes = [0, 1, 1, 1, 2, 2, 3] if not wild else [2, 3, 4, 5, 6, 7, 8]
    return tuple(rng.choice((-1, 1)) * rng.choice(sizes) for _ in range(L))


def vary(rng, line, n=2):
    ln = list(line)
    for i in rng.sample(range(len(ln)), n):
        ln[i] = ln[i] + rng.choice((-2, -1, 1, 2))
    return tuple(ln)


def organism(rng):
    m1, m2, m3 = walk_line(rng, 4), walk_line(rng, 4), walk_line(rng, 4)
    v1, v2 = m1 + m2, m2 + inv(m1)
    c1, c2 = inv(m2) + m3, m3 + m1
    b1 = tuple(reversed(m2)) + inv(m3)
    V, C = [v1, v2], [c1, c2]
    return V + C + V + C + [b1, v1[4:] + c2[:4]] + C + C, (V, C, b1)


def make(seed=20261216):
    rng = random.Random(seed)
    A = walk_line(rng)
    songs = {}
    songs["LOOP (one line, eight times)"] = [A] * 8
    songs["MEDLEY (eight unrelated lines)"] = [walk_line(rng) for _ in range(8)]
    four = [walk_line(rng) for _ in range(4)]
    songs["PAIRS (A A B B C C D D, unrelated)"] = [l for l in four for _ in (0, 1)]
    B = walk_line(rng)
    songs["VARIANTS (one line and seven near copies)"] = [B] + [vary(rng, B) for _ in range(7)]
    org, parts = organism(rng)
    songs["ORGANISM (three seeds, turned and joined)"] = org
    org2, parts2 = organism(rng)
    songs["ORGANISM 2 (the same plan, other seeds)"] = org2
    songs["NOISE (eight wild unrelated lines)"] = [walk_line(rng, wild=True) for _ in range(8)]
    clone = [vary(rng, ln, 1) if i % 5 == 0 else ln for i, ln in enumerate(org)]
    songs["CLONE of ORGANISM (a few notes changed)"] = clone
    chim = list(org)
    f1, f2, f3 = walk_line(rng), walk_line(rng), walk_line(rng)   # three foreign lines, unrelated to each other
    chim[8], chim[9] = f1, f2                              # its bridge replaced
    for i, ln in enumerate(org):
        if ln == org[2]:
            chim[i] = f3                                   # and one chorus line, wherever it is sung
    songs["CHIMERA (ORGANISM with foreign bridge and a chorus line)"] = chim
    pool = [walk_line(rng, 4) for _ in range(5)]            # stock phrases, shared with three other songs
    stock_lines = [pool[i] + pool[j] for i, j in ((0, 1), (2, 3), (1, 4), (3, 0))]
    songs["STOCK (stock phrases in a private order, with returns)"] = [stock_lines[i] for i in (0, 1, 0, 1, 2, 3, 2, 3)]
    extras = [[pool[i] + pool[j] for i, j in pairs] * 2 for pairs in (((0, 2), (1, 3)), ((4, 0), (2, 1)), ((3, 4), (0, 3)))]
    return songs, extras, ("CLONE", "CHIMERA")


def main():
    songs, extras, derived = make()
    names = list(songs)
    base = [n for n in names if not n.startswith(derived)]                    # songs that are not copies of another
    print("Made-up songs only. Bits are generic prices, the same for every song. Nothing here is evidence about music.\n")
    print(f"{'song':58s} {'R1 own law':>10s} {'(loose)':>8s} {'R2 margin':>10s} {'R3 belong':>10s} {'(share)':>8s} {'R4 walls':>9s} {'(syms)':>6s}")
    for nm in names:
        s = songs[nm]
        ref = [songs[o] for o in base if o != nm] + extras                    # the repertoire the song is set against
        donors = [tuple(ln) for o in ref for ln in o]
        own, resid = r1_own_law(s)
        w, g = r4_walls(s)
        b, share = r3_belonging(s, donors)
        print(f"{nm:58s} {own:10.1f} {resid:8.1f} {r2_margin(s, ref):10.1f} {b:10.1f} {share:8.2f} {w:9.1f} {g:6d}")
    org = names[4]
    others = [songs[o] for o in names if o != org] + extras
    print(f"\nR2 is historical: ORGANISM's margin before any copy of it exists is "
          f"{r2_margin(songs[org], [songs[o] for o in base if o != org] + extras):.1f} bits; once its clone is in the repertoire, {r2_margin(songs[org], others):.1f}.")
    s = songs[org]
    print("The whole song played twice over: R1", round(r1_own_law(s + s)[0], 1), "against", round(r1_own_law(s)[0], 1),
          "(matter heard once becomes matter heard twice); R3 share", round(r3_belonging(s + s, [])[1], 2), "against",
          round(r3_belonging(s, [])[1], 2), "; R4", round(r4_walls(s + s)[0], 1), "against", round(r4_walls(s)[0], 1))
    print("Every song is read from its moves, so a transposed copy reads exactly the same under all four.")
    # the clone test in small: push a song up each measure by the cheapest route the measure allows
    rng = random.Random(7)
    print("\nThe clone test in small (20 random starts each, pushed 60 single-move changes uphill on one measure):")
    for label, f in (("R1 own law", lambda sg: r1_own_law(sg)[0]),
                     ("R3 belonging (bits)", lambda sg: r3_belonging(sg, [])[0]),
                     ("R4 walls", lambda sg: r4_walls(sg)[0])):
        ends, starts, gain = [], [], []
        for _ in range(20):
            sg = [walk_line(rng, 6) for _ in range(6)]
            starts.append(sg)
            val = f(sg)
            v0 = val
            for _ in range(60):
                i, j = rng.randrange(6), rng.randrange(6)
                trial = [list(l) for l in sg]
                trial[i][j] = rng.choice((-3, -2, -1, 0, 1, 2, 3))
                trial = [tuple(l) for l in trial]
                v = f(trial)
                if v >= val:
                    sg, val = trial, v
            ends.append(sg)
            gain.append((v0, val))
        types = [len(set(canon(l) for l in sg)) for sg in ends]
        same = same0 = 0
        for a in range(20):
            for b in range(a + 1, 20):
                same += len(stretches(ends[a]) & stretches(ends[b])) > 0
                same0 += len(stretches(starts[a]) & stretches(starts[b])) > 0
        print(f"  {label:20s}: measure {sum(g[0] for g in gain) / 20:6.1f} -> {sum(g[1] for g in gain) / 20:6.1f};  distinct lines left, mean {sum(types) / 20:3.1f} of 6;"
              f"  pairs of songs sharing any 4-move stretch: {same0} of 190 before, {same} after")


if __name__ == "__main__":
    main()
