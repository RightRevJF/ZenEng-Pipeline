"""Formulas window's question (15:13): does D1 (held identity) pushed with NO give-back floor go to one form?
Two channels: (a) the toy's (voice off by one degree with chance p, whatever the step); (b) A1's voice: the chance of a
wrong note grows with the size of the step into it (p = 0.1 + 0.08 x |step|, capped at 0.7). Made-up songs only."""
import numpy as np, sys
import id_toy as T
rng = T.rng

def sing_a1(s, K):
    st = np.abs(np.diff(np.concatenate([[s[0]], s])))
    p = np.minimum(.1 + .08 * st, .7)
    out = []
    for _ in range(K):
        flip = rng.random(len(s)) < p
        out.append(s + flip * rng.choice([-1, 1], len(s)))
    return np.array(out)

def form(s):
    keys = [tuple(s[i * 8:(i + 1) * 8] - s[i * 8]) for i in range(4)]
    return len(set(keys))

def run(channel):
    if channel == "a1": T.sing = sing_a1
    starts = [T.culture_song() for _ in range(12)]
    after = T.climb(T.I2, starts, g0=-1, steps=80, mutual=True)
    sh = np.array([T.shape(s) for s in after])
    print(f"channel {channel}: line types per song (1 = one line four times, 4 = all unlike) "
          f"{sorted(form(s) for s in starts)} -> {sorted(form(s) for s in after)}")
    print(f"   leap share mean {np.mean([T.shape(s)[0] for s in starts]):.3f} -> {sh[:,0].mean():.3f} (spread {sh[:,0].std():.3f}); "
          f"G {np.mean([T.G(s) for s in starts]):.3f} -> {np.mean([T.G(s) for s in after]):.3f}")
    sys.stdout.flush()

if __name__ == "__main__":
    run(sys.argv[1])
