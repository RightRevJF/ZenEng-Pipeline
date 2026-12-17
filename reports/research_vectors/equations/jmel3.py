"""Q_full of RULE_order_check.md: jmel2's listener + metre-sharpened style + position-keyed song contexts."""
import numpy as np
from jmel import PROF, PROX, TR
ORD, KAPPA, TAU = 4, 0.5, 64.0
W8 = np.array([1, .13, .4, .13, 1, .13, .4, .13]); GAM = 1 + 2*W8; GAM[7] = 3.0
STY = np.zeros((8,24,12,12))
for pos in range(8):
    for k in range(24):
        for p in range(12):
            v = PROF[k]**GAM[pos]*np.roll(PROX,p); STY[pos,k,p] = v/v.sum()
def self_pred(hist, counts, base, pos):
    p = base
    for n in range(1, ORD+1):
        if len(hist) < n: break
        for key in (("free",)+tuple(hist[-n:]), (pos,)+tuple(hist[-n:])):
            c = counts.get(key)
            if c is not None: p = (c + KAPPA*p)/(c.sum() + KAPPA)
    return p
def seq_prob(pi, hist, counts, ys, t0):
    tot = 0.0
    for k in np.nonzero(pi>1e-9)[0]:
        pr = pi[k]; h = list(hist)
        for i,y in enumerate(ys):
            pos=(t0+i)%8; pr *= self_pred(h, counts, STY[pos,k,h[-1]], pos)[y]; h.append(y)
        tot += pr
    return tot
def Jreal(pcs, W=2, use_self=True):
    pi = np.full(24,1/24); counts = {}; terms=[]; fade=np.exp(-1/TAU)
    for t in range(1, len(pcs)-W):
        hist = pcs[:t]; x = pcs[t]; ys = pcs[t+1:t+1+W]; pos=t%8
        cnt = counts if use_self else {}
        pi_p = pi@TR
        Qn = np.array([pi_p[k]*self_pred(hist, cnt, STY[pos,k,hist[-1]], pos) for k in range(24)])
        after = Qn[:,x]/Qn[:,x].sum()
        p_after = seq_prob(after@TR, hist+[x], cnt, ys, t+1)
        p_before = sum(Qn[:,xx].sum()*seq_prob((Qn[:,xx]/Qn[:,xx].sum())@TR, hist+[xx], cnt, ys, t+1) for xx in range(12) if Qn[:,xx].sum()>1e-12)
        terms.append(np.log2(p_after/p_before))
        for c in counts.values(): c *= fade
        for n in range(1,ORD+1):
            if len(hist) >= n:
                for key in (("free",)+tuple(hist[-n:]), (pos,)+tuple(hist[-n:])):
                    counts.setdefault(key, np.zeros(12))[x] += 1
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
        j=Jreal(p)
        print(f"{n:<16} J {j.mean():+.3f}  first half {j[:len(j)//2].mean():+.3f}  second half {j[len(j)//2:].mean():+.3f}",flush=True)
