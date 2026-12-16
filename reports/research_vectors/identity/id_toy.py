"""ORDER_identity, research vectors: rival whole-song identity measures on made-up songs only (no song read).
A song is 32 scale degrees (4 lines of 8). The 'culture' is a pool of songs drawn from one Markov chain on steps.
Measures (all of the whole song):
  R    a recipe (lore): leap share near 0.15 and the highest note a quarter of the way in. Frequency-independent.
  I1   private grammar: culture-bits of the song's own 4-step figures that the song itself reuses (identity it teaches).
  I2   survived distinctiveness: information about WHICH song, carried through the give-back channel (each sung note off
       by one degree with chance p), from the whole sung copy, among the pool (log2 M at most).
  I3   holographic identifiability: the same, from one 8-note line at a random place, its key unknown.
Give-back G (FRAMEWORK's side, a proxy): share of steps <= 2 degrees, times line-scale repetition (1 - (types-1)/4).
Clone test: 16 songs climb each measure (one-note changes kept if the measure rises and G stays >= g0); pool fixed.
For I2 and I3 the climbers are in each other's pool, so they repel. Reported: mean pairwise distance among the climbers
before and after, and the spread of three shape readings (leap share, peak place, step-size entropy)."""
import numpy as np, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 7)
N, L = 32, 8
STEPS = np.arange(-4, 5)
P_STEP = np.array([.02, .04, .08, .2, .18, .22, .16, .06, .04]); P_STEP /= P_STEP.sum()

def culture_song():
    s = [0]
    for i in range(N - 1):
        s.append(int(np.clip(s[-1] + rng.choice(STEPS, p=P_STEP), -7, 7)))
    s = np.array(s)
    if rng.random() < .6:  # some songs repeat a line, as songs do
        a, b = rng.choice(4, 2, replace=False); s[b * L:(b + 1) * L] = s[a * L:(a + 1) * L]
    return s

POOL = np.array([culture_song() for _ in range(64)])
logp_step = dict(zip(STEPS.tolist(), np.log2(P_STEP).tolist()))

def G(s):
    st = np.diff(s); small = np.mean(np.abs(st) <= 2)
    types = len({tuple(s[i * L:(i + 1) * L] - s[i * L]) for i in range(4)})
    return small * (1 - (types - 1) / 4 * .5)

def R(s):
    st = np.abs(np.diff(s)); leap = np.mean(st >= 3)
    return -abs(leap - .15) - .5 * abs(np.argmax(s) / N - .25)

def I1(s):
    st = np.diff(s); figs = {}
    for i in range(0, len(st) - 3):
        figs.setdefault(tuple(st[i:i + 4]), []).append(i)
    tot = 0.0
    for f, pos in figs.items():
        # non-overlapping reuses only
        kept = [pos[0]]
        for q in pos[1:]:
            if q >= kept[-1] + 4: kept.append(q)
        if len(kept) >= 2:
            tot += -sum(logp_step.get(int(x), -8) for x in f)
    return tot

P_NOISE = .2
def _loglik(y, songs):
    # y: (K, n) sung copies; songs: (M, n); key unknown: best over shifts -3..3 (likelihood summed over shifts)
    out = []
    for sh in range(-3, 4):
        d = np.abs(y[:, None, :] - (songs[None, :, :] + sh))
        ll = np.where(d == 0, np.log(1 - P_NOISE), np.where(d == 1, np.log(P_NOISE / 2), np.log(1e-4))).sum(-1)
        out.append(ll)
    out = np.array(out)
    m = out.max(0)
    return m + np.log(np.exp(out - m).sum(0))

def sing(s, K):
    noise = rng.choice([-1, 0, 1], size=(K, len(s)), p=[P_NOISE / 2, 1 - P_NOISE, P_NOISE / 2])
    return s[None, :] + noise

def info(s, others, K=24, window=None):
    songs = np.vstack([s[None, :], others])
    M = len(songs)
    if window is None:
        y = sing(s, K); ll = _loglik(y, songs)
    else:
        lls = []
        for k in range(K):
            i = rng.integers(0, N - window + 1); y = sing(s[i:i + window], 1)
            # the listener does not know where the line sits: best place in each song
            per = np.array([_loglik(y, songs[:, j:j + window]) for j in range(0, N - window + 1)])  # (places, 1, M)
            m = per.max(0); lls.append((m + np.log(np.exp(per - m).sum(0)))[0])
        ll = np.array(lls)
    post = ll[:, 0] - (ll.max(1) + np.log(np.exp(ll - ll.max(1, keepdims=True)).sum(1)))
    return float(np.mean(np.log2(M) + post / np.log(2)))

