"""one_state_changes2.py: the changes as THE_ONE_STATE now lists them, counted (made-up tunes only).
The reference for the instrument's changes (step 3).  It replaces one_state_changes.py, where "moved" was still a change.

A unit met before (count over N + 1) is met in one of two alphabets, half and half:
   PLACES  its notes;      STEPS  its steps, begun on any note that keeps it in range (the start paid, evenly)
and in one of five ways (THE_ONE_STATE section 7, fixed 26 Dec before any instrument):
   as it was 1/2;  backwards 1/8;  turned over 1/8;  both 1/8;  one note changed 1/8 (which note and to what, evenly).
A change must keep more than it changes: a unit of one note is met again only as it was, by places; backwards,
turned over and by steps need two notes; one note changed needs three.
A new unit: 1 over N + 1, then each note 1/K and a half for goes on / ends.  The count of the unit it came from
goes up when a unit is met again in any way.  K is stated for the example.  Every set of cuts is counted.
No signs, one level.  No song is opened.
"""
import itertools, math

K = 5
WAYS = (("as it was", 0.5), ("backwards", 0.125), ("turned over", 0.125), ("both", 0.125))
P_ONE = 0.125
MIN_REL = 2      # the fewest notes a unit needs to be met again by steps, backwards or turned over.
                 # 2 is the rule as first written and as research vectors matched it on 27 Dec 08:10.
                 # 3 is the stricter reading of "a change must keep more than it changes" (see one_state_nest_changes.py).


def steps(u):
    return tuple(b - a for a, b in zip(u, u[1:]))


def starts(st):
    """How many starting notes keep a unit with these steps in range."""
    pos, lo, hi = 0, 0, 0
    for d in st:
        pos += d; lo, hi = min(lo, pos), max(hi, pos)
    return sum(1 for x in range(K) if 0 <= x + lo and x + hi < K)


def form(s, way):
    """The unit s under a way of meeting it again, as notes (turned over about its first note)."""
    if way == "as it was":
        return s
    if way == "backwards":
        return s[::-1]
    t = tuple(2 * s[0] - x for x in s)
    return t if way == "turned over" else t[::-1]


def given(u, s, changes=True):
    """Chance of hearing u when the stored unit s is met again."""
    if len(u) != len(s):
        return 0.0
    if len(s) < MIN_REL:
        return 1.0 if u == s else 0.0
    ways = WAYS if changes else (("as it was", 1.0),)
    p = 0.0
    for way, pw in ways:
        f = form(s, way)
        if all(0 <= x < K for x in f) and u == f:
            p += 0.5 * pw                                   # by places
        n = starts(steps(f))
        if n and steps(u) == steps(f):
            p += 0.5 * pw / n                               # by steps
    if changes and len(s) >= 3 and sum(1 for a, b in zip(u, s) if a != b) == 1:
        p += P_ONE / (len(s) * (K - 1))                     # one note changed (by places)
    return p


def chance_units(units, changes=True):
    store, n, p = {}, 0, 1.0
    for u in units:
        new = (1.0 / (n + 1)) * K ** -len(u) * 0.5 ** len(u)
        pu, best, best_p = new, None, 0.0
        for s, c in store.items():
            ps = (c / (n + 1)) * given(u, s, changes)
            pu += ps
            if ps > best_p:
                best, best_p = s, ps
        p *= pu
        if best is not None and best_p > new:
            store[best] += 1
        else:
            store[u] = store.get(u, 0) + 1
        n += 1
    return p


def table(tune, changes=True):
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
    gap = [sum(r[0] for r in rows if r[1][i]) / z for i in range(len(tune) - 1)]
    return -math.log2(z), " | ".join(" ".join(map(str, u)) for u in best[2]), best[0] / z, gap


def show(name, tune):
    print("\n%s   tune %s" % (name, " ".join(map(str, tune))))
    for changes in (False, True):
        full, best, ch, gap = table(tune, changes)
        print("   %-22s %7.3f bits; best cut %s (chance %.2f); cut chances %s"
              % ("as it was only:" if not changes else "with the five ways:", full, best, ch, " ".join("%.2f" % g for g in gap)))


if __name__ == "__main__":
    s = (0, 1, 3)
    print("by hand, after 0 1 3 is met once (N = 1, so the pointer is log2(2/1) = 1 bit):")
    for name, u in (("as it was", (0, 1, 3)), ("moved", (1, 2, 4)), ("backwards", (3, 1, 0)), ("turned over, moved", (4, 3, 1)),
                    ("both, moved", (1, 3, 4)), ("one note changed", (0, 1, 4)), ("nothing kept", (4, 0, 2))):
        g = given(u, s)
        new = 1 + 3 * (math.log2(K) + 1)
        print("   %-20s %s  met again: %s; as a new unit %.3f bits" % (name, " ".join(map(str, u)),
              ("%.3f bits" % (1 - math.log2(g))) if g else "not met", new))
    show("A  as it was", [0, 1, 3, 0, 1, 3])
    show("B  moved", [0, 1, 3, 1, 2, 4])
    show("C  backwards", [0, 1, 3, 3, 1, 0])
    show("D  turned over, moved", [0, 1, 3, 4, 3, 1])
    show("E  both, moved", [0, 1, 3, 1, 3, 4])
    show("F  one note changed", [0, 1, 3, 0, 1, 4])
    show("G  nothing comes back", [0, 1, 4, 2, 1, 3])
    show("H  as it was, three times", [0, 1, 3, 0, 1, 3, 0, 1, 3])
