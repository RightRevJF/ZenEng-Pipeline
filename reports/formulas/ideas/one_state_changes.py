"""one_state_changes.py: a unit met again under a change, in the one listener (made-up tunes only).

Research vectors' trial of 26 Dec (15:39) left two returns that cost alone could not find:
a figure moved a step along the scale, and a line met again with only its last part changed.
Both are changes, which are formulas' to price.  Here the small listener of one_calculation.py
is given them, and every set of cuts is counted.

A unit is one of:
  new                    1/(N+1), then each note log2 K, then one bit a note for goes on / ends
  a unit s met before    count(s)/(N+1), then HOW it is met:
      as it was          chance 1/2
      moved              chance 1/4, then which move, evenly over the moves that keep it in range
      one note changed   chance 1/4, then which note and to what, evenly
K, the three chances and the even choices are stated for the worked example.  They are told,
not fitted, and no song is opened.  The count of s goes up when it is met in any of the three ways.
A change must keep more than it changes (the likeness rule of my earlier pages): without that, a
single note "moved" is any note at all, and the tune where nothing comes back is cut at every note.
The last two tables show that case openly.
"""
import itertools, math

K = 5
P_SAME, P_MOVED, P_ONE = 0.5, 0.25, 0.25
KEEP_MORE = True     # a change must keep more than it changes: a moved unit has at least two notes
                     # (it keeps its steps), and a unit with one note changed has at least three


def chance_given(u, s, changes):
    """Chance of hearing u when the unit s is met again."""
    if len(u) != len(s):
        return 0.0
    p = 0.0
    if u == s:
        p += P_SAME if changes else 1.0
    if not changes:
        return p
    moves = [m for m in range(-(K - 1), K) if m != 0 and all(0 <= x + m < K for x in s)]
    if (len(s) >= 2 or not KEEP_MORE) and moves and any(tuple(x + m for x in s) == u for m in moves):
        p += P_MOVED / len(moves)
    diff = [i for i in range(len(s)) if u[i] != s[i]]
    if (len(s) >= 3 or not KEEP_MORE) and len(diff) == 1:
        p += P_ONE / (len(s) * (K - 1))
    return p


def chance_units(units, changes):
    store, n, p = {}, 0, 1.0
    for u in units:
        pu = (1.0 / (n + 1)) * K ** -len(u) * 0.5 ** len(u)
        best, best_p = None, 0.0
        for s, c in store.items():
            ps = (c / (n + 1)) * chance_given(u, s, changes)
            pu += ps
            if ps > best_p:
                best, best_p = s, ps
        p *= pu
        if best is not None and best_p > (1.0 / (n + 1)) * K ** -len(u) * 0.5 ** len(u):
            store[best] += 1          # met again (in whatever way): its count goes up
        else:
            store[u] = store.get(u, 0) + 1
        n += 1
    return p


def table(tune, changes):
    rows = []
    for gaps in itertools.product((0, 1), repeat=len(tune) - 1):
        units, start = [], 0
        for i, g in enumerate(gaps):
            if g:
                units.append(tuple(tune[start:i + 1])); start = i + 1
        units.append(tuple(tune[start:]))
        rows.append((chance_units(units, changes), gaps, units))
    z = sum(r[0] for r in rows)
    best = max(rows)
    H = -sum((r[0] / z) * math.log2(r[0] / z) for r in rows)
    gap = [sum(r[0] for r in rows if r[1][i]) / z for i in range(len(tune) - 1)]
    return -math.log2(z), best, -math.log2(best[0] / z), H, gap


def show(name, tune):
    print("\n%s   tune %s" % (name, " ".join(map(str, tune))))
    for changes in (False, True):
        full, best, settle, H, gap = table(tune, changes)
        print("   %-18s all cuts %.3f bits; best cut %s (chance %.2f); pending %.3f"
              % ("with the changes:" if changes else "without changes:", full,
                 " | ".join(" ".join(map(str, u)) for u in best[2]), 2 ** -settle, H))
        print("   %-18s chance of a cut at each gap: %s" % ("", " ".join("%.2f" % g for g in gap)))


if __name__ == "__main__":
    # by hand (THE_ONE_STATE.md): 3 2 1 | 2 1 0, the second unit the first moved one step down
    new = lambda n, k: math.log2(n + 1) + k * (math.log2(K) + 1)
    first = new(0, 3)
    moves = [m for m in range(-(K - 1), K) if m != 0 and all(0 <= x + m < K for x in (3, 2, 1))]
    print("by hand: first unit new %.3f bits; met again moved: log2(2/1) + log2 4 + log2 %d = %.3f; the same notes as a new unit %.3f"
          % (first, len(moves), 1 + 2 + math.log2(len(moves)), new(1, 3)))
    show("A  moved a step down", [3, 2, 1, 2, 1, 0])
    show("B  the last note changed", [0, 1, 2, 0, 1, 4])
    show("C  as it was", [0, 1, 2, 0, 1, 2])
    show("D  nothing comes back", [0, 1, 4, 2, 1, 3])
    show("E  moved, then as it was", [3, 2, 1, 2, 1, 0, 3, 2, 1])
    show("F  a step pattern moved twice (2-note units)", [0, 1, 2, 3, 1, 2])
    KEEP_MORE = False
    print("\n--- the same listener when a change may keep nothing (a single note 'moved' is any note) ---")
    show("D  nothing comes back", [0, 1, 4, 2, 1, 3])
    show("A  moved a step down", [3, 2, 1, 2, 1, 0])
