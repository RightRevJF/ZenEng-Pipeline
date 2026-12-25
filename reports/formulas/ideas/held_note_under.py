"""A held note under a whole tune (BUILD_7_the_note_underneath.md). Formulas window, 25 Dec 2026: harmony, third step.

MADE-UP tunes only, drawn here by a stated rule and seed; it opens no song. No table of chords or of intervals.

The frame: one relation (3:2) repeated six times and folded into the octave: seven notes. A tune is eight lines of
seven notes, a stepwise walk on ten places of the frame, each line ending on a chosen place with a long note.
A held note is one note of the frame, an octave below the tune's lowest octave, sounding under the whole tune.
With it sounding, a note of the tune may be said by its place (log2 q bits, q = the pitches the tune uses) or by its
ratio to the held note (log2 a + log2 b, IDEA_two_as_one), whichever is less.
  SAVED(u) = the bits the held note u saves, summed over the tune's notes.
The cheapest held note is the u that saves most. It is set beside the tune's REST (IDEA_where_it_rests: the place that
leaves least open, as read_lines.rest_of gives it) and beside the tune's most-sounded note.
Run: python3 held_note_under.py
"""
import random, statistics as st
from math import log2
from fractions import Fraction as Fr
import two_as_one as TA
import read_lines as RL

G = Fr(3, 2)
def fold(r):
    while r >= 2: r /= 2
    return r
CHAIN = [fold(G ** k) for k in range(7)]                 # the order the frame is made in: link 0 is where it starts
FRAME = sorted(CHAIN)                                    # the seven notes, low to high
LINK = {FRAME.index(r): k for k, r in enumerate(CHAIN)}  # place in the octave -> which link of the chain
def pitch(d): return FRAME[d % 7] * Fr(2) ** (d // 7)
def walk(rng, end, n=7):
    while True:
        d = rng.randrange(1, 9); ds = [d]
        for _ in range(n - 1): d = min(9, max(0, d + rng.choice((-1, 1, -1, 1, -2, 2, 0)))); ds.append(d)
        if ds[-1] % 7 == end % 7: return ds
def tune(rng, end, plan="ABACABAD", long_mid=None):
    K = {}
    for k in sorted(set(plan)):
        w = walk(rng, end); rh = [1, 1, 1, 1, 1, 1, 2]
        if long_mid is not None:                         # a long note mid-line on another place, the end short
            w[3] = long_mid + (7 if w[3] >= 7 and long_mid + 7 <= 9 else 0); rh = [1, 1, 1, 2, 1, 1, 1]
        K[k] = list(zip(w, rh))
    return [K[c] for c in plan]

_one = {}
def one(x, u):
    r = x / u
    if r not in _one: _one[r] = TA.one(TA.cents(r))
    return _one[r]
def saved(lines, u, q=None):
    q = q or len({d for ln in lines for d, _ in ln}); place = log2(q); s = 0.0; n1 = 0
    for ln in lines:
        for d, _ in ln:
            o, _r = one(pitch(d), u)
            if o < place: s += place - o; n1 += 1
    return s, n1, place
def rest_class(lines):
    ds = sorted({d for ln in lines for d, _ in ln}); pl = {d: i + 1 for i, d in enumerate(ds)}
    bb = [tuple((pl[d], float(r)) for d, r in ln) for ln in lines]
    r, kappa, last = RL.rest_of(bb, True); return ds[r - 1] % 7
def most_sounded(lines, by_length=False):
    c = {}
    for ln in lines:
        for d, r in ln: c[d % 7] = c.get(d % 7, 0) + (r if by_length else 1)
    return max(sorted(c), key=lambda k: c[k])
def cheapest(lines):
    S = {c: saved(lines, FRAME[c] / 2) for c in range(7)}
    best = max(sorted(S), key=lambda c: S[c][0]); return best, S

def fifth_below(c):   # the place whose note is one link earlier in the chain (the note a 3:2 below, octaves apart)
    k = LINK[c]; return None if k == 0 else FRAME.index(CHAIN[k - 1])

if __name__ == "__main__":
    print("the frame, low to high: " + "  ".join("%s" % r for r in FRAME))
    print("as links of the chain (3:2 repeated): " + "  ".join("place %d = link %d" % (c, LINK[c]) for c in range(7)))
    rng = random.Random(7); ex = tune(rng, 0)
    q = len({d for ln in ex for d, _ in ln})
    print("\n-- one made-up line, by hand: places %s; q = %d pitches in the tune, so a place costs %.2f bits" % (" ".join(str(d) for d, _ in ex[0]), q, log2(q)))
    for c in (0, FRAME.index(CHAIN[1])):
        u = FRAME[c] / 2
        print("   held note: place %d of the frame, an octave below (%s)" % (c, u))
        for d, _ in ex[0]:
            o, r = one(pitch(d), u); print("      tune note place %d (%s): %d:%d, as one %.2f, by place %.2f -> %.2f" % (d, pitch(d), r[0], r[1], o, log2(q), min(o, log2(q))))
        print("      the line: %.2f bits by place alone; %.2f with the held note; saved %.2f" % (7 * log2(q), 7 * log2(q) - saved([ex[0]], u, q)[0], saved([ex[0]], u, q)[0]))
    for nm, kw in (("lines end long on one place; the walk between is free", {}), ("no line returns (eight fresh lines), ends as before", {"plan": "ABCDEFGH"}),
                   ("a long note mid-line on the place four above the end's; the end short", {"mid": 4})):
        hit = {"rest": 0, "fifth below the rest": 0, "most sounded (by count)": 0, "most sounded (by length)": 0, "the lines' end": 0, "fifth below the end": 0}; sv = []; sh = []; n = 0; rest_is_end = 0; fr = []
        for e in range(7):
            for s in range(30):
                r = random.Random(1000 * e + s)
                L = tune(r, e, plan=kw.get("plan", "ABACABAD"), long_mid=((e + kw["mid"]) % 7 if "mid" in kw else None))
                b, S = cheapest(L); rc = rest_class(L); n += 1
                hit["rest"] += b == rc; hit["fifth below the rest"] += b == fifth_below(rc); hit["most sounded (by count)"] += b == most_sounded(L)
                hit["most sounded (by length)"] += b == most_sounded(L, True); hit["the lines' end"] += b == e; hit["fifth below the end"] += b == fifth_below(e); rest_is_end += rc == e
                sv.append(S[b][0]); sh.append(S[b][0] / (56 * S[b][2]))
                plan = kw.get("plan", "ABACABAD"); first = [L[i] for i in range(8) if plan.index(plan[i]) == i]
                fr.append(saved(first, FRAME[b] / 2, len({d for ln in L for d, _ in ln}))[0])
        print("\n-- %s (%d tunes)" % (nm, n))
        print("   the rest is the lines' end place in %d of %d" % (rest_is_end, n))
        print("   the cheapest held note is: " + "; ".join("%s %d" % (k, v) for k, v in hit.items()))
        print("   it saves a median %.1f bits, %.0f%% of the tune's price by place; on the lines heard for the first time alone, %.1f bits" % (st.median(sv), 100 * st.median(sh), st.median(fr)))
    print("\n-- which notes of the tune a held note can be one thing with (q = 10): its own place, and the place one link on")
    u = FRAME[0] / 2
    for d in range(0, 10): o, r = one(pitch(d), u); print("   under place 0, tune place %d: %d:%d %.2f %s" % (d, r[0], r[1], o, "one" if o < log2(10) else "two"))
