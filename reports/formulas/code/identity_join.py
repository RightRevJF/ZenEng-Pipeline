"""
IDENTITY, the join (formulas window, 16 Dec 2026). Made-up songs only; nothing here is evidence about music.

Every bit of a song's distinct parts is put in one of four bins, by two questions:
  is it found in the world (the other songs)?           common / own
  is it found in the song's other, unlike parts?        bound  / loose
The joined definition is the OWN AND BOUND bin:
  I(x | W) = sum over distinct parts u of [ K(u | W) - K(u | W, the song's other parts) ]
(the information the song's parts share with each other and with no other song).
"""
import random
from identity_rivals import make, stretches, unexplained, canon, walk_line, bits


def bins(song, world):
    """(said once over, common, own loose, OWN AND BOUND) in bits over the song's distinct parts, each bit of matter counted once.
    said once over = sum_t K(u_t | earlier parts): the song's matter with returns and re-uses taken out
    own            = sum_t K(u_t | W, earlier parts): of that, what the world does not have
    own loose      = sum_u K(u | W, all the song's other parts): own matter that lies in one part only
    own and bound  = own - own loose: own matter that lies in two unlike parts or more, counted once"""
    types = list(dict.fromkeys(tuple(canon(tuple(ln))) for ln in song if len(ln)))
    W = set()
    for o in world:
        W |= stretches(o)
    once = own = loose = 0.0
    for i, u in enumerate(types):
        before = stretches(types[:i]) if i else set()
        rest = stretches([t for j, t in enumerate(types) if j != i]) if len(types) > 1 else set()
        once += unexplained(u, before)[0]
        own += unexplained(u, W | before)[0]
        loose += unexplained(u, W | rest)[0]
    return [once, once - own, loose, own - loose]


def floor(song, world, rng, n=20):
    """the same reading with every line's moves shuffled inside the line: what chance alone gives on these toys"""
    tot = 0.0
    for _ in range(n):
        y = []
        memo = {}
        for ln in song:
            if ln not in memo:
                l = list(ln)
                rng.shuffle(l)
                memo[ln] = tuple(l)
            y.append(memo[ln])
        tot += bins(y, world)[3]
    return tot / n


def main():
    songs, extras, derived = make()
    names = list(songs)
    base = [n for n in names if not any(n.startswith(d) for d in derived)]
    org = next(n for n in names if n.startswith("ORGANISM ("))
    clone = next(n for n in names if n.startswith("CLONE"))
    rng = random.Random(7)
    print("IDENTITY, the join: own and bound = the matter a song's unlike parts share with each other and with no other song (made-up songs)\n")
    print(f"{'song':58s} {'said once':>9s} {'common':>7s} {'own,loose':>10s} {'OWN,BOUND':>10s} {'share':>6s} {'chance':>7s}")
    def row(label, x, world):
        b = bins(x, world)
        print(f"{label:58s} {b[0]:9.1f} {b[1]:7.1f} {b[2]:10.1f} {b[3]:10.1f} {b[3] / b[0] if b[0] else 0:6.2f} {floor(x, world, rng):7.1f}")
    for nm in names:
        world = [songs[o] for o in base if o != nm] + extras
        if any(nm.startswith(d) for d in derived):
            row(nm[:40] + " (original unknown)", songs[nm], [songs[o] for o in base if o not in (nm, org)] + extras)
            row(nm[:40] + " (original known)", songs[nm], world)
        else:
            row(nm, songs[nm], world)

    world = [songs[o] for o in base if o != org] + extras
    x = songs[org]
    b0 = bins(x, world)[3]
    print("\nLemma checks on the organism:")
    print(f"  1 no clones   : own and bound {b0:.1f}; once its clone is in the world {bins(x, world + [songs[clone]])[3]:.1f}")
    tag = walk_line(rng, 5)
    tagged_world = [[ln + tag for ln in s] for s in world]
    tagged_x = [ln + tag for ln in x]
    print(f"  2 no recipe   : one five-move tag put on every line of every song: {bins(tagged_x, tagged_world)[3]:.1f} (was {b0:.1f}); "
          f"on this song alone: {bins(tagged_x, world)[3]:.1f} (the tag is {sum(bits(k) for k in tag):.1f} bits)")
    sh = x[:]
    rng.shuffle(sh)
    print(f"  3 arrangement : lines in another order {bins(sh, world)[3]:.1f}; the whole played twice {bins(x + x, world)[3]:.1f}; "
          f"a line of silence added {bins(x + [()], world)[3]:.1f}; a verse and chorus cut {bins(x[4:], world)[3]:.1f}")
    types = list(dict.fromkeys(tuple(canon(tuple(ln))) for ln in x))
    drops = []
    for i in range(len(types)):
        vals = []
        for _ in range(20):
            r = walk_line(rng, len(types[i]))
            vals.append(bins([r if tuple(canon(tuple(ln))) == types[i] else ln for ln in x], world)[3])
        drops.append(sum(vals) / len(vals))
    print("  4 damage      : each distinct line in turn replaced by a random line (mean of 20): " + ", ".join(f"{d:.0f}" for d in drops) + f" (whole: {b0:.0f})")
    print(f"                  every line's moves shuffled inside the line (mean of 20): {floor(x, world, rng):.1f}")


if __name__ == "__main__":
    main()
