"""J on the tune alone (first estimator for EQUATIONS part 2; harmony and rhythm not yet in Q).
Listener Q per note: a key HMM over 24 keys (Krumhansl-Kessler) with an interval-proximity prior (Q_style),
mixed with a fading first-order count model learned within the song (Q_self).
J term at note t = KL[ Q(next W notes | through x_t) || Q(next W notes | through x_{t-1}) ], W = 2, exact.
Returns J per note, and its split by running the same with Q_self switched off (J_style) ."""
import numpy as np, itertools
KK_MAJ = np.array([6.35,2.23,3.48,2.33,4.38,4.09,2.52,5.19,2.39,3.66,2.29,2.88])
KK_MIN = np.array([6.33,2.68,3.52,5.38,2.60,3.53,2.54,4.75,3.98,2.69,3.34,3.17])
PROF = np.array([np.roll(KK_MAJ,k) for k in range(12)]+[np.roll(KK_MIN,k) for k in range(12)])
PROF = PROF/PROF.sum(1,keepdims=True)                         # 24 x 12
IV = np.array([min(d,12-d) for d in range(12)])                # interval size mod octave
PROX = np.exp(-IV/2.0)                                         # sigma = 2 semitones (stated, not fitted)
STYLE = np.zeros((24,12,12))                                   # P_k(next | prev)
for k in range(24):
    for p in range(12):
        v = PROF[k]*np.roll(PROX,p); STYLE[k,p] = v/v.sum()
RHO, TAU_SELF, K0 = 1/32, 16.0, 2.0                            # key change per note; fading of counts; trust in counts

def step_model(C, use_self):
    """24 x 12 x 12 next-note model given counts C"""
    if not use_self: return STYLE
    n = C.sum(1, keepdims=True); w = n/(n+K0)
    S = (C+1e-3)/(C+1e-3).sum(1,keepdims=True)
    return w[None]*S[None] + (1-w[None])*STYLE

TR = np.full((24,24), RHO/23); np.fill_diagonal(TR, 1-RHO)

def fut(pi, last, M, W):
    """distribution over the next W pitch classes after `last`, keys mixed by pi (key held over the horizon)"""
    out = np.zeros(12**W)
    for idx, ys in enumerate(itertools.product(range(12), repeat=W)):
        pr = pi.copy(); prev = last
        for y in ys: pr = pr*M[:,prev,y]; prev = y
        out[idx] = pr.sum()
    return out

def kl(a,b): a=np.maximum(a,1e-15); b=np.maximum(b,1e-15); return float(np.sum(a*np.log2(a/b)))

def J(pcs, use_self=True, W=2):
    pi = np.full(24,1/24); C = np.zeros((12,12)); terms=[]
    for t in range(1,len(pcs)):
        prev, x = pcs[t-1], pcs[t]
        M = step_model(C, use_self); pi_p = pi@TR
        after_pi = pi_p*M[:,prev,x]; px = after_pi.sum(); after_pi/=px
        F_after = fut(after_pi@TR, x, M, W)
        F_before = np.zeros(12**W)
        for xx in range(12):
            w = pi_p*M[:,prev,xx]; s=w.sum(); F_before += s*fut((w/s)@TR, xx, M, W)
        terms.append(kl(F_after, F_before))
        C *= np.exp(-1/TAU_SELF); C[prev,x]+=1; pi = after_pi
    return np.array(terms)

def seqp(pi, last, M, ys):
    pr = pi.copy(); prev = last
    for y in ys: pr = pr*M[:,prev,y]; prev = y
    return pr.sum()

def Jreal(pcs, use_self=True, W=2):
    """the realized form: log2 Q(actual next W | through x_t) - log2 Q(actual next W | through x_{t-1}).
    Its expectation under Q is the PIR; on the song as it is, it pays only foretelling that came true."""
    pi = np.full(24,1/24); C = np.zeros((12,12)); terms=[]
    for t in range(1,len(pcs)-W):
        prev, x = pcs[t-1], pcs[t]; ys = pcs[t+1:t+1+W]
        M = step_model(C, use_self); pi_p = pi@TR
        a = pi_p*M[:,prev,x]; px = a.sum(); a/=px
        p_after = seqp(a@TR, x, M, ys)
        p_before = sum((lambda w: w.sum()*seqp((w/w.sum())@TR, xx, M, ys))(pi_p*M[:,prev,xx]) for xx in range(12))
        terms.append(np.log2(p_after/p_before))
        C *= np.exp(-1/TAU_SELF); C[prev,x]+=1; pi = a
    return np.array(terms)
