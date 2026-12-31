"""Hostile reading of A55 (A55_AS_IT_STANDS.md) and of NOTE_why_the_repeat_always_wins.md
(with formulas' triangle), plus a short answer to first principles' 02:35 ask on the mended A53.
Judging research, 31 Dec 2026, 10:17 pass. Made-up notes and letters only; no song, corpus or
listener data opened.  Run: python3 checks_A55_repeat.py
"""
import itertools, math, random
L2 = math.log2
random.seed(20261231)

def hdr(s): print("\n" + "=" * 78 + "\n" + s + "\n" + "=" * 78)

# =========================================================================== A55
hdr("A55 (i): a break after n keepings costs 1 + sum log2 1/(1-g_i), any steps g_i")
worst = 0.0
for _ in range(20000):
    n = random.randint(0, 12); gs = [random.random() for _ in range(n)]
    p = 0.5
    for g in gs: p += g * (1 - p)
    worst = max(worst, abs(-L2(1 - p) - (1 + sum(L2(1 / (1 - g)) for g in gs))))
print(f"  20,000 random step lists: worst gap between the formula and the run {worst:.1e}")
print("  fair hearer g_i = 1/(i+1):", [round(1 + sum(L2(1 / (1 - 1 / (i + 1))) for i in range(1, n + 1)), 3)
                                     for n in range(6)], "= log2(2n+2):", [round(L2(2 * n + 2), 3) for n in range(6)])
print("  (that is the KT learner, pseudo-count one half each way; Laplace would give log2(n+2))")

hdr("A55 (iii): fixed g, one break in k: log2[(1-q^k)/(g q^(k-1))] >= log2 k, q = 1-g")
# proof: (1-q^k)/(1-q) = 1 + q + ... + q^(k-1) >= k q^(k-1); equality only at q = 1 (g -> 0)
bad = 0
for k in range(2, 30):
    for g in [i / 200 for i in range(1, 200)]:
        qq = 1 - g
        bad += L2((1 - qq ** k) / (g * qq ** (k - 1))) < L2(k) - 1e-12
print(f"  k 2..29, g .005..0.995: cases under log2 k: {bad}")
for k, g in ((8, 0.3), (8, 0.1)):
    qq = 1 - g; print(f"  k {k}, g {g}: {L2((1 - qq ** k) / (g * qq ** (k - 1))):.2f} bits (fair: {L2(k):.2f})")
# steady state by running it
def steady(k, g, H=300):
    p = 0.5; out = None
    for h in range(H):
        for t in range(k):
            x = 0 if t == k - 1 else 1
            if h == H - 1 and x == 0: out = -L2(1 - p)
            p += g * (x - p)
    return out
print(f"  by running 300 hearings: k 8, g 0.3: {steady(8, 0.3):.2f}; g 0.1: {steady(8, 0.1):.2f}")

hdr("A55 section 4: the four hearers' sums of steps and how far the break stands out")
def hearer(gf, k=8, H=200):
    p = 0.5; t = 0; tot = 0.0
    for h in range(H):
        keeps = []; br = None
        for i in range(k):
            x = 0 if i == k - 1 else 1
            s = -L2(p if x else 1 - p)
            if x: keeps.append(s)
            else: br = s
            g = gf(t); tot += g; p += g * (x - p); t += 1
    return tot, br, br - sum(keeps) / len(keeps)
for name, gf in [("0.05/(t+2)^1.5", lambda t: 0.05 / (t + 2) ** 1.5), ("1/(t+2)^1.5", lambda t: 1 / (t + 2) ** 1.5),
                 ("0.2/(t+2)^1.2 ", lambda t: 0.2 / (t + 2) ** 1.2), ("1/(t+2)^1.2  ", lambda t: 1 / (t + 2) ** 1.2),
                 ("1/(t+2) fair ", lambda t: 1 / (t + 2)), ("0.3 fixed    ", lambda t: 0.3)]:
    tot, br, so = hearer(gf)
    print(f"  g = {name}: steps add to {tot:7.2f}; break at the 200th hearing {br:5.2f}; stands out by {so:5.2f}")
print("  (the page's 0.1, 0.3, 1.5, 5.8 and 0.2, 0.7, 2.4, 2.8 name no schedules; see the reading)")

