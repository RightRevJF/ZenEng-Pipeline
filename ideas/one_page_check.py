"""Research vectors, ONE_PAGE (24 Dec): every quantity of the system worked on any made-up song.
Song 1 = JOB_B's eight lines; song 2 = JOB_B_second_song. Nothing fitted; constants are stated choices
(sigma0 = 0.02 cycle; ear's blur for lengths h = 0.25 octave, told; pointer 2 bits; height 3 bits; half counts; no threshold for the unit: the kinds test). Made-up songs only."""
import math, statistics as st
from open_load import song as song1, load, reverse, lines_of
SIG0, PTR, HGT, KF = 0.035, 2, 3, 3   # SIG0 from a 5% interval Weber fraction, one interval: 0.05/sqrt(2); PTR = log2(4 slots)
H_EAR = 0.25                      # the ear's blur for lengths, in octaves: TOLD (named; to be taken from the literature)
def kinds(v, h=H_EAR):
    """kinds = the peaks of the heard spread (Maye, Werker and Gerken: modes), each value blurred by h in log2.
    See kinds_by_modes.py for the same sets at h = 0.1, 0.25, 0.4."""
    x = [math.log2(t) for t in v]; lo, hi = min(x) - 3*h, max(x) + 3*h
    g = [lo + i*(hi-lo)/2000 for i in range(2001)]
    f = [sum(math.exp(-((t-c)/h)**2/2) for c in x) for t in g]
    return [2**g[i] for i in range(1, 2000) if f[i] > f[i-1] and f[i] >= f[i+1]]
