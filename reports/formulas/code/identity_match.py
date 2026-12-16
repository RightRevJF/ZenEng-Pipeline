"""
IDENTITY, the join without a threshold (formulas window, 16 Dec 2026). Made-up songs only; nothing here is evidence about music.

    I(x | W) = the bits a song saves on itself beyond what the world saves on it
             = K(x | W) - sum over parts u of K(u | W, the song's other parts)        (each bit of matter counted once)

estimated by match lengths (the cross-parsing of Ziv and Merhav 1993): a move lying in a stretch of length L that is found
in a pool of N moves costs log2(N) / L bits (one pointer shared over L moves), or its plain price if that is less.
No shortest-stretch constant: the world is larger, so its pointer is dearer and its chance matches are longer; a song has
identity where it quotes itself at greater length than the world quotes it.
"""
import math, random
from identity_rivals import make, canon, bits, walk_line


def subs(lines):
    s = set()
    for ln in lines:
        for i in range(len(ln)):
            for j in range(i + 1, len(ln) + 1):
                s.add(canon(tuple(ln[i:j])))
    return s


def match_len(line, pool):
    """for each move, the length of the longest stretch through it that is found in the pool"""
    n, best = len(line), [0] * len(line)
    for i in range(n):
        for j in range(n, i, -1):
            if canon(tuple(line[i:j])) in pool:
                for t in range(i, j):
                    best[t] = max(best[t], j - i)
                break
    return best


def cost(line, L, N):
    return [min(bits(k), math.log2(max(N, 2)) / l) if l else bits(k) for k, l in zip(line, L)]


def distinct(song):
    return list(dict.fromkeys(tuple(canon(tuple(ln))) for ln in song if len(ln)))


def identity(song, world):
    """returns (I, own loose, matter, mean self match, mean world match)"""
    types = distinct(song)
    wl = [t for s in world for t in distinct(s)]
    W, NW = subs(wl), sum(len(t) for t in wl)
    NS = sum(len(t) for t in types)
    I = loose = matter = 0.0
    a_sum = w_sum = n = 0
    for i, u in enumerate(types):
        lw = match_len(u, W)
        lp = match_len(u, subs(types[:i])) if i else [0] * len(u)
        lr = match_len(u, subs([t for j, t in enumerate(types) if j != i])) if len(types) > 1 else [0] * len(u)
        cw, cp, cr = cost(u, lw, NW), cost(u, lp, NS), cost(u, lr, NS)
        for t, k in enumerate(u):
            before = min(cw[t], cp[t])               # what the move costs given the world and what came before
            after = min(cw[t], cr[t])                # and given the world and all the song's other parts
            I += before - after
            if after >= bits(k) - 1e-9:
                loose += bits(k)
            matter += bits(k)
        a_sum += sum(lr); w_sum += sum(lw); n += len(u)
    return I, loose, matter, a_sum / max(n, 1), w_sum / max(n, 1)


def shuffled(song, rng):
    memo = {}
    out = []
    for ln in song:
        if ln not in memo:
            l = list(ln); rng.shuffle(l); memo[ln] = tuple(l)
        out.append(memo[ln])
    return out