hdr("A55 (i) with K notes, not two: the '1 +' is the even start between kept and broken")
for K in (2, 5, 7, 12):
    print(f"  K {K:2d}: KT over K notes, the break note after n keepings costs log2(2n+K):",
          [round(L2(2 * n + K), 2) for n in (0, 1, 3, 7)], " two-way:", [round(L2(2 * n + 2), 2) for n in (0, 1, 3, 7)])

# --------------------------------------------------------------- a learner on notes
def surprisals(seq, c, K, prior_counts=None):
    """order-c context, KT (1/2 each of K notes) per context; returns surprisal per note.
    prior_counts: counts from earlier hearings (dict ctx -> list), updated in place."""
    cnt = prior_counts if prior_counts is not None else {}
    out = []; ctx = ("S",) * c
    for x in seq:
        v = cnt.setdefault(ctx, [0] * K)
        out.append(-L2((v[x] + 0.5) / (sum(v) + K / 2)))
        v[x] += 1; ctx = (ctx + (x,))[1:]
    return out
def hearings(seq, c, K, H):
    cnt = {}
    for _ in range(H - 1): surprisals(seq, c, K, cnt)
    return surprisals(seq, c, K, cnt)

hdr("A55 (ii), 'the later it comes': is it place in the song, or keepings before it?")
K, c = 7, 3
turn, filler = [0, 1, 2], [5, 6]
A = (turn + [1] + filler) * 2 + (turn + [4] + filler) + [3, 4, 3, 5, 6, 5] * 4          # break at note 15, after 2 keepings
B = [3, 4, 3, 5, 6, 5] * 2 + (turn + [1] + filler) * 6 + (turn + [4] + filler)           # break at note 51, after 6 keepings
C2 = (turn + [1] + filler) * 6 + (turn + [4] + filler) + [3, 4, 3, 5, 6, 5] * 2          # break at note 39, after 6 keepings
for nm, s in (("A: break early, after 2", A), ("B: break late, after 6", B), ("C: break mid, after 6", C2)):
    su = surprisals(s, c, K); i = max(range(len(s)), key=lambda j: su[j] if s[j] == 4 and s[j - 1] == 2 else -1)
    print(f"  {nm}: note {i + 1} of {len(s)}, break costs {su[i]:.2f} bits")
print("  B and C differ in place and cost the same; A is earlier and cheaper because fewer keepings.")
print("  So the arrow is 'the more keepings before it', at a first hearing, and place enters only through that.")

hdr("A55 (ii), 'turned backwards, it breaks it early and softly': on notes, order-3 KT, K = 7")
def peak(s, H=1):
    su = hearings(s, c, K, H); i = max(range(len(s)), key=lambda j: su[j])
    return i + 1, su[i], sum(su)
fw = (turn + [1] + filler) * 7 + (turn + [4] + filler)
rng = random.Random(3)
fill_var = []
for r in range(8):
    fill_var += turn + ([1] if r < 7 else [4]) + [rng.choice([3, 5, 6]), rng.choice([3, 5, 6])]
for nm, s in (("same filler after each turn", fw), ("fillers that vary", fill_var)):
    bw = s[::-1]
    for H in (1, 10):
        a = peak(s, H); b = peak(bw, H)
        # the reversed tune: what does the odd note (4) cost there?
        sb = hearings(bw, c, K, H); odd = [sb[j] for j in range(len(bw)) if bw[j] == 4]
        sf = hearings(s, c, K, H); oddf = [sf[j] for j in range(len(s)) if s[j] == 4 and j > 0 and s[j - 1] == 2]
        print(f"  {nm}, hearing {H:2d}: forwards odd note {oddf[0]:.2f} bits (peak at {a[0]}: {a[1]:.2f});"
              f" backwards odd note {odd[0]:.2f} (peak at {b[0]}: {b[1]:.2f}); totals {a[2]:.1f} / {b[2]:.1f}")
print("  Backwards the odd note comes first, before any way is set. With the same filler after each turn")
print("  it is the same way's first occurrence; with fillers that vary there is no way at all in reverse.")