def retain(c):  # chance a line type is held a week later after c hearings (F3's shape, made-up constants)
    return 1 - .7 * .5 ** (c - 1)

def I2(s, others, K=24):
    """identity through the WHOLE give-back channel: a week later the listener holds each line type with chance
    retain(count) and sings each held line once, every note off by a degree with chance p; which song is it?"""
    songs = np.vstack([s[None, :], others]); M = len(songs)
    lines = [s[i * L:(i + 1) * L] for i in range(4)]
    keys = [tuple(x - x[0]) for x in lines]
    types = {}
    for k, x in zip(keys, lines): types.setdefault(k, [x, 0]); types[k][1] += 1
    tot = 0.0
    for _ in range(K):
        held = [x for x, c in types.values() if rng.random() < retain(c)]
        if not held: continue
        ll = np.zeros(M)
        for x in held:
            y = sing(x, 1)
            per = np.array([_loglik(y, songs[:, j * L:(j + 1) * L]) for j in range(4)])[:, 0, :]
            m = per.max(0); ll += m + np.log(np.exp(per - m).sum(0))
        post = ll[0] - (ll.max() + np.log(np.exp(ll - ll.max()).sum()))
        tot += np.log2(M) + post / np.log(2)
    return tot / K

def I3(s, others, K=16, w=5):
    """identity everywhere: from one w-note window at a random place, key and place unknown; the reading is the
    mean over windows (the song is itself in every part, or only in some)"""
    return info(s, others, K=K, window=w)

def shape(s):
    st = np.abs(np.diff(s)); h = np.bincount(st, minlength=10)[:10] / len(st); h = h[h > 0]
    return np.array([np.mean(st >= 3), np.argmax(s) / N, -(h * np.log2(h)).sum()])

def climb(measure, starts, g0, steps=250, mutual=False):
    S = [s.copy() for s in starts]
    for it in range(steps):
        for k in range(len(S)):
            others = np.vstack([POOL] + ([np.array([S[j] for j in range(len(S)) if j != k])] if mutual else []))
            f = (lambda x: measure(x, others)) if measure in (I2, I3) else measure
            cur = f(S[k]); t = S[k].copy()
            i = rng.integers(0, N); t[i] = int(np.clip(t[i] + rng.choice([-2, -1, 1, 2]), -7, 7))
            if G(t) >= g0 and f(t) > cur: S[k] = t
    return S

def report(name, before, after):
    def mpd(S): return np.mean([np.abs(np.diff(a) - np.diff(b)).sum() for i, a in enumerate(S) for b in S[i + 1:]])
    sb, sa = np.array([shape(s) for s in before]), np.array([shape(s) for s in after])
    print(f"{name:4s} pairwise step-distance {mpd(before):6.1f} -> {mpd(after):6.1f};  shape spread (leap share, peak place, step entropy) "
          f"{np.round(sb.std(0), 3)} -> {np.round(sa.std(0), 3)}")
    print(f"     mean leap share {sb[:,0].mean():.3f} -> {sa[:,0].mean():.3f};  give-back G mean {np.mean([G(s) for s in before]):.3f} -> {np.mean([G(s) for s in after]):.3f} (floor {G0:.3f})")

if __name__ == "__main__":
    starts = [culture_song() for _ in range(16)]
    g0 = min(G(s) for s in starts); globals()["G0"] = g0
    print("give-back floor g0 =", round(g0, 3), " pool", len(POOL))
    for name, m, kw in (("R", R, {}), ("I1", I1, {}), ("I2", I2, {"mutual": True, "steps": 80}), ("I3", I3, {"mutual": True, "steps": 80})):
        after = climb(m, starts, g0, **kw)
        report(name, starts, after)
        if m in (I2, I3):
            vals = [round(m(s, POOL), 2) for s in after[:4]]
            print("     first four climbers' value against the pool:", vals)
        sys.stdout.flush()
