"""The instrument for tunes with lengths and silences, whose line ends are given (told, or found by research
vectors' listener). A join with research vectors for the 27th. MADE-UP tunes only; it opens no song.

A tune is a list of lines; a line is its notes, each "pitch:length" in beats (":length" may be left off for 1), and
the silence after it in beats after a "~":

    python3 read_lines.py "6 7 5:2 | 5 6 4:2 | 4 5 3:2 | 4 3 ~2 | 7 8 6:2 | 5 6 4:2 | 4 5 3:2 | 3 2 ~2" --range 8 --moves

What changes from read_a_tune.py, and nothing else does:
  - the unit is the LINE as given, of any number of notes, where read_a_tune finds a bar of equal notes;
  - a note is its pitch AND its length, so two lines are one figure only if their rhythm agrees too;
  - a new note costs log2(pitches) + log2(the lengths the tune uses);
  - --moves adds the fifth change of IDEA_the_place: the same figure moved along the scale. It is not free in the way
    the four are: every place it could be moved to is one more thing the listener knows, so an unforetold move pays for
    which place;
  - the rest weights each note by how long it lasts.
Switches --part and --family are as in read_a_tune.py. Told: the notes, their lengths, the silences, the line ends,
the number of pitches (--range) and the tempo (--bpm).
"""
import argparse, random, statistics as st
from math import log2
import plain_listener_check as P

JUNK = ((10 ** 9, 0.0),)

def changes(lo, hi, moves):
    T = lambda x: tuple((lo + hi - p, d) for p, d in x)
    base = (("e", P.E), ("t", T), ("b", P.Bk), ("tb", lambda x: T(P.Bk(x))))
    if not moves: return base
    def moved(r, s):
        def f(x):
            if x == JUNK: return JUNK
            y = tuple((p + s, d) for p, d in r(x))
            return y if all(lo <= p <= hi for p, _ in y) else JUNK
        return f
    return tuple(("%s%+d" % (n, s), moved(r, s)) for n, r in base for s in range(-(hi - lo), hi - lo + 1))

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

def rest_of(bb, before_last=False):
    """the place that leaves least open, each note weighted by its length; with before_last, as taught by every note
    but the tune's last (a one-way listener can judge where the tune stops only against what it was taught before)"""
    n = len(bb); sizes = []; z = 1
    while z <= n: sizes.append(z); z *= 2
    tot = {}; wt = {}; allw = 0.0; allo = 0.0
    for k, ln in enumerate(bb, 1):
        for j, (p, d) in enumerate(ln):
            if before_last and k == n and j == len(ln) - 1: continue
            o = len(sizes) if j < len(ln) - 1 else sum(1 for z in sizes if k % z)
            tot[p] = tot.get(p, 0) + d * o; wt[p] = wt.get(p, 0) + d; allw += d; allo += d * o
    rho = {p: tot[p] / wt[p] for p in tot}; r = min(rho, key=lambda p: (rho[p], p))
    return r, allo / allw - rho[r], bb[-1][-1][0]

