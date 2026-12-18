"""Phi of RULE_phi_check.md: (1/D) sum_t a_t j_t, with jmel3's listener unchanged; a_t = leaky integral
(tau_ANT = 4 beats; one note = one beat here) of d = -log2 b(home) before each note."""
import numpy as np
import jmel3
from jmel3 import STY, self_pred, seq_prob, ORD, TAU
from jmel import PROF, TR
TAU_ANT = 4.0
def home(pcs):
    return int(np.argmax(np.log(PROF)[:, pcs].sum(1)))
def run(pcs, W=2):
    h = home(pcs); pi = np.full(24,1/24); counts = {}; js=[]; As=[]; a=0.0; fade=np.exp(-1/TAU); lam=np.exp(-1/TAU_ANT)
    for t in range(1, len(pcs)-W):
        hist = pcs[:t]; x = pcs[t]; ys = pcs[t+1:t+1+W]; pos=t%8
        pi_p = pi@TR
        d = -np.log2(max(pi_p[h],1e-12)); a = lam*a + (1-lam)*d
        Qn = np.array([pi_p[k]*self_pred(hist, counts, STY[pos,k,hist[-1]], pos) for k in range(24)])
        after = Qn[:,x]/Qn[:,x].sum()
        p_after = seq_prob(after@TR, hist+[x], counts, ys, t+1)
        p_before = sum(Qn[:,xx].sum()*seq_prob((Qn[:,xx]/Qn[:,xx].sum())@TR, hist+[xx], counts, ys, t+1) for xx in range(12) if Qn[:,xx].sum()>1e-12)
        js.append(np.log2(p_after/p_before)); As.append(a)
        for c in counts.values(): c *= fade
        for n in range(1,ORD+1):
            if len(hist) >= n:
                for key in (("free",)+tuple(hist[-n:]), (pos,)+tuple(hist[-n:])):
                    counts.setdefault(key, np.zeros(12))[x] += 1
        pi = after
    js=np.array(js); As=np.array(As)
    return (As*js).mean(), js.mean(), (As*js)[len(js)//2:].mean()
p1=[2,4,6,7,9,7,6,4]; p1b=[2,4,6,7,6,4,2,2]; q1=[9,11,9,7,6,7,9,9]; q1b=[9,11,1,2,4,1,2,2]
r1=[9,0,11,9,4,9,11,0]; r1b=[9,0,11,9,8,9,9,9]; s1=[4,5,4,2,0,2,4,4]; s1b=[4,5,7,5,4,8,9,9]
P=(p1+p1b+q1+q1b)*2; R=(r1+r1b+s1+s1b)*2
def probes(T, keypcs):
    rng=np.random.default_rng(7); bars=[T[i:i+4] for i in range(0,64,4)]; out={"tune":T,"retrograde":T[::-1]}
    for s in range(3): out[f"re-dealt {s}"]=[x for i in rng.permutation(16) for x in bars[i]]
    t=list(T)
    for i in rng.choice(64,6,replace=False): t[i]=int(rng.integers(12))
    out["6 wrong notes"]=t; out["random in key"]=[int(rng.choice(keypcs)) for _ in range(64)]
    return out
if __name__=="__main__":
    for name,T,kp in (("P (D major)",P,[2,4,6,7,9,11,1]),("R (A minor)",R,[9,11,0,2,4,5,7,8])):
        print(name)
        for n,s in probes(T,kp).items():
            ph,j,ph2=run(s); print(f"  {n:<14} Phi {ph:+.3f}   J {j:+.3f}",flush=True)
    for n,s in (("vamp",[2,6,9,6,7,11,9,6]*8),("p1 x8",p1*8)):
        ph,j,ph2=run(s); print(f"  {n:<14} Phi {ph:+.3f}   J {j:+.3f}   Phi second half {ph2:+.3f}",flush=True)
