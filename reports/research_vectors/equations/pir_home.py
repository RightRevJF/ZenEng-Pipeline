"""PIR of a listener who infers a moving home (HMM). Checks EQUATIONS.md part 5:
does the information the present carries about the future peak at a home that
persists but moves (an interior switch rate), and at a sharp-but-not-certain profile?
PIR_W(t) = I(x_t ; x_{t+1..t+W} | x_{<t}), exact over futures, averaged along sampled songs."""
import numpy as np, itertools, sys
rng = np.random.default_rng(0)

def model(K, q, rho):
    E = np.full((K, K), (1-q)/(K-1)); np.fill_diagonal(E, q)          # e[h, x]
    T = np.full((K, K), rho/(K-1)); np.fill_diagonal(T, 1-rho)        # T[h, h']
    return E, T

def seq_dist(pi, E, T, W):
    """distribution over x_{1..W} given state distribution pi at step 1"""
    K = len(pi); out = {}
    for xs in itertools.product(range(K), repeat=W):
        a = pi * E[:, xs[0]]
        for x in xs[1:]:
            a = (a @ T) * E[:, x]
        out[xs] = a.sum()
    return np.array(list(out.values()))

def H(p):
    p = p[p > 0]; return -(p*np.log2(p)).sum()

def pir_at(pi, E, T, W):
    # H(future | past) - sum_x p(x) H(future | past, x)
    fut = seq_dist(pi @ T, E, T, W)          # future starts one step later
    px = pi @ E
    hc = 0.0
    for x in range(len(pi)):
        post = pi * E[:, x]; post /= post.sum()
        hc += px[x] * H(seq_dist(post @ T, E, T, W))
    return H(fut) - hc, H(px)

def run(K, q, rho, W, n=400, burn=40):
    E, T = model(K, q, rho)
    h = rng.integers(K); pi = np.full(K, 1/K); pirs = []; ents = []
    for t in range(n):
        x = rng.choice(K, p=E[h])
        if t >= burn:
            b, e = pir_at(pi, E, T, W); pirs.append(b); ents.append(e)
        post = pi * E[:, x]; post /= post.sum(); pi = post @ T
        if rng.random() < rho: h = rng.choice([k for k in range(K) if k != h])
    return np.mean(pirs), np.mean(ents)

if __name__ == "__main__":
    K, W = 5, 3
    print("switch rate rho (q=0.6): mean PIR_W bits, mean entropy of next note")
    for rho in [0.0, 0.005, 0.02, 0.05, 0.1, 0.2, 0.4, 0.8]:
        b, e = run(K, 0.6, rho, W); print(f"  rho={rho:<6} PIR={b:.4f}  H={e:.3f}")
    print("profile sharpness q (rho=0.05)")
    for q in [0.2, 0.35, 0.5, 0.65, 0.8, 0.9, 0.97]:
        b, e = run(K, q, 0.05, W); print(f"  q={q:<5} PIR={b:.4f}  H={e:.3f}")