hdr("A55 8.4 and the repeat: which tune has the loudest break once known? (all 3^12 tunes)")
# known song, fair hearer, order-2 context: residual cost at each note -> log2(N_ctx / n_ctx,x)
def residual(seq, c=2):
    cnt = {}; ctx = ("S",) * c; keys = []
    for x in seq:
        cnt.setdefault(ctx, {}); cnt[ctx][x] = cnt[ctx].get(x, 0) + 1; keys.append((ctx, x)); ctx = (ctx + (x,))[1:]
    res = [L2(sum(cnt[k].values()) / cnt[k][x]) for k, x in keys]
    return res
best = []
for s in itertools.product(range(3), repeat=12):
    if s[0] != 0: continue
    r = residual(s); pk = max(r); rest = (sum(r) - pk) / (len(r) - 1)
    best.append((round(pk - rest, 4), round(pk, 4), s))
best.sort(reverse=True)
for so, pk, s in best[:5]: print(f"  stands out {so:.2f}, break {pk:.2f}: {' '.join(map(str, s))}")
loopy = [b for b in best[:50] if sum(1 for i in range(1, 12) if b[2][i] != b[2][i - 1]) <= 2]
print(f"  of the top 50, near-loops (at most two changes of note): {len(loopy)}")

# ====================================================================== the note
hdr("Note (b), (c): formulas' learner, rerun; and a learner that keeps the new-line chance")
def forms(n):
    def rec(prefix, k):
        if len(prefix) == n: yield tuple(prefix); return
        for cc in range(k + 1): yield from rec(prefix + [cc], max(k, cc + 1))
    yield from rec([0], 1)
def right_here_formulas(f):
    tot = 0.0; cnt = {}; foll = {}; pair = {}
    for t, x in enumerate(f):
        if t > 0 and x in cnt:
            m = len(cnt); b = f[t - 1]
            p = (pair.get((b, x), 0) + 0.5) / (foll.get(b, 0) + m / 2)
            q = (cnt[x] + 0.5) / (t + m / 2)
            tot += L2(p / q)
        if t > 0:
            b = f[t - 1]; foll[b] = foll.get(b, 0) + 1; pair[(b, x)] = pair.get((b, x), 0) + 1
        cnt[x] = cnt.get(x, 0) + 1
    return tot
def right_here_crp(f, alpha=1.0, beta=1.0):
    """song learner: Chinese restaurant (new line chance alpha/(t+alpha)); 'just before':
    the same, per last line, backed off to the song learner (new chance beta/(n_b+beta)).
    A new line costs log2(1/P(new)) times the same base for both, so the base cancels,
    but the CHANCE of a new line does not."""
    tot = 0.0; cnt = {}; foll = {}; pair = {}
    for t, x in enumerate(f):
        if t > 0:
            pu = (cnt.get(x, 0) if x in cnt else alpha) / (t + alpha)          # 'anywhere' (new: alpha share)
            b = f[t - 1]; nb = foll.get(b, 0)
            pb = (pair.get((b, x), 0) + beta * pu) / (nb + beta)               # 'just before', backed off
            tot += L2(pb / pu)
            foll[b] = nb + 1; pair[(b, x)] = pair.get((b, x), 0) + 1
        cnt[x] = cnt.get(x, 0) + 1
    return tot
name = lambda f: " ".join("ABCDEFGHIJ"[cc] for cc in f)
F8 = list(forms(8)); print(f"  forms of eight lines: {len(F8)}")
for lab, fn in (("formulas' learner", right_here_formulas),
                ("CRP, alpha 1, beta 1", lambda f: right_here_crp(f, 1, 1)),
                ("CRP, alpha 0.5, beta 2", lambda f: right_here_crp(f, 0.5, 2)),
                ("CRP, alpha 2, beta 0.5", lambda f: right_here_crp(f, 2, 0.5))):
    sc = sorted(((fn(f), f) for f in F8), reverse=True)
    loop = fn((0,) * 8); dif = fn(tuple(range(8)))
    rank = lambda g: 1 + [s[1] for s in sc].index(g)
    print(f"  {lab:22s} loop {loop:+.3f} (rank {rank((0,)*8)}), all different {dif:+.3f} (rank {rank(tuple(range(8)))});"
          f" top: {name(sc[0][1])} {sc[0][0]:.2f}; then {name(sc[1][1])} {sc[1][0]:.2f}; ABCABCAB rank {rank((0,1,2,0,1,2,0,1))}")

