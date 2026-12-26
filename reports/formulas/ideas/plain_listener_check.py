"""Arithmetic check for BUILD_the_ledger.md (formulas window, ORDER_the_reading rule 13, Job B).

A check of the page's hand sums on made-up tunes only. It opens no song, reads no corpus, and is not part of the
engine or of the exam's module. Run: python3 plain_listener_check.py

The plain listener: told the notes and the bar; it comes with four changes (as it was, turned over, backwards,
both), sizes in doublings of the bar, and room for CAP kinds of thing at each size. Everything else it finds.
"""
from math import log2, comb
E = lambda x: x
T = lambda x: tuple(5 - p for p in x)
Bk = lambda x: tuple(reversed(x))
TB = lambda x: T(Bk(x))
CH = (("e", E), ("t", T), ("b", Bk), ("tb", TB))
SIZES = (16, 8, 4, 2)
FRESH = 8.0
PER_NOTE = None   # set to a price per note when units may differ in length (read_lines.py); None leaves FRESH as the price of any new figure
def price_new(x): return PER_NOTE * len(x) if PER_NOTE else FRESH
CAP = 4
PART = False   # likeness in part (BUILD_5): off by default, so every earlier page's figures stand
FAMILY = False # with PART: near-alike figures share a place in the room (BUILD_5, section 6)
JUNK = None    # what a change gives when it cannot be made (read_lines.py: a move out of the tune's span); never a name, never a known thing

