"""one_state_lengths.py: is a note's LENGTH part of what a unit is?  The reference count owed to research vectors (27 Dec).

THE_ONE_STATE section 1 says a note is its pitch, its length and the silence after it.  The page as drafted prices the pitch
and treats the length as a sign only.  Three rules are counted here on made-up units, one level, the cuts given:

  sign    the page as drafted.  A unit is its pitches.  Every note's length is paid through the sign, every time:
          a long note has chance 3/4 at a unit's end and 1/4 inside one.
  inside  the proposal research vectors accepted (their point 3, 27 Dec): a unit is its pitches AND its lengths.
          A new note's length is paid through the sign.  A unit met again brings its lengths; the sign is not paid again.
          Backwards brings the lengths backwards.  "One part changed" counts a length as a part: a unit of n notes has
          2n parts, so one changed pitch costs 1 bit more than on the page as drafted, and one changed length costs
          P_ONE / 2n (two kinds of length here, so one other kind).
  both    NOT PUT FORWARD; counted to see.  A unit met again comes back whole (1/2, as `inside`), by its pitches alone
          with fresh lengths paid through the sign (1/4), or by its lengths alone with fresh pitches (1/4): held together,
          as the two alphabets are.  The 1/2, 1/4, 1/4 are told, and are new.
  both+kept  added 27 Dec 22:xx after a fault found by hand in `both`: there a unit met by its lengths alone adds to
          its source's count and is not kept, so when every line has one rhythm the second line's pitches are never
          stored and its own return is a stranger (18.4 bits where the page as drafted pays 5.5).  Here only a unit that
          comes back WHOLE adds to its source; a unit met in part is a new unit and is kept.  The prices are the same.

Prices and kinds otherwise as one_state_changes2.py, K = 16.  A unit is a tuple of (pitch, length) with length 0 plain,
1 long.  No song is opened.  Nothing here is in the instrument read tonight.
"""
import math
import one_state_changes2 as C2

C2.K = 16
K = C2.K
P_END, P_IN = 0.75, 0.25


def sign(is_long, ends):
    p = P_END if ends else P_IN
    return p if is_long else 1 - p


def signs(L):
    out = 1.0
    for i, x in enumerate(L):
        out *= sign(x, i == len(L) - 1)
    return out


def split(u):
    return tuple(p for p, _ in u), tuple(l for _, l in u)


def whole(u, s):
    """`inside`: chance of hearing u when the stored unit s (pitches and lengths) is met again."""
    (up, ul), (sp, sl) = split(u), split(s)
    if len(up) != len(sp):
        return 0.0
    if len(sp) < C2.MIN_REL:
        return 1.0 if u == s else 0.0
    p = 0.0
    for way, pw in C2.WAYS:
        if ul != (sl[::-1] if way in ("backwards", "both") else sl):
            continue
        f = C2.form(sp, way)
        if all(0 <= x < K for x in f) and up == f:
            p += 0.5 * pw
        n = C2.starts(C2.steps(f))
        if n and C2.steps(up) == C2.steps(f):
            p += 0.5 * pw / n
    if len(sp) >= 3:
        dp = sum(1 for a, b in zip(up, sp) if a != b)
        dl = sum(1 for a, b in zip(ul, sl) if a != b)
        if dp == 1 and dl == 0:
            p += C2.P_ONE / (2 * len(sp) * (K - 1))
        if dp == 0 and dl == 1:
            p += C2.P_ONE / (2 * len(sp))
    return p


def parts(u, s):
    """`both`: the three ways a stored unit can come back: whole, by its pitches alone, by its lengths alone."""
    (up, ul), (sp, sl) = split(u), split(s)
    alone_p = C2.given(up, sp) * signs(ul)
    alone_l = (K ** -len(up)) if ul == sl else 0.0
    return 0.5 * whole(u, s), 0.25 * alone_p + 0.25 * alone_l


def given(u, s, rule):
    (up, ul), (sp, sl) = split(u), split(s)
    if rule == "sign":
        return C2.given(up, sp) * signs(ul)
    if rule == "inside":
        return whole(u, s)
    return sum(parts(u, s))