def read_lines(song, rng_pitches=None, moves=False, part=False, family=False, bpm=120.0, shuffles=200, show=True, lean=False):
    """song: a list of (notes, silence after), notes = [(length in beats, pitch as a step)]: research vectors' own form.
    lean (for wrapper_formulas.py): the ledger, what is held and the rest only; no shuffles, so no chance is used"""
    bb = [tuple((p, float(d)) for d, p in notes) for notes, _ in song]; sil = [r for _, r in song]
    pitches = [p for ln in bb for p, _ in ln]; lo, hi = min(pitches), max(pitches)
    q = rng_pitches or len(set(pitches)); m = len({d for ln in bb for _, d in ln})
    P.CH = changes(lo, hi, moves); P.PER_NOTE = log2(q) + log2(m); P.PART = part; P.FAMILY = family; P.JUNK = JUNK if moves else None
    nb = len(bb); half = nb // 2
    L1, r1 = P.run(bb); L2, r2 = P.run(bb, start=L1); Lu, ru = P.run(bb, start=L1.used_only())
    paid = sum(a[0] for a in r1); news = sum(a[0] for a in r2); newsu = sum(a[0] for a in ru)
    lu = [a[0] - b[0] for a, b in zip(r1, ru)]; tot = [a[7] + a[8] for a in r1]; fore = []
    if lean:
        r, kappa, last = rest_of(bb, True)
        out = dict(paid=paid, news=news, und=paid - newsu, rote=newsu - news, und2=sum(lu[half:]), held=tot[-1], rest=r, kappa=kappa, on=(last == r),
                   X=sum(a[5] for a in r1), per=[a[0] for a in r1])
        P.CH = (("e", P.E), ("t", P.T), ("b", P.Bk), ("tb", P.TB)); P.PER_NOTE = None; P.PART = False; P.FAMILY = False; P.JUNK = None
        return out
    for i in range(nb):
        fresh = sum(c[0] for c in P.run(bb, lo=i + 1)[1]) if i < nb - 1 else 0.0
        fore.append(fresh - sum(c[0] for c in r1[i + 1:]))
    vain = sum(t - f for t, f in zip(tot, fore)) / sum(tot)
    rg = random.Random(1); xs = []
    for _ in range(shuffles):
        qq = bb[:]; rg.shuffle(qq); xs.append(paid_of(qq))
    W = st.mean(xs) - paid
    secs = [(sum(d for _, d in ln) + s) * 60.0 / bpm for ln, s in zip(bb, sil)]
    g1 = wins(bb); g2 = wins(bb, True); r, kappa, last = rest_of(bb, True); r_all, kappa_all, _ = rest_of(bb)
    kinds = len({L1.key((b,)) for b in bb})
    out = dict(paid=paid, news=news, und=paid - newsu, rote=newsu - news, und2=sum(lu[half:]), held=tot[-1], step=tot[-1] - tot[-2],
               residue=tot[-1] - L1.held(True)[0], vain=vain, X=sum(a[5] for a in r1), depth=max(a[4] for a in r1), W=W, rest=r, kappa=kappa,
               on=(last == r), rate=paid / sum(secs), per=[a[0] for a in r1], kinds=kinds)
    if show:
        print("lines %d; notes %d; pitches to choose from %d, lengths in use %d (%.2f bits a new note); %s" % (
              nb, len(pitches), q, m, P.PER_NOTE, "moves along the scale seen" if moves else "four changes only"))
        print("THE LEDGER   Paid %.2f; News %.2f; Learned %.2f = understood %.2f + rote %.2f; kinds of line %d" % (paid, news, paid - news, paid - newsu, newsu - news, kinds))
        print("             by line: " + " ".join("%.2f" % a[0] for a in r1))
        print("HELD         at the end %.2f bits; last step %+.2f; residue %.2f; in vain %.2f of all held" % (out['held'], out['step'], out['residue'], vain))
        print("THE NEST     %d deep; crossings %d" % (out['depth'], out['X']))
        print("THE REST     taught before the last note: %s (%.2f slots); the tune stops on %s (%s); with the last note counted: %s (%.2f)" % (
              r, kappa, last, "on its rest" if last == r else "off its rest", r_all, kappa_all))
        print("TWO DISTANCES  order worth of its lines %+.1f | understood in the second half %.2f" % (W, out['und2']))
        print("THE BUDGET   %.2f bits a second over the tune; by line: %s; best guess right %.2f, on a second hearing %.2f" % (
              out['rate'], " ".join("%.1f" % (a[0] / s) for a, s in zip(r1, secs)), st.mean(g1), st.mean(g2)))
    P.CH = (("e", P.E), ("t", P.T), ("b", P.Bk), ("tb", P.TB)); P.PER_NOTE = None; P.PART = False; P.FAMILY = False; P.JUNK = None
    return out

def parse(s):
    song = []
    for part in s.split("|"):
        part = part.strip(); sil = 0.0
        if "~" in part: part, r = part.split("~"); sil = float(r)
        notes = []
        for tok in part.split():
            p, _, d = tok.partition(":"); notes.append((float(d) if d else 1.0, int(p)))
        song.append((notes, sil))
    return song

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Read one made-up tune, with lengths and silences, by formulas' system.")
    ap.add_argument("tune"); ap.add_argument("--range", type=int, default=None); ap.add_argument("--bpm", type=float, default=120.0)
    ap.add_argument("--moves", action="store_true"); ap.add_argument("--part", action="store_true"); ap.add_argument("--family", action="store_true")
    a = ap.parse_args(); read_lines(parse(a.tune), a.range, a.moves, a.part, a.family, a.bpm)