hdr("Note (d) and formulas' triangle: deeper memory keeps the corners; de Bruijn is the next corner")
def block_ent(seq, k):
    from collections import Counter
    n = len(seq); cyc = seq + seq[:k]
    cn = Counter(tuple(cyc[i:i + k]) for i in range(n))
    return -sum(v / n * L2(v / n) for v in cn.values())
def HU12(seq):
    H1 = block_ent(seq, 1); H2 = block_ent(seq, 2); H3 = block_ent(seq, 3)
    return H1, H2 - H1, H3 - H2
dB = [0, 0, 1, 0, 2, 1, 1, 2, 2]     # de Bruijn cycle B(3,2): every pair once
for nm, s in (("loop", [0] * 9), ("round", [0, 1, 2] * 3), ("de Bruijn B(3,2)", dB)):
    H, U1, U2 = HU12(s); print(f"  {nm:17s} H {H:.2f}  U1 {U1:.2f}  U2 {U2:.2f}")
print("  noise: H = U1 = U2 = log2 3 = 1.58.  Every stationary chain has 0 <= U2 <= U1 <= H <= log2 K,")
print("  and all four corners are reached, so ANY weighted sum of H, U1, U2 is greatest at one of them.")
rng = random.Random(7); out = 0
for _ in range(3000):
    T = {}
    for a in range(3):
        for b in range(3):
            w = [rng.expovariate(1) ** rng.choice((1, 4)) for _ in range(3)]; s_ = sum(w); T[(a, b)] = [x / s_ for x in w]
    seq = [0, 1]
    for _ in range(6000): seq.append(rng.choices(range(3), T[(seq[-2], seq[-1])])[0])
    H, U1, U2 = HU12(seq[1000:])
    out += not (-1e-6 <= U2 <= U1 + 1e-6 and U1 <= H + 1e-6 and H <= L2(3) + 1e-6)
print(f"  3,000 random order-2 chains (sampled): outside 0<=U2<=U1<=H<=log2 3: {out}")

hdr("Note section 4: two hearers, first and hundredth, summed: does time give a middle?")
def news_at(f, H=100):
    """mean cost per line at hearing H for a bigram KT learner over the song's own m lines"""
    m = len(set(f)); cnt = {}
    def one():
        tot = 0.0; prev = "S"
        for x in f:
            v = cnt.setdefault(prev, {}); n = sum(v.values())
            tot += -L2((v.get(x, 0) + 0.5) / (n + m / 2)); v[x] = v.get(x, 0) + 1; prev = x
        return tot
    for _ in range(H - 1): one()
    return one() / len(f)
R1 = {f: right_here_formulas(f) for f in F8}
N100 = {f: news_at(f) for f in F8}
for a, b in ((1, 0), (1, 1), (1, 3), (1, 10), (1, 30), (0, 1)):
    top = max(F8, key=lambda f: a * R1[f] + b * N100[f])
    print(f"  a {a}, b {b:2d}: top {name(top)}  (first-hearing rightness {R1[top]:+.2f}, news at the 100th {N100[top]:.2f})")
print("  news at the 100th: loop", round(N100[(0,) * 8], 2), " round", round(N100[(0, 1, 2, 0, 1, 2, 0, 1)], 2),
      " all different", round(N100[tuple(range(8))], 2))

# =================================================================== A53 mended
hdr("Answer to 02:35: the mended A53 holds the stop (my build of 02:17)")
print("  computed in checks_A53_mended.py (my 02:17 hearer, imported unchanged); output beside it.")

hdr("Note section 4, finer: every top as b runs from 0 to 30 (a = 1)")
seen = []
for i in range(0, 301):
    b = i / 10
    top = max(F8, key=lambda f: R1[f] + b * N100[f])
    if not seen or seen[-1][1] != top: seen.append((b, top))
for b, top in seen:
    print(f"  from b = {b:4.1f}: {name(top)}  rightness {R1[top]:+.2f}, news at the 100th {N100[top]:.2f}")
mx = max(F8, key=lambda f: N100[f])
print(f"  most news at the 100th of all 4,140: {name(mx)} {N100[mx]:.2f}")