def shape(ln): p = [x[2] for x in ln]; return tuple((d, b - a) for (d, a), b in zip([(x[1], x[2]) for x in ln], p[1:])) + ((ln[-1][1],),)
def steps(ln): p = [x[2] for x in ln]; return tuple(b - a for a, b in zip(p, p[1:]))
def nruns(sh): return 1 + sum(1 for a, b in zip(sh, sh[1:]) if a != b) if sh else 1
def kdiff(a, b): return sum(1 for x, y in zip(a, b) if x != y) + abs(len(a) - len(b)) if len(a) == len(b) else 99
def check(song, name, tempo=120.0):
    print(f"######## {name}")
    L, T = lines_of(song); notes = [n for ln, r in L for n in ln]
    kl = kinds([d for _, d, _ in notes])
    near = lambda d: min(range(len(kl)), key=lambda i: abs(math.log2(d) - math.log2(kl[i])))
    grp = {}
    for _, d, _ in notes: grp.setdefault(near(d), []).append(d)
    cen = {i: st.median(v) for i, v in grp.items()}
    q = lambda d: cen[near(d)]                                                  # a length is heard as its kind (line 4)
    durs = [q(d) for _, d, _ in notes]; dmed = st.median(durs)
    hon = [o for o, d, _ in notes if q(d) > dmed]                               # held onsets, in real time
    held = sum(d for d in durs if d > dmed); runs, r = [], 0
    for d in durs:
        if d > dmed:
            if r: runs.append(r); r = 0
        else: r += d
    if r: runs.append(r)
    dP = st.pstdev(runs) if runs else 0.0
    spans = [round(b - a, 6) for a, b in zip(hon, hon[1:])]
    sk = kinds(spans) if spans else [0]
    print(f"class: median note {dmed:g}; %H = {100*held/sum(durs):.0f}%  passing runs {[round(x, 2) for x in runs]}  dP = {dP:.2f}  spans {spans} -> span kinds {[round(x,2) for x in sk]} -> unit = {'span' if len(sk) == 1 else 'held note'}")
    ioi = [notes[i+1][0] - notes[i][0] for i in range(len(notes) - 1)]
    e = [x - round(x * 4) / 4 for x in ioi]                        # miss against the quarter-beat grid, full phase correction
    zs = []
    for n in range(1, len(e)):
        sg = max(SIG0, math.sqrt(sum(x * x for x in e[:n]) / n)); zs.append((abs(e[n]) / sg, n + 1, sg, e[n]))
    sig = max(SIG0, math.sqrt(sum(x*x for x in e)/len(e)))
    big = max(zs)
    print(f"attention: rms miss {sig:.3f}; largest weighted miss z = {big[0]:.1f} at note {big[2-1]+1} (miss {big[3]:+.2f} against an aim of {big[2]:.3f}); "
          f"a note 0.1 late at the end would weigh {0.1/sig:.1f}")
    print(f"kinds of length (modes at h = 0.25 octave): {len(kl)}: centres {[round(x,2) for x in kl]}")
    o, stz, H, omega, peak, lag, Ts = load(song, tempo)
    k1 = next((i for i, x in enumerate(o) if x[4]), len(o) - 1) + 1          # lines in the first stanza (all, if none closes)
    first = [n for ln, r in L[:k1] for n in ln]; ends = {ln[-1][0] for ln, r in L[:k1]}
    n11 = sum(1 for oo, d, p in first if oo in ends and q(d) > dmed); n10 = sum(1 for oo, d, p in first if oo not in ends and q(d) > dmed)
    Ne, Nn = len(ends), len(first) - len(ends)
    wp = math.log(((n11+.5)/(Ne+1))/((n10+.5)/(Nn+1))); wm = math.log(((Ne-n11+.5)/(Ne+1))/((Nn-n10+.5)/(Nn+1)))
    if n11 + n10 == 0: wp = wm = 0.0                                          # a sign never heard carries no weight either way
    post = math.log(Ne / Nn) + wp
    print(f"sign (long last note), learned from stanza 1 ({k1} lines): on {n11}/{Ne} ends, {n10}/{Nn} others; w+ = {wp:+.2f}, w- = {wm:+.2f}; "
          f"chance of an end at a later long note {1 / (1 + math.exp(-post)):.2f}")
    for i, (s, e2, c, cue, cl) in enumerate(o):
        print(f"  line {i+1}: certain at {c:4.1f} by {cue:8s} open {c-s:3.1f} beats{'  (closes a stanza)' if cl else ''}")
    print(f"open load (tempo {tempo:g}): held {H:.1f} slot-s, mean {omega:.2f}, peak {peak}, uncertain-end time {lag:.1f} s; stanzas {stz}")
    for a, c in stz:
        lam = sum(1 for s, e2, cc, cue, cl in o if s < c < cc)
        print(f"doorway: open when the stanza ({a}, {c}) closes = {lam}")
    seen, cost, acc, red, t, inner_used, bits_line = [], [], 0, [], 0, [], []
    flat = [(round(q(d), 3), p) for ln, r in L for _, d, p in ln]              # the stream heard, lengths as kinds
    fshape = lambda seg: (tuple(b[1] - a[1] for a, b in zip(seg, seg[1:])), tuple(x[0] for x in seg))
    def inner(ln, t0):
        """the nest inside a line, from found figures: cut the line into segments; a segment of at least KF notes whose
        shape (steps and length kinds, at any height) was heard before costs one rule (pointer + height, 5 bits); any
        other segment costs its runs (3 bits a note). Least bits by dynamic programming. Returns (rules, bits)."""
        n = len(ln); seg = flat[t0:t0 + n]; INF = (10**9, 10**9, None); D = [INF] * (n + 1); D[0] = (0, 0, None)
        for j in range(1, n + 1):
            for i in range(j):
                part = seg[i:j]; heard = flat[:t0 + i]
                old = j - i >= KF and any(fshape(heard[a:a + j - i]) == fshape(part) for a in range(len(heard) - (j - i) + 1))
                bits, rules = (PTR + HGT, 1) if old else (3 * (j - i), nruns(tuple(b[1] - a[1] for a, b in zip(part, part[1:]))))
                fr = D[i][2] if D[i][2] is not None else (t0 + j if old else None)   # where the first heard figure has sounded
                cand = (D[i][0] + bits, D[i][1] + rules, fr)                # D[j] = (bits, rules, first reuse), least bits first
                if cand[:2] < D[j][:2]: D[j] = cand
        inner.first = D[n][2]
        return D[n][1], D[n][0]
    for ln, rr in L:
        sh = steps(ln) + tuple(round(q(x[1]), 3) for x in ln)                 # steps and lengths (as kinds) together
        best = min([kdiff(sh, q) for q in seen] or [99])
        if best == 0: cost.append(1.0); b = PTR + HGT
        elif best == 1: cost.append(2.0); b = PTR + HGT + HGT
        else:                                                                   # a new line: its own runs, or inner figures heard before
            rr_, bb_ = inner(ln, t)
            if bb_ < 3 * len(ln):
                cost.append(float(rr_)); b = bb_; inner_used.append(len(cost))
                if not red: red.append((inner.first, 3 * len(ln) - bb_))              # re-told once the first heard figure has sounded
            else: cost.append(float(nruns(steps(ln)))); b = 3 * len(ln)
        if best <= 1 and not red: red.append((t + 2, 3*len(ln) - b if len(ln) > 2 else 0))
        acc += b; t += len(ln); seen.append(sh); bits_line.append(b)
    lab = ["1+e" if c == 1.0 and i and min(kdiff(steps(L[i][0]) + tuple(round(q(x[1]), 3) for x in L[i][0]), qq) for qq in
           [steps(x[0]) + tuple(round(q(y[1]), 3) for y in x[0]) for x in L[:i]]) == 0 else f"{c:g}" for i, c in enumerate(cost)]
    print(f"rules per line {lab}; total {sum(cost):g} (literal {len(notes)} notes); lines read by inner figures: {inner_used}")
    print(f"account: {acc} bits against {3*len(notes)} literal; first re-telling at note {red[0][0] if red else '-'}")
    secs = [(sum(d for d, _ in ln) + r) * 60.0 / tempo for ln, r in song]
    print(f"rate (formulas' IDEA_the_rate, in my account's bits): bits per line {bits_line}; bits a second per line "
          f"{[round(b / s_, 2) for b, s_ in zip(bits_line, secs)]}; whole song {acc / sum(secs):.2f}")
    rs, _ = reverse(song); hb = load(rs, tempo)[2]
    print(f"arrow: held backwards / forwards = {hb/H:.2f}")