class L:
    def __init__(s):
        s.figs = []            # one representative per orbit
        s.known = set()        # every bar that can be had from a held figure by a change
        s.tab = {z: [] for z in SIZES}   # completed units, every occurrence
        s.used = set()
        s.alt = 0; s.heard = 0; s.figprice = {}; s.head = {}
    def copy(s):
        n = L(); n.used = set(s.used); n.alt = s.alt; n.heard = s.heard; n.figprice = dict(s.figprice); n.head = dict(s.head); n.figs = list(s.figs); n.known = set(s.known); n.tab = {z: list(v) for z, v in s.tab.items()}; return n
    def predict(s, bars, i):
        """returns (size used or 0, votes dict, n, live sizes with their top votes)"""
        live = []
        for z in SIZES:
            j = i % z
            if j == 0: continue
            pre = tuple(bars[i - j:i]); votes = {}
            seen = set()
            for k, U in enumerate(s.tab[z]):
                for name, r in CH:
                    if tuple(r(b) for b in U[:j]) == pre:
                        y = r(U[j])
                        if (k, y) in seen: continue
                        seen.add((k, y)); votes[y] = votes.get(y, 0) + 1
            if votes: live.append((z, votes))
        return live
    def hear(s, bars, i, lo=0):
        x = bars[i]; live = s.predict(bars, i); N = len(s.known)
        for z in SIZES:
            j = i % z
            if j == 0: continue
            pre = tuple(bars[i - j:i])
            for U in s.tab[z]:
                for name, r in CH:
                    if tuple(r(b) for b in U[:j]) == pre and r(U[j]) == x: s.used.add((z, s.key(U)))
        votes = {}
        for _, v in live:
            for y, c in v.items(): votes[y] = votes.get(y, 0) + c
        n = sum(votes.values()); z = live[0][0] if live else 0
        if x in votes: p = votes[x] / (n + 1)
        else: p = (1 / (n + 1)) / (N - len(votes) + 1)
        cost = -log2(p); new = x not in s.known
        if not new: s.used.add(("fig", s.key((x,))))
        if PART:
            # a new bar is paid for the cheapest way it can be said: raw, or as a known bar with k notes changed.
            # Being ready for a change has its own price: the chance of one is (changes so far + 1) / (bars so far + 2).
            pi = (s.alt + 1) / (s.heard + 2); keep = (1 / (n + 1)) / (N - len(votes) + 1); q = 2 ** (price_new(x) / len(x))
            price = price_new(x); changed = False; base = None
            if not new: cost += -log2(1 - pi)
            else:
                best = -log2(keep) - log2(1 - pi) + price_new(x)
                for y in s.known:
                    k = sum(1 for u, w in zip(y, x) if u != w)
                    if len(y) != len(x) or k == 0 or 2 * k >= len(x): continue      # alike = more notes the same than changed
                    edit = log2(comb(len(x), k)) + k * log2(max(q - 1, 1))
                    c = -log2(votes[y] / (n + 1) if y in votes else keep) - log2(pi) + edit
                    if c < best: best = c; changed = True; base = y; price = min(price_new(x), log2(max(N, 1)) + edit)
                cost = best
            s.heard += 1; s.alt += 1 if changed else 0
            if new:
                s.figs.append(x); s.figprice[x] = price
                bf = next((f for f in s.figs if base is not None and s.key((f,)) == s.key((base,))), None)
                s.head[x] = s.head.get(bf, bf) if bf is not None else x
                s.known.update(r(x) for _, r in CH); s.known.discard(JUNK)
        elif new:
            cost += price_new(x); s.figs.append(x)
            s.known.update(r(x) for _, r in CH); s.known.discard(JUNK)
        tops = [max(v, key=v.get) for _, v in live]
        cross = len(set(tops)) > 1
        for zz in SIZES:
            if (i + 1) % zz == 0 and i + 1 - zz >= lo:
                s.tab[zz].append(tuple(bars[i + 1 - zz:i + 1]))
        s.trimfigs()
        for zz in reversed(SIZES): s.trim(zz)
        s.cascade()
        return cost, z, n, dict(votes), len(live), cross, new
    def key(s, U): return min(im for im in (tuple(r(b) for b in U) for _, r in CH) if JUNK not in im)
    def trim(s, z):
        reps = {}
        for k, U in enumerate(s.tab[z]): reps.setdefault(s.key(U), []).append(k)
        while len(reps) > CAP:
            drop = min(reps, key=lambda q: (len(reps[q]), reps[q][0]))
            s.tab[z] = [U for U in s.tab[z] if s.key(U) != drop]
            reps = {}
            for k, U in enumerate(s.tab[z]): reps.setdefault(s.key(U), []).append(k)
    def trimfigs(s):
        if PART and FAMILY:
            use = lambda f: sum(1 for U in s.tab[2] for b in U if s.key((b,)) == s.key((f,)))
            fam = lambda: {h: [f for f in s.figs if s.head.get(f, f) == h] for h in dict.fromkeys(s.head.get(f, f) for f in s.figs)}
            F = fam()
            while len(F) > CAP:                                   # the room counts families
                h = min(F, key=lambda h: (sum(use(f) for f in F[h]), min(s.figs.index(f) for f in F[h])))
                for f in F[h]: s.figs.remove(f)
                F = fam()
            for h, mem in F.items():                              # and a family holds at most CAP forms
                while len(mem) > CAP:
                    d = min((f for f in mem if f != h), key=lambda f: (use(f), s.figs.index(f)))
                    mem.remove(d); s.figs.remove(d)
            s.known = set(r(f) for f in s.figs for _, r in CH) - {JUNK}
            return
        while len(s.figs) > CAP:
            use = {f: sum(1 for U in s.tab[2] for b in U if s.key((b,)) == s.key((f,))) for f in s.figs}
            drop = min(s.figs, key=lambda f: (use[f], s.figs.index(f)))
            s.figs.remove(drop)
            s.known = set(r(f) for f in s.figs for _, r in CH) - {JUNK}
    def open_bits(s, i_heard):
        """pointers to the closed parts of the units still open after i_heard bars (the binary parts of the count)"""
        rem = i_heard % SIZES[0]; bits = 0.0
        for z in SIZES[1:] + (1,):
            if rem >= z:
                rem -= z
                if z == 1: bits += log2(max(len(s.known), 1))
                else:
                    m = len(set(s.key(U) for U in s.tab[z])); bits += log2(max(4 * m, 1))
        return bits
    def used_only(s):
        """a copy that keeps only what foretold rightly at least once in the hearing, with the parts those things are made of"""
        n = s.copy(); need = set(s.used)
        for z in SIZES:                                   # 16 down to 2: a used thing needs its halves
            for U in s.tab[z]:
                if (z, s.key(U)) in need and z > 2:
                    h = z // 2; need.add((h, s.key(U[:h]))); need.add((h, s.key(U[h:])))
        n.figs = [f for f in s.figs if ("fig", s.key((f,))) in s.used]
        n.known = set(r(f) for f in n.figs for _, r in CH) - {JUNK}
        for z in SIZES: n.tab[z] = [U for U in s.tab[z] if (z, s.key(U)) in need]
        n.cascade(); return n
    def cascade(s):
        """a unit can be kept only while everything it is made of is kept"""
        changed = True
        while changed:
            changed = False
            for z in reversed(SIZES):                     # 2, 4, 8, 16
                keep = []
                for U in s.tab[z]:
                    if z == 2: ok = all(b in s.known for b in U)
                    else:
                        h = z // 2; lower = set(s.key(V) for V in s.tab[h])
                        ok = s.key(U[:h]) in lower and s.key(U[h:]) in lower
                    if ok: keep.append(U)
                    else: changed = True
                s.tab[z] = keep
    def held(s, only_used=False):
        figs = [f for f in s.figs if not only_used or ("fig", s.key((f,))) in s.used]
        bits = sum(s.figprice.get(f, price_new(f)) for f in figs) if PART else sum(price_new(f) for f in figs); detail = {"figures": bits}
        lower = 4 * len(figs)
        need = set(s.used)
        if only_used:
            for z in SIZES:                       # 16 down to 2: a used thing needs its halves
                for U in s.tab[z]:
                    if (z, s.key(U)) in need and z > 2:
                        h = z // 2; need.add((h, s.key(U[:h]))); need.add((h, s.key(U[h:])))
        for z in reversed(SIZES):
            reps = {}
            for U in s.tab[z]:
                if only_used and (z, s.key(U)) not in need: continue
                key = s.key(U)
                reps[key] = reps.get(key, 0) + 1
            m = len(reps)
            b = sum(2 * log2(max(lower, 1)) for c in reps.values()) if m else 0.0
            detail[z] = (m, round(b, 2)); bits += b
            lower = 4 * m if m else lower
        return bits, detail

