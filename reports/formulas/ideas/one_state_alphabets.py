"""one_state_alphabets.py: two alphabets held together, in the one listener (made-up tunes only).

Two ways of naming a unit:
  PLACES  a unit is its notes.  It is met again only as it was.
  STEPS   a unit is its steps from note to note.  It is met again wherever the steps come back,
          and the note it starts on is then paid for (evenly over the starts that keep it in range).
A new unit costs the same in both: each note log2 K, and one bit a note for goes on / ends.
So the two differ only in what counts as "met before".

Four listeners, every set of cuts counted:
  places only;  steps only;
  held together for the SONG   (one bit for the choice: half the chance to each alphabet);
  held together for each UNIT  (each unit met again is read by places or by steps, half and half).
A unit of one note has no steps, so by steps it cannot be "met again" (a change must keep more
than it changes).  K and the even halves are stated for the example, not fitted.  No song is opened.
"""
import itertools, math

K = 5


def steps(u):
    return tuple(b - a for a, b in zip(u, u[1:]))


def starts(u):
    """How many starting notes keep this unit's shape in range."""
    lo, hi = min(u) - u[0], max(u) - u[0]
    return sum(1 for x in range(K) if 0 <= x + lo and x + hi < K)


def given(u, s, mode):
    """Chance of hearing u when the stored unit s is met again."""
    if len(u) != len(s):
        return 0.0
    same = 1.0 if u == s else 0.0
    by_steps = (1.0 / starts(s)) if len(s) >= 2 and steps(u) == steps(s) else 0.0
    if mode == "places":
        return same
    if mode == "steps":
        return by_steps if len(s) >= 2 else same
    return 0.5 * same + 0.5 * (by_steps if len(s) >= 2 else same)      # each unit, both held


def chance_units(units, mode):
    store, n, p = {}, 0, 1.0
    for u in units:
        new = (1.0 / (n + 1)) * K ** -len(u) * 0.5 ** len(u)
        pu, best, best_p = new, None, 0.0
        for s, c in store.items():
            ps = (c / (n + 1)) * given(u, s, mode)
            pu += ps
            if ps > best_p:
                best, best_p = s, ps
        p *= pu
        if best is not None and best_p > new:
            store[best] += 1          # met again: its source's count goes up
        else:
            store[u] = store.get(u, 0) + 1
        n += 1
    return p


def table(tune, mode):
    rows = []
    for gaps in itertools.product((0, 1), repeat=len(tune) - 1):
        units, start = [], 0
        for i, g in enumerate(gaps):
            if g:
                units.append(tuple(tune[start:i + 1])); start = i + 1
        units.append(tuple(tune[start:]))
        rows.append((chance_units(units, mode), units))
    z = sum(r[0] for r in rows)
    best = max(rows)
    return z, " | ".join(" ".join(map(str, u)) for u in best[1]), best[0] / z


def show(name, tune):
    zp, bp, cp = table(tune, "places")
    zs, bs, cs = table(tune, "steps")
    zu, bu, cu = table(tune, "unit")
    song = -math.log2(0.5 * zp + 0.5 * zs)
    lp, ls, lu = -math.log2(zp), -math.log2(zs), -math.log2(zu)
    assert song <= min(lp, ls) + 1 + 1e-9
    print("\n%s   tune %s" % (name, " ".join(map(str, tune))))
    print("   places only        %7.3f bits   best cut %s (chance %.2f)" % (lp, bp, cp))
    print("   steps only         %7.3f bits   best cut %s (chance %.2f)" % (ls, bs, cs))
    print("   held for the song  %7.3f bits   chance it gives steps %.2f" % (song, 0.5 * zs / (0.5 * zp + 0.5 * zs)))
    print("   held for each unit %7.3f bits   best cut %s (chance %.2f)" % (lu, bu, cu))


if __name__ == "__main__":
    show("A  moved a step down", [3, 2, 1, 2, 1, 0])
    show("C  as it was", [0, 1, 2, 0, 1, 2])
    show("E  moved, then as it was", [3, 2, 1, 2, 1, 0, 3, 2, 1])
    show("G  as it was, then moved", [0, 1, 2, 0, 1, 2, 1, 2, 3])
    show("H  as it was three times", [0, 1, 2, 0, 1, 2, 0, 1, 2])
    show("D  nothing comes back", [0, 1, 4, 2, 1, 3])
