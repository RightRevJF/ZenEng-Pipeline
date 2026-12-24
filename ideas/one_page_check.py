"""Research vectors, ONE_PAGE (24 Dec): every quantity of the system worked on any made-up song.
Song 1 = JOB_B's eight lines; song 2 = JOB_B_second_song. Nothing fitted; constants are stated choices
(sigma0 = 0.02 cycle; ear's blur for lengths h = 0.25 octave, told; pointer 2 bits; height 3 bits; half counts; no threshold for the unit: the kinds test). Made-up songs only."""
import math, statistics as st
from open_load import song as song1, load, reverse, lines_of
SIG0, PTR, HGT = 0.02, 2, 3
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
def check(song, name):
    print(f"######## {name}")
    L, T = lines_of(song); notes = [n for ln, r in L for n in ln]; durs = [d for _, d, _ in notes]; dmed = st.median(durs)
    held = sum(d for d in durs if d > dmed); runs, r = [], 0
    for d in durs:
        if d > dmed:
            if r: runs.append(r); r = 0
        else: r += d
    if r: runs.append(r)
    dP = st.pstdev(runs) if runs else 0.0
    hon = [n[0] for n in notes if n[1] > dmed]; spans = [b - a for a, b in zip(hon, hon[1:])]
    sk = kinds(spans) if spans else [0]
    print(f"class: median note {dmed}; %H = {100*held/sum(durs):.0f}%  passing runs {runs}  dP = {dP:.2f}  spans {spans} -> span kinds {[round(x,2) for x in sk]} -> unit = {'span' if len(sk) == 1 else 'held note'}")
    e = [(notes[i+1][0]-notes[i][0]) - round((notes[i+1][0]-notes[i][0])*4)/4 for i in range(len(notes)-1)]
    sig = max(SIG0, math.sqrt(sum(x*x for x in e)/len(e)))
    print(f"attention: rms miss {sig:.2f} cycle; a note 0.1 beat late weighs z = {0.1/sig:.1f}")
    kl = kinds(durs)
    print(f"kinds of length (modes at h = 0.25 octave): {len(kl)}: centres {[round(x,2) for x in kl]}")
    o, stz, H, omega, peak, lag, Ts = load(song)
    k1 = next(i for i, x in enumerate(o) if x[4]) + 1                        # lines in the first stanza
    first = [n for ln, r in L[:k1] for n in ln]; ends = {ln[-1][0] for ln, r in L[:k1]}
    n11 = sum(1 for oo, d, p in first if oo in ends and d > dmed); n10 = sum(1 for oo, d, p in first if oo not in ends and d > dmed)
    Ne, Nn = len(ends), len(first) - len(ends)
    wp = math.log(((n11+.5)/(Ne+1))/((n10+.5)/(Nn+1))); wm = math.log(((Ne-n11+.5)/(Ne+1))/((Nn-n10+.5)/(Nn+1)))
    print(f"sign (long last note), learned from stanza 1 ({k1} lines): on {n11}/{Ne} ends, {n10}/{Nn} others; w+ = {wp:+.2f}, w- = {wm:+.2f}")
    for i, (s, e2, c, cue, cl) in enumerate(o):
        print(f"  line {i+1}: certain at {c:4.1f} by {cue:8s} open {c-s:3.1f} beats{'  (closes a stanza)' if cl else ''}")
    print(f"open load: held {H:.1f} slot-s, mean {omega:.2f}, peak {peak}, uncertain-end time {lag:.1f} s; stanzas {stz}")
    for a, c in stz:
        lam = sum(1 for s, e2, cc, cue, cl in o if s < c < cc)
        print(f"doorway: open when the stanza ({a}, {c}) closes = {lam}")
    seen, cost, acc, red, t = [], [], 0, [], 0
    for ln, rr in L:
        sh = steps(ln) + tuple(x[1] for x in ln)                               # steps and lengths together
        best = min([kdiff(sh, q) for q in seen] or [99])
        if best == 0: cost.append(1.0); b = PTR + HGT
        elif best == 1: cost.append(2.0); b = PTR + HGT + HGT
        else: cost.append(float(nruns(steps(ln)))); b = 3 * len(ln)
        if best <= 1 and not red: red.append((t + 2, 3*len(ln) - b if len(ln) > 2 else 0))
        acc += b; t += len(ln); seen.append(sh)
    lab = ["1+e" if c == 1.0 and i and min(kdiff(steps(L[i][0]) + tuple(x[1] for x in L[i][0]), q) for q in
           [steps(x[0]) + tuple(y[1] for y in x[0]) for x in L[:i]]) == 0 else f"{c:g}" for i, c in enumerate(cost)]
    print(f"rules per line {lab}; total {sum(cost):g} (literal {len(notes)} notes)")
    print(f"account: {acc} bits against {3*len(notes)} literal; first re-telling at note {red[0][0] if red else '-'}")
    rs, _ = reverse(song); hb = load(rs)[2]
    print(f"arrow: held backwards / forwards = {hb/H:.2f}")
song2 = [([(.5,3),(.5,4),(.5,5),(1,4),(2,2)], 0.0),        # A
         ([(.5,4),(.5,5),(.5,6),(1,5),(2,3)], 0.0),        # A one step higher (a fill)
         ([(1,5),(1,6),(1,7)], 0.0),                         # a climb, no long last note
         ([(.5,8),(.5,7),(1,5),(.5,4),(.5,3),(2,1)], 1.0),   # over the peak, down home, a silence
         ([(.5,3),(.5,5),(.5,4),(1,4),(2,2)], 0.0),          # A with a slip (two places changed)
         ([(1,3),(1,2),(2,1)], 1.0)]                         # short close
if __name__ == "__main__":
    check(song1, "song 1: JOB_B's eight lines"); check(song2, "song 2: JOB_B_second_song")
