"""Research vectors, ONE_PAGE (24 Dec): every quantity of the system worked on JOB_B's eight made-up lines.
Nothing fitted; constants are stated choices (sigma0 = 0.02 cycle; pointer 2 bits; half counts). Made-up song only."""
import math, statistics as st
from open_load import song, load, reverse, lines_of
L, T = lines_of(song)
notes = [n for ln, r in L for n in ln]                     # (onset, len, pitch)
durs = [d for _, d, _ in notes]
dmed = st.median(durs)
# 1-2. coarse class: held = outlasts the median note
H = sum(d for d in durs if d > dmed); runs, r = [], 0
for d in durs:
    if d > dmed:
        if r: runs.append(r); r = 0
    else: r += d
if r: runs.append(r)
pH, dP = H / sum(durs), st.pstdev(runs)
print(f"class: %H = {100*pH:.0f}%  passing runs {runs}  dP = {dP:.2f} beats  -> unit = {'span' if dP < 0.5 else 'held note'}")
# 3. attention: every onset on the grid, so the aim stays at its floor
e = [(notes[i+1][0] - notes[i][0]) - round(notes[i+1][0] - notes[i][0]) for i in range(len(notes) - 1)]
sig = max(0.02, math.sqrt(sum(x*x for x in e) / len(e)))
print(f"attention: rms miss {sig:.2f} cycle (floor), a note 0.1 beat late weighs z = {0.1/sig:.1f}")
# 4. kinds of length
m = sum(durs)/len(durs); tot = sum((x-m)**2 for x in durs)
lo = [x for x in durs if x <= m]; hi = [x for x in durs if x > m]
ss = lambda v: sum((x - sum(v)/len(v))**2 for x in v) if v else 0
R = (ss(lo) + ss(hi)) / tot
print(f"kinds: R = {R:.2f} (one bell gives 0.36) -> {'two kinds (short, long)' if R < 0.2 else 'one kind'}")
# 5. the long-last-note sign, weighed from the first stanza's ends (ends = Job B's commits)
out, _ = load(song)[0], None
first = [n for ln, r in L[:4] for n in ln]
ends = {ln[-1][0] for ln, r in L[:4]}
n11 = sum(1 for o, d, p in first if o in ends and d > dmed); n10 = sum(1 for o, d, p in first if o not in ends and d > dmed)
Ne, Nn = len(ends), len(first) - len(ends)
wp = math.log(((n11+.5)/(Ne+1)) / ((n10+.5)/(Nn+1))); wm = math.log(((Ne-n11+.5)/(Ne+1)) / ((Nn-n10+.5)/(Nn+1)))
prior = math.log(Ne/Nn); post = prior + wp
print(f"sign: long last note on {n11}/{Ne} ends, {n10}/{Nn} non-ends; w+ = {wp:+.2f}, w- = {wm:+.2f}; "
      f"line 5's long note: log-odds {post:+.2f}, chance of an end {1/(1+math.exp(-post)):.2f}")
# 6. open load (Job B)
o, stz, held, omega, peak, lag, Ts = load(song)
print(f"open load: held {held:.1f} slot-s, mean {omega:.2f}, peak {peak}, uncertain-end time {lag:.1f} s; stanzas {stz}")
# 7. doorway: what is open when a stanza closes
c = stz[0][1]; lam = sum(1 for s, e2, cc, cue, cl in o if s < c < cc)
print(f"doorway: groups still open at the stanza's close (t = {c}) = {lam}")
# 8. rules after compression: a line = runs of constant step; a return of the same shape at a new height = 1 + eps
def shape(ln): p = [x[2] for x in ln]; return tuple(b - a for a, b in zip(p, p[1:]))
def nruns(sh): return 1 + sum(1 for a, b in zip(sh, sh[1:]) if a != b)
seen, cost = set(), []
for ln, r in L:
    sh = shape(ln)
    cost.append(("1+e" if sh in seen else str(nruns(sh)))); seen.add(sh)
print(f"rules: per line {cost}; total {sum(int(x) for x in cost if x != '1+e') + cost.count('1+e')} + {cost.count('1+e')}e "
      f"(literal {len(notes)} notes)")
# 9. shortest account: literal 3 bits a note (8 heights) against shapes + (pointer 2 + height 3) per return
lit = 3 * len(notes); acc, seen, t, redesc = 0, set(), 0, []
for ln, r in L:
    sh = shape(ln)
    if sh in seen:
        # the return is adopted at its 2nd note, when 5 bits beat 3 + 3
        if not redesc: redesc.append((t + 2, round(2*3 - 5, 1)))
        acc += 5
    else: acc += 3 * len(ln); seen.add(sh)
    t += len(ln)
print(f"account: {acc} bits against {lit} literal; re-descriptions {redesc}")
# 10. the arrow
rs, _ = reverse(song); hb = load(rs)[2]
print(f"arrow: held backwards / forwards = {hb/held:.2f}")
