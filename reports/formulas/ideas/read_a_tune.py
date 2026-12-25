"""One instrument for the 27th: every reading of formulas' system, taken from one made-up tune in one command.

    python3 read_a_tune.py "1243 4312 1243 4312 3421 2134 1243 4312 3421 2134 3421 2134 1243 4312 1243 1243"
    python3 read_a_tune.py "abcd abce fgfg fgfh abcd abci fgfg fgfd" --range 26 --part --family

A tune is a string of notes, one character each (digits or letters; spaces are ignored), all of one length.
It reads MADE-UP tunes. It opens no song and reads no corpus, and until the order of 27 Dec says otherwise it is
not to be pointed at one. Nothing here is the engine or the exam's module.

What the listener is told: the notes; how many pitches there are to choose from (--range; default: the number the
tune uses); the tempo (--tempo, notes a second; default 2). What it finds: everything printed.
Switches: --part (likeness in part, BUILD_5), --family (near-alike figures share a place), --ones (also try bars
of one note). Every figure on the earlier pages is with the switches off.
"""
import argparse, random, statistics as st
from math import log2
import plain_listener_check as P

def setup(notes, bit, p):
    lo, hi = min(notes), max(notes)
    T = lambda x: tuple(lo + hi - v for v in x)
    P.CH = (("e", P.E), ("t", T), ("b", P.Bk), ("tb", lambda x: T(P.Bk(x))))
    P.FRESH = p * bit