song2 = [([(.5,3),(.5,4),(.5,5),(1,4),(2,2)], 0.0),        # A
         ([(.5,4),(.5,5),(.5,6),(1,5),(2,3)], 0.0),        # A one step higher (a fill)
         ([(1,5),(1,6),(1,7)], 0.0),                         # a climb, no long last note
         ([(.5,8),(.5,7),(1,5),(.5,4),(.5,3),(2,1)], 1.0),   # over the peak, down home, a silence
         ([(.5,3),(.5,5),(.5,4),(1,4),(2,2)], 0.0),          # A with a slip (two places changed)
         ([(1,3),(1,2),(2,1)], 1.0)]                         # short close
def sway(song, deltas):
    """song 1's notes with each note's length changed by deltas[i] (in beats; the line's total kept by the caller)"""
    out, i = [], 0
    for notes, rest in song:
        nn = []
        for d, p in notes: nn.append((round(d + deltas.get(i, 0.0), 3), p)); i += 1
        out.append((nn, rest))
    return out
# song 3a: song 1 with its first stanza swaying (+-0.08 beat, each line's total kept) and one note 0.1 beat late in line 6
SW = {0: .08, 1: -.08, 3: -.08, 4: .08, 6: .05, 7: -.05}
LATE = {15: .1, 16: -.1}                     # note 16 (line 6's 2nd) is 0.1 late: note 15 longer, note 16 shorter
song3a = sway(song1, {**SW, **LATE})
song3b = sway(song1, LATE)                   # the same late note after a steady first stanza
if __name__ == "__main__":
    check(song1, "song 1: JOB_B's eight lines"); check(song2, "song 2: JOB_B_second_song")
    check(song3a, "song 3a: song 1, first stanza swaying, one note late in line 6")
    check(song3b, "song 3b: song 1, steady, the same note late")
# song 4 (25 Dec): two levels of return. Each line holds a three-note figure and its repeat a step on (a return
# inside the line); then whole lines return, one of them with one place changed (a fill).
A4 = [(1, 3), (1, 4), (1, 5), (1, 4), (1, 5), (1, 6), (2, 5)]
B4 = [(1, 7), (1, 6), (1, 5), (1, 6), (1, 5), (1, 4), (2, 3)]
A4f = A4[:-1] + [(2, 1)]                                   # A with its last note changed
song4 = [(A4, 0.0), (B4, 0.0), (A4, 2.0), (A4f, 0.0), (B4, 0.0), (A4, 2.0)]
if __name__ == "__main__" and "song4" in globals():
    check(song4, "song 4: two levels of return (JOB_B_fourth_song)")
