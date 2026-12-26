"""The line underneath as a second voice that votes (BUILD_9_what_the_under_line_tells.md). Formulas window, 25 Dec 2026.

MADE-UP tunes only (the tunes of bass_line_count.py); it opens no song. No table of chords or of intervals.

BUILD_8 let the under-line save on the tune only through the ratio of two notes sounding at once. Here it is also a
second voice in the sense of BUILD_6: the listener holds which line of the tune sounded over which held note, and
which followed which, and those held pairs vote. A pair votes only as it was (no change is shared between two voices
of different spans). Within a line one voice is heard first; the listener takes whichever order costs less.
  UNDER FIRST  the held note is heard, then the tune's line: the held note now tells of the line over it (together),
               and the line before tells of the held note (the tune leads)
  TUNE FIRST   the tune's line is heard, then the held note: the line tells of the note under it (together),
               and the held note before tells of the line (the under-line leads)
IN ALL = Paid(tune) + Paid(under-line), each voice's new things priced as in BUILD_8.
Under-lines tried: for each way of giving the four kinds of line the same or different notes (15 ways), the notes that
save most by ratio; then the cheapest of the 15 in all.
Run: python3 under_line_votes.py
"""
import random, itertools, statistics as st
from math import log2
import plain_listener_check as P
import read_lines as RL
import held_note_under as H
import bass_line_count as B
import two_voices as V

PLAN, KINDS = B.PLAN, B.KINDS
ID = [("e", P.E)]
def price(x, v, known, fresh):
    n = sum(v.values()); N = len(known)
    p = v[x] / (n + 1) if x in v else (1 / (n + 1)) / (N - len(v) + 1)
    return -log2(p) + (0.0 if x in known else fresh(x))

def both(tb, ub, tfresh, per_note, order="under", votes=True):
    """tb: the tune's lines; ub: the under-line's one-note lines. Returns (paid by line for the tune, for the under-line)"""
    ps = [p for b in tb for p, _ in b]; CHT = RL.changes(min(ps), max(ps), False); us = [p for b in ub for p, _ in b]; CHU = RL.changes(min(us), max(us), False)
    P.PER_NOTE = per_note; P.PART = False; P.FAMILY = False
    LT, LU = P.L(), P.L(); kT, kU = set(), set(); TOG = []; TLEAD = []; ULEAD = []; pt = []; pu = []
    ufresh = lambda x: log2(7)
    try:
        for i in range(len(tb)):
            t, u = tb[i], ub[i]
            P.CH = CHT; vt = V.horizontal(LT, tb, i); P.CH = CHU; vu = V.horizontal(LU, ub, i)
            if order == "under":
                if votes and i: vu = V.pool(vu, V.votes_pairs(TLEAD, tb[i - 1], ID))          # the tune's last line tells of this held note
                cu = price(u, vu, kU, ufresh)
                if votes: vt = V.pool(vt, V.votes_pairs([(b, a) for a, b in TOG], u, ID))      # the held note tells of the line over it
                ct = price(t, vt, kT, tfresh)
            else:
                if votes and i: vt = V.pool(vt, V.votes_pairs(ULEAD, ub[i - 1], ID))          # the last held note tells of this line
                ct = price(t, vt, kT, tfresh)
                if votes: vu = V.pool(vu, V.votes_pairs(TOG, t, ID))                           # the line tells of the note under it
                cu = price(u, vu, kU, ufresh)
            pt.append(ct); pu.append(cu)
            kT |= {r(t) for _, r in CHT}; kU |= {r(u) for _, r in CHU}
            P.CH = CHT; LT.hear(tb, i); P.CH = CHU; LU.hear(ub, i)
            TOG.append((t, u))
            if i: TLEAD.append((tb[i - 1], u)); ULEAD.append((ub[i - 1], t))
        return pt, pu
    finally:
        P.CH = (("e", P.E), ("t", P.T), ("b", P.Bk), ("tb", P.TB)); P.PER_NOTE = None

def partitions(items):
    if not items: yield []; return
    first, rest = items[0], items[1:]
    for p in partitions(rest):
        for i in range(len(p)): yield p[:i] + [[first] + p[i]] + p[i + 1:]
        yield [[first]] + p