def bits(units, rule):
    store, n, p = {}, 0, 1.0
    for u in units:
        up, ul = split(u)
        key = up if rule == "sign" else u
        new = (1.0 / (n + 1)) * K ** -len(u) * 0.5 ** len(u) * signs(ul)
        pu, best, best_p = new, None, 0.0
        in_part = 0.0
        for s, c in store.items():
            full = s if rule != "sign" else tuple((x, 0) for x in s)
            ps = (c / (n + 1)) * given(u, full, rule.replace("+kept", ""))
            pu += ps
            if rule == "both+kept":             # only a unit that came back WHOLE adds to its source; one met in part is kept itself
                w, part = parts(u, s)
                ps, in_part = (c / (n + 1)) * w, max(in_part, (c / (n + 1)) * part)
            if ps > best_p:
                best, best_p = s, ps
        p *= pu
        if best is not None and best_p > max(new, in_part):
            store[best] += 1
        else:
            store[key] = store.get(key, 0) + 1
        n += 1
    return -math.log2(p)


def unit(pitches, lengths):
    return tuple(zip(pitches, lengths))


A = unit((0, 4, 1, 6), (0, 0, 0, 1))
ROWS = (
    ("the same pitches, the same lengths", unit((0, 4, 1, 6), (0, 0, 0, 1))),
    ("the same pitches, the last note shortened", unit((0, 4, 1, 6), (0, 0, 0, 0))),
    ("the same pitches, another rhythm (two lengths changed)", unit((0, 4, 1, 6), (1, 0, 0, 0))),
    ("the same rhythm, other pitches", unit((3, 3, 9, 2), (0, 0, 0, 1))),
    ("one pitch changed, the same lengths", unit((0, 4, 1, 9), (0, 0, 0, 1))),
    ("moved up two, the same lengths", unit((2, 6, 3, 8), (0, 0, 0, 1))),
    ("backwards, the lengths backwards", unit((6, 1, 4, 0), (1, 0, 0, 0))),
    ("a stranger in every part", unit((3, 3, 9, 2), (0, 1, 0, 0))),
)

if __name__ == "__main__":
    print("The first unit is 0 4 1 6 with its last note long.  Bits paid for the second unit, by rule:\n")
    print("%-56s %7s %7s %7s" % ("the second unit", "sign", "inside", "both"))
    for name, x in ROWS:
        print("%-56s %7.2f %7.2f %7.2f" % ((name,) + tuple(bits([A, x], r) - bits([A], r) for r in ("sign", "inside", "both"))))
    r = (0, 0, 0, 1)
    X1, X2, X3 = unit((0, 4, 1, 6), r), unit((3, 3, 9, 2), r), unit((7, 2, 8, 8), r)
    print("\nLines that all have one rhythm (the last note long).  Bits paid for each line in turn, and in all:")
    for name, seq in (("X1 X2 X1 X2", [X1, X2, X1, X2]), ("X1 X2 X3 X2", [X1, X2, X3, X2])):
        print("   " + name)
        for rule in ("sign", "inside", "both", "both+kept"):
            tot = [bits(seq[:i], rule) for i in range(len(seq) + 1)]
            print("      %-10s %s   in all %.2f" % (rule, "  ".join("%6.2f" % (b - a) for a, b in zip(tot, tot[1:])), tot[-1]))
    print("\nThe first unit alone: %s" % "  ".join("%s %.2f" % (r, bits([A], r)) for r in ("sign", "inside", "both")))
    # the chances given to everything that could be heard as a second unit of four notes, summed
    import itertools
    for r in ("sign", "inside", "both"):
        tot = 0.0
        base = 2.0 ** -bits([A], r)
        for ps in itertools.product(range(K), repeat=4):
            for ls in itertools.product((0, 1), repeat=4):
                tot += 2.0 ** -bits([A, unit(ps, ls)], r) / base
        print("%-7s chance given to all second units of four notes: %.4f" % (r, tot))