def run(bars, start=None, lo=0):
    Ls = start.copy() if start else L(); rows = []
    for i in range(lo, len(bars)):
        rows.append(Ls.hear(bars, i, lo) + (Ls.held()[0], Ls.open_bits(i + 1)))
    return Ls, rows

if __name__ == "__main__":
    import random
    G = (1, 2, 4, 3); Tt, B, R = T(G), Bk(G), TB(G); H = (1, 1, 2, 4)
    nm = {G: "G", Tt: "T", B: "B", R: "R", H: "H"}
    A = [G, Tt]; C = [B, R]
    song = A + A + C + A + C + C + A + [G, G]
    tunes = {"song": song, "ends on A": A + A + C + A + C + C + A + A, "ends on C": A + A + C + A + C + C + A + C,
             "stranger": A + A + C + A + [H, R] + C + A + [G, G], "loop": [G] * 16,
             "song backwards": [Bk(x) for x in reversed(song)]}
    random.seed(3); tunes["coin"] = [tuple(random.randint(1, 4) for _ in range(4)) for _ in range(16)]
    BAR = 2.0   # seconds
    for name, bb in tunes.items():
        L1, r1 = run(bb); L2, r2 = run(bb, start=L1)
        paid = sum(a[0] for a in r1); news = sum(a[0] for a in r2); fore = []
        for i, a in enumerate(r1):
            fresh = sum(c[0] for c in run(bb, lo=i + 1)[1]) if i < 15 else 0.0
            fore.append(fresh - sum(c[0] for c in r1[i + 1:]))
        tot = [a[7] + a[8] for a in r1]; lam = [a[0] - b[0] for a, b in zip(r1, r2)]
        live = sum(a[4] for a in r1); raw = sum(sum(1 for z in SIZES if i % z) - a[4] for i, a in enumerate(r1))
        vain = sum(t - f for t, f in zip(tot, fore))
        print("== %s: %s" % (name, " ".join(nm.get(x, "?") for x in bb)))
        if name == "song":
            print("bar heard votes paid again learned Held Foretold in-vain depth")
            for i, (a, b) in enumerate(zip(r1, r2)):
                v = " ".join("%sx%d" % (nm[y], c) for y, c in a[3].items()) or "-"
                print("%2d %s [%s] %.2f %.2f %.2f %.2f %.2f %.2f %d%s" % (i + 1, nm[bb[i]], v, a[0], b[0], lam[i], tot[i],
                      fore[i], tot[i] - fore[i], a[4], " crossing" if a[5] else ""))
        print("Paid %.2f  News %.2f  Learned %.2f (second half %.2f, last line %.2f)  Spared %.2f"
              % (paid, news, paid - news, sum(lam[8:]), sum(lam[14:]), 8 * 16 - paid))
        print("Held at the end %.2f (peak %.2f, last step %+.2f), residue %.2f" % (tot[-1], max(tot), tot[-1] - tot[-2], tot[-1] - L1.held(True)[0]))
        print("depth at most %d, crossings %d, live %.0f slot-s, raw %.0f slot-s, in vain %.0f bit-s (share %.2f)"
              % (max(a[4] for a in r1), sum(a[5] for a in r1), BAR * live, BAR * raw, BAR * vain, vain / sum(tot)))