def main():
    songs, extras, derived = make()
    names = list(songs)
    base = [n for n in names if not any(n.startswith(d) for d in derived)]
    org = next(n for n in names if n.startswith("ORGANISM ("))
    clone = next(n for n in names if n.startswith("CLONE"))
    rng = random.Random(11)
    print("IDENTITY by match lengths: the bits a song saves on itself beyond what the world saves on it (made-up songs)\n")
    print(f"{'song':60s} {'I, bits':>8s} {'matter':>7s} {'share':>6s} {'self match':>10s} {'world match':>11s} {'chance I':>9s}")

    def row(label, x, world):
        I, loose, m, a, w = identity(x, world)
        ch = sum(identity(shuffled(x, rng), world)[0] for _ in range(20)) / 20
        print(f"{label:60s} {I:8.1f} {m:7.1f} {I / m if m else 0:6.2f} {a:10.1f} {w:11.1f} {ch:9.1f}")
    for nm in names:
        world = [songs[o] for o in base if o != nm] + extras
        if any(nm.startswith(d) for d in derived):
            row(nm[:38] + " (original unknown)", songs[nm], [songs[o] for o in base if o not in (nm, org)] + extras)
            row(nm[:38] + " (original known)", songs[nm], world)
        else:
            row(nm, songs[nm], world)
    world = [songs[o] for o in base if o != org] + extras
    fresh = [identity([walk_line(rng, wild=True) for _ in range(8)], world)[0] for _ in range(20)]
    print(f"{'twenty fresh noise songs, mean':60s} {sum(fresh) / 20:8.1f}")

    x = songs[org]
    I0 = identity(x, world)[0]
    print("\nChecks on the organism:")
    print(f"  1 no clones   : I {I0:.1f}; once its clone is in the world {identity(x, world + [songs[clone]])[0]:.1f}")
    t_all, t_own = [], []
    for s in range(20):
        r = random.Random(100 + s)
        tag = walk_line(r, 5)
        t_all.append(identity([ln + tag for ln in x], [[ln + tag for ln in sg] for sg in world])[0])
        t_own.append(identity([ln + tag for ln in x], world)[0])
    print(f"  2 no recipe   : one five-move tag on every line of every song (mean of 20 tags): {sum(t_all) / 20:.1f} (was {I0:.1f}); on this song alone: {sum(t_own) / 20:.1f}")
    sh = x[:]
    rng.shuffle(sh)
    print(f"  3 arrangement : lines in another order {identity(sh, world)[0]:.1f}; the whole played twice {identity(x + x, world)[0]:.1f}; "
          f"a line of silence added {identity(x + [()], world)[0]:.1f}; a verse and chorus cut {identity(x[4:], world)[0]:.1f}")
    types = distinct(x)
    drops = []
    for i in range(len(types)):
        vals = [identity([walk_line(rng, len(types[i])) if tuple(canon(tuple(ln))) == types[i] else ln for ln in x], world)[0] for _ in range(20)]
        drops.append(sum(vals) / 20)
    print("  4 damage      : each distinct line in turn replaced by a random line (mean of 20): " + ", ".join(f"{d:.1f}" for d in drops) + f" (whole: {I0:.1f})")
    two = []
    for _ in range(20):
        i, j = rng.sample(range(len(types)), 2)
        two.append(identity([walk_line(rng, len(ln)) if tuple(canon(tuple(ln))) in (types[i], types[j]) else ln for ln in x], world)[0])
    print(f"                  two distinct lines replaced (mean of 20): {sum(two) / 20:.1f}; every line's moves shuffled inside the line (mean of 20): "
          f"{sum(identity(shuffled(x, rng), world)[0] for _ in range(20)) / 20:.1f}")
    print("  5 the world grows: I of the organism as unrelated songs are added to the world: ", end="")
    big = list(world)
    outs = []
    for n in (0, 20, 80, 320):
        while len(big) < len(world) + n:
            big.append([walk_line(rng) for _ in range(8)])
        outs.append(f"+{n}: {identity(x, big)[0]:.1f}")
    print(", ".join(outs))



def averaged():
    """thirty fresh made-up worlds and songs at each motif length: does the reading part the cases once motifs outrun chance matches?"""
    from identity_rivals import inv, vary

    def org(rng, L):
        m1, m2, m3 = [walk_line(rng, L) for _ in range(3)]
        v1, v2, c1, c2 = m1 + m2, m2 + inv(m1), inv(m2) + m3, m3 + m1
        b1 = tuple(reversed(m2)) + inv(m3)
        V, C = [v1, v2], [c1, c2]
        return V + C + V + C + [b1, m2 + m3] + C + C
    print("\nAveraged over 30 fresh made-up worlds (30 unrelated songs each), by motif length: I in bits (share of matter)")
    keys = ("organism", "medley", "pairs", "variants", "loop", "organism, lines shuffled inside", "clone, original known", "chimera")
    print(f"{'motif':>6s} " + " ".join(f"{k[:16]:>16s}" for k in keys) + f" {'self/world match':>17s}")
    for L in (4, 6, 8):
        res = {k: [] for k in keys}
        sm = wm = 0.0
        for s in range(30):
            rng = random.Random(1000 * L + s)
            world = [[walk_line(rng, 2 * L) for _ in range(8)] for _ in range(30)]
            x = org(rng, L)
            r = identity(x, world)
            sm += r[3]; wm += r[4]
            res["organism"].append(r)
            res["medley"].append(identity([walk_line(rng, 2 * L) for _ in range(8)], world))
            four = [walk_line(rng, 2 * L) for _ in range(4)]
            res["pairs"].append(identity([l for l in four for _ in (0, 1)], world))
            B = walk_line(rng, 2 * L)
            res["variants"].append(identity([B] + [vary(rng, B) for _ in range(7)], world))
            res["loop"].append(identity([B] * 8, world))
            res["organism, lines shuffled inside"].append(identity(shuffled(x, rng), world))
            cl = [vary(rng, ln, 1) if i % 5 == 0 else ln for i, ln in enumerate(x)]
            res["clone, original known"].append(identity(cl, world + [x]))
            f = [walk_line(rng, 2 * L) for _ in range(3)]
            ch = list(x)
            ch[8], ch[9] = f[0], f[1]
            ch = [f[2] if ln == x[2] else ln for ln in ch]
            res["chimera"].append(identity(ch, world))
        cells = []
        for k in keys:
            I = sum(v[0] for v in res[k]) / 30
            m = sum(v[2] for v in res[k]) / 30
            cells.append(f"{I:9.1f} ({I / m:4.2f})")
        print(f"{L:6d} " + " ".join(cells) + f" {sm / 30:8.1f} / {wm / 30:4.1f}")


if __name__ == "__main__":
    main()
    averaged()