def bars_of(notes, p, phi=0):
    body = notes[phi:]; return [tuple(body[i * p:(i + 1) * p]) for i in range(len(body) // p)]

def paid_carved(notes, bit, p, phi):
    """Paid after each note under one carving; notes outside whole bars are paid raw"""
    setup(notes, bit, p); bb = bars_of(notes, p, phi); r1 = P.run(bb)[1] if bb else []
    cum = [0.0]
    for n in range(1, len(notes) + 1):
        if n <= phi: cum.append(bit * n)
        else:
            k = min((n - phi) // p, len(bb)); cum.append(bit * phi + sum(a[0] for a in r1[:k]) + bit * (n - phi - k * p))
    return cum

def find_bar(notes, bit, lengths, theta=3.0):
    H = [(p, phi) for p in lengths for phi in range(p) if len(notes) - phi >= 2 * p]
    C = {h: paid_carved(notes, bit, *h) for h in H}; N = len(notes); order = sorted(H, key=lambda h: C[h][N])
    mix = -log2(sum(2.0 ** (-C[h][N]) for h in H) / len(H)); commit = None
    for n in range(1, N + 1):
        o = sorted(H, key=lambda h: C[h][n])
        if len(o) > 1 and C[o[1]][n] - C[o[0]][n] >= theta: commit = (n, o[0]); break
    return order, C, mix - C[order[0]][N], commit

def paid_of(bb): return sum(a[0] for a in P.run(bb)[1])

def wins(bb, second=False):
    Ls = P.run(bb)[0].copy() if second else P.L(); out = []
    for i in range(len(bb)):
        v = {}
        for _, vv in Ls.predict(bb, i):
            for y, c in vv.items(): v[y] = v.get(y, 0) + c
        if i > 0 or second:
            if not v: out.append(1.0 / (len(Ls.known) + 1) if bb[i] in Ls.known else 0.0)
            else:
                m = max(v.values()); top = [y for y, c in v.items() if c == m]; out.append(1.0 / len(top) if bb[i] in top else 0.0)
        Ls.hear(bb, i)
    return out

def misled(bb):
    """BUILD_4, section 4d: the bits a first hearing pays because held units voted for something that did not come.
    Bar by bar: what was paid for the vote, less what it would have cost had every wrong vote been withheld.
    Returns (all of it, the part at crossings, bar by bar)."""
    Ls = P.L(); per = []; at_x = 0.0
    for i in range(len(bb)):
        v = {}; tops = []
        for _, vv in Ls.predict(bb, i):
            tops.append(max(vv, key=vv.get))
            for y, c in vv.items(): v[y] = v.get(y, 0) + c
        n = sum(v.values()); N = len(Ls.known); x = bb[i]
        if n == 0: m = 0.0
        elif x in v: m = log2((n + 1) / (v[x] + 1))
        else: m = log2((n + 1) * (N - len(v) + 1)) - log2(N + 1)
        per.append(m); at_x += m if len(set(tops)) > 1 else 0.0
        Ls.hear(bb, i)
    return sum(per), at_x, per

def rest_of(notes, p, phi):
    """IDEA_where_it_rests: sizes are doublings of the note inside the bar (when the bar is 2, 4 or 8 notes) and of the bar above it"""
    body = notes[phi:]; N = len(body); sizes = [z for z in (2, 4) if z < p and p % z == 0]; z = p
    while z <= N: sizes.append(z); z *= 2
    left = lambda n: sum(1 for z in sizes if n % z)
    tot = {}; cnt = {}
    for i, x in enumerate(body): tot[x] = tot.get(x, 0) + left(i + 1); cnt[x] = cnt.get(x, 0) + 1
    rho = {x: tot[x] / cnt[x] for x in tot}; r = min(rho, key=lambda x: (rho[x], x)); mean = sum(tot.values()) / N
    # as taught by every note but the last (JOIN_lines_and_lengths): a one-way listener judges the last note by what came before
    tb = dict(tot); cb = dict(cnt); tb[body[-1]] -= left(N); cb[body[-1]] -= 1
    rb = {x: tb[x] / cb[x] for x in tb if cb[x]}; before = min(rb, key=lambda x: (rb[x], x))
    return r, mean - rho[r], body[-1], rho, before

def read_tune(notes, rng_pitches=None, part=False, family=False, tempo=2.0, ones=False, shuffles=200, show=True, label=str):
    P.PART = part; P.FAMILY = family
    bit = log2(rng_pitches or len(set(notes))); out = {}
    lengths = ((1,) if ones else ()) + (2, 3, 4, 5, 6, 8)
    order, C, told, commit = find_bar(notes, bit, lengths); p, phi = order[0]; N = len(notes)
    setup(notes, bit, p); bb = bars_of(notes, p, phi); nb = len(bb); half = nb // 2
    L1, r1 = P.run(bb); L2, r2 = P.run(bb, start=L1); Lu, ru = P.run(bb, start=L1.used_only())
    paid = sum(a[0] for a in r1); news = sum(a[0] for a in r2); newsu = sum(a[0] for a in ru)
    lu = [a[0] - b[0] for a, b in zip(r1, ru)]; tot = [a[7] + a[8] for a in r1]; fore = []
    for i in range(nb):
        fresh = sum(c[0] for c in P.run(bb, lo=i + 1)[1]) if i < nb - 1 else 0.0
        fore.append(fresh - sum(c[0] for c in r1[i + 1:]))
    vain = sum(t - f for t, f in zip(tot, fore)) / sum(tot)
    def worth(z):
        if nb // z < 2: return None
        rg = random.Random(1); parts = [bb[i:i + z] for i in range(0, nb, z)]; xs = []
        for _ in range(shuffles):
            q = parts[:]; rg.shuffle(q); xs.append(paid_of([b for part_ in q for b in part_]))
        return st.mean(xs) - paid
    W = {z: worth(z) for z in (1, 2, 4)}
    g1 = wins(bb); g2 = wins(bb, True); r, kappa, last, rho, r_before = rest_of(notes, p, phi)
    mis, mis_x, mis_per = misled(bb)
    back = paid_of([P.Bk(b) for b in reversed(bb)])
    ch = P.CH; P.CH = (("e", P.E),); quick = paid_of(bb); P.CH = ch
    sec = N / tempo; dear = max(range(nb), key=lambda i: r1[i][0])
    out = dict(bar=(p, phi), told=told, commit=commit, paid=paid, news=news, learned=paid - news, und=paid - newsu, rote=newsu - news,
               und2=sum(lu[half:]), held=tot[-1], step=tot[-1] - tot[-2] if nb > 1 else 0.0, residue=tot[-1] - L1.held(True)[0], vain=vain,
               depth=max(a[4] for a in r1), X=sum(a[5] for a in r1), W=W, win=st.mean(g1) if g1 else 0.0, win2=st.mean(g2), rest=r, kappa=kappa,
               on=(last == r), back=back, quick=quick - paid, misled=mis, misled_x=mis_x, misled_per=mis_per, rate=(paid + bit * (N - nb * p)) / sec, per=[a[0] for a in r1])
    if show:
        w = lambda v: "n/a" if v is None else "%+.1f" % v
        print("notes %d; pitches to choose from %s (%.2f bits a new note); tempo %.1f notes a second (%.0f seconds)" % (N, rng_pitches or len(set(notes)), bit, tempo, sec))
        print("THE BAR      found: %d notes, the first bar beginning after %d; next cheapest %s at +%.1f bits" % (p, phi, order[1], C[order[1]][N] - C[order[0]][N]))
        print("             not being told costs %.2f bits; %s" % (told, "commits at note %d to %s" % commit if commit else "no carving comes 3 bits clear"))
        print("THE LEDGER   Paid %.2f; News %.2f; Learned %.2f = understood %.2f + rote %.2f" % (paid, news, paid - news, paid - newsu, newsu - news))
        print("             by bar: " + " ".join("%.2f" % a[0] for a in r1))
        print("HELD         at the end %.2f bits; last step %+.2f; residue %.2f; in vain %.2f of all held" % (out['held'], out['step'], out['residue'], vain))
        print("THE NEST     %d deep; crossings %d; misled %.2f bits of Paid, of which %.2f at crossings" % (out['depth'], out['X'], mis, mis_x))
        print("THE REST     %s, taught at %.2f slots; the tune stops on %s (%s); the rest taught before the last note: %s" % (
              label(r), kappa, label(last), "on its rest" if last == r else "off its rest", label(r_before)))
        print("TWO DISTANCES  order worth: bars %s, pairs of bars %s, fours %s | understood in the second half %.2f" % (w(W[1]), w(W[2]), w(W[4]), out['und2']))
        print("THE BUDGET   %.2f bits a second over the tune; dearest bar is bar %d, %.2f bits a second; best guess right %.2f, on a second hearing %.2f" % (
              out['rate'], dear + 1, r1[dear][0] / (p / tempo), out['win'], out['win2']))
        print("NOT RESTED ON  backwards Paid %.2f (%s); what the four changes spare %.1f bits" % (back, "the same" if abs(back - paid) < 0.005 else "dearer" if back > paid else "cheaper", quick - paid))
    P.PART = False; P.FAMILY = False; P.FRESH = 8.0
    return out

def parse(s):
    letters = s.replace(' ', '')
    if all(c.isdigit() for c in letters): return [int(c) for c in letters], str
    code = {c: (ord(c) - 96 if c.islower() else ord(c) - 64 + 26) for c in letters}
    back = {v: k for k, v in code.items()}
    return [code[c] for c in letters], (lambda v: back.get(v, str(v)))

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Read one made-up tune by formulas' system.")
    ap.add_argument("tune"); ap.add_argument("--range", type=int, default=None); ap.add_argument("--tempo", type=float, default=2.0)
    ap.add_argument("--part", action="store_true"); ap.add_argument("--family", action="store_true"); ap.add_argument("--ones", action="store_true")
    a = ap.parse_args(); notes, label = parse(a.tune)
    read_tune(notes, a.range, a.part, a.family, a.tempo, a.ones, label=label)
