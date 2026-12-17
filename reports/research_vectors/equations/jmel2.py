"""J (realized form) with a variable-order song model (PPM-like blend of orders 1..4, as IDyOM's short-term model),
on top of the key-HMM style model. Made-up tunes only."""
import numpy as np
from collections import defaultdict
from jmel import STYLE, TR
ORD, KAPPA, TAU = 4, 0.5, 64.0
def self_pred(hist, counts, base):
    """base: 12-vector (style forecast); blend orders 1..ORD over the song's own counts"""
    p = base
    for n in range(1, ORD+1):
        if len(hist) < n: break
        c = counts[n].get(tuple(hist[-n:]))
        if c is None: continue
        N = c.sum(); p = (c + KAPPA*p)/(N + KAPPA)
    return p
def Q_next(pi, hist, counts):
    """joint over (key, next): returns 24x12 matrix  pi(k) * P(next | k, hist)"""
    prev = hist[-1]; out = np.zeros((24,12))
    for k in range(24):
        out[k] = pi[k]*self_pred(hist, counts, STYLE[k,prev])
    return out
def seq_prob(pi, hist, counts, ys):
    """P(ys | hist), keys mixed, key held over the horizon, counts not updated inside the horizon"""
    tot = 0.0
    for k in np.nonzero(pi>1e-9)[0]:
        pr = pi[k]; h = list(hist)
        for y in ys:
            pr *= self_pred(h, counts, STYLE[k,h[-1]])[y]; h.append(y)
        tot += pr
    return tot
def Jreal(pcs, W=2, use_self=True):
    pi = np.full(24,1/24); counts = {n: defaultdict(lambda: np.zeros(12)) for n in range(1,ORD+1)}
    counts = {n: {} for n in range(1,ORD+1)}; terms=[]; fade=np.exp(-1/TAU)
    for t in range(1, len(pcs)-W):
        hist = pcs[:t]; x = pcs[t]; ys = pcs[t+1:t+1+W]
        cnt = counts if use_self else {n:{} for n in range(1,ORD+1)}
        pi_p = pi@TR; Qn = Q_next(pi_p, hist, cnt)
        after = Qn[:,x]/Qn[:,x].sum()
        p_after = seq_prob(after@TR, hist+[x], cnt, ys)
        p_before = 0.0
        for xx in range(12):
            w = Qn[:,xx]; s = w.sum()
            if s < 1e-12: continue
            p_before += s*seq_prob((w/s)@TR, hist+[xx], cnt, ys)
        terms.append(np.log2(p_after/p_before))
        for n in range(1,ORD+1):                      # learn x in its contexts, fading
            for c in counts[n].values(): c *= fade
            if len(hist) >= n:
                key = tuple(hist[-n:]); counts[n].setdefault(key, np.zeros(12))[x] += 1
        pi = after
    return np.array(terms)
if __name__ == "__main__":
    C,D,E,F,G,A,B=0,2,4,5,7,9,11
    a=[C,D,E,C,E,F,G,G]; a2=[C,D,E,C,E,D,C,C]; b=[G,A,G,F,E,D,E,G]; b2=[G,A,G,F,E,D,C,C]
    tune=a+a2+b+b2+a+a2+b+b2; rng=np.random.default_rng(1); bars=[tune[i:i+4] for i in range(0,64,4)]
    probes={"tune":tune,"retrograde":tune[::-1],"vamp":[C,E,G,E,F,A,G,E]*8,"repeat a x8":a*8,
        "re-dealt 0":[x for i in rng.permutation(16) for x in bars[i]],"re-dealt 1":[x for i in rng.permutation(16) for x in bars[i]],
        "re-dealt 2":[x for i in rng.permutation(16) for x in bars[i]]}
    t=list(tune)
    for i in rng.choice(64,6,replace=False): t[i]=int(rng.integers(12))
    probes["6 wrong notes"]=t
    probes["random in key"]=[int(rng.choice([0,2,4,5,7,9,11])) for _ in range(64)]
    for n,p in probes.items():
        j=Jreal(p); js=Jreal(p,use_self=False)
        print(f"{n:<16} J {j.mean():+.3f}  J_style {js.mean():+.3f}  first half {j[:len(j)//2].mean():+.3f}  second half {j[len(j)//2:].mean():+.3f}",flush=True)