def study(K, show=False):
    tb = B.tune_lines(K); pr0, q, m = B.note_prices(K, None); per = log2(q) + log2(m)
    key = {k: tuple((d, float(r)) for d, r in K[k]) for k in KINDS}
    sv = {k: [pr0[key[k]] - B.note_prices(K, {kk: (u if kk == k else None) for kk in KINDS})[0][key[k]] for u in range(7)] for k in KINDS}
    alone = sum(both(tb, [((1, 8.0),)] * 8, lambda x: pr0[x], per, votes=False)[0])
    out = []
    for part in partitions(list(KINDS)):
        best = max(itertools.permutations(range(7), len(part)), key=lambda c: sum(sv[k][c[i]] for i, blk in enumerate(part) for k in blk))
        u = {k: best[i] for i, blk in enumerate(part) for k in blk}; ub = [((u[c] + 1, 8.0),) for c in PLAN]
        pr1 = B.note_prices(K, u)[0]; tf = lambda x: pr1[x]
        a = both(tb, ub, tf, per, votes=False); uf = both(tb, ub, tf, per, "under"); tf_ = both(tb, ub, tf, per, "tune")
        ways = {"apart": sum(a[0]) + sum(a[1]), "under first": sum(uf[0]) + sum(uf[1]), "tune first": sum(tf_[0]) + sum(tf_[1])}
        w = min(ways, key=ways.get)
        out.append(dict(part=sorted(sorted(b) for b in part), u=u, n=len(part), ways=ways, way=w, tot=ways[w], apart=ways["apart"], rows={"apart": a, "under first": uf, "tune first": tf_}))
    return alone, sorted(out, key=lambda o: o["tot"])

if __name__ == "__main__":
    rng = random.Random(11); K, ends = B.make(rng); alone, out = study(K)
    print("-- the tune of BUILD_8 (seed 11): alone %.2f bits" % alone)
    for o in out[:4] + [x for x in out if x["n"] == 4] + [x for x in out if x["n"] == 1]:
        print("   under-line %s (%d note%s): apart %.2f; under first %.2f; tune first %.2f" % ("".join(str(o["u"][c]) for c in PLAN), o["n"], "" if o["n"] == 1 else "s", o["ways"]["apart"], o["ways"]["under first"], o["ways"]["tune first"]))
    o4 = [x for x in out if x["n"] == 4][0]
    for w in ("apart", "under first", "tune first"):
        pt, pu = o4["rows"][w]; print("   four notes, %-11s: tune by line %s | under-line by line %s" % (w, " ".join("%.2f" % x for x in pt), " ".join("%.2f" % x for x in pu)))
    print("\n-- 120 made-up tunes: the cheapest under-line when its pairs vote, against BUILD_8 (pairs silent)")
    res = []
    for s in range(120):
        r = random.Random(5000 + s); K, ends = B.make(r); alone, out = study(K)
        ap = min(out, key=lambda o: o["apart"]); res.append(dict(alone=alone, best=out[0], apart=ap))
    md = st.median
    print("   the tune alone %.1f; cheapest under-line with pairs silent %.1f; with pairs voting %.1f" % (md([x["alone"] for x in res]), md([x["apart"]["apart"] for x in res]), md([x["best"]["tot"] for x in res])))
    for n in range(1, 5): print("   notes in the cheapest under-line: %d in %d tunes (pairs silent: %d)" % (n, sum(1 for x in res if x["best"]["n"] == n), sum(1 for x in res if x["apart"]["n"] == n)))
    print("   the cheapest hearing is: " + "; ".join("%s %d" % (w, sum(1 for x in res if x["best"]["way"] == w)) for w in ("apart", "under first", "tune first")))
    g = [x["apart"]["apart"] - x["best"]["tot"] for x in res]; print("   what the votes are worth: median %.2f bits, most %.2f" % (md(g), max(g)))
    four = [min((o for o in study(B.make(random.Random(5000 + s))[0])[1] if o["n"] == 4), key=lambda o: o["tot"]) for s in range(40)]
    print("   an under-line of four notes (one for each kind), 40 tunes: pairs silent %.1f in all; pairs voting %.1f; the votes are worth %.2f" % (md([o["apart"] for o in four]), md([o["tot"] for o in four]), md([o["apart"] - o["tot"] for o in four])))
