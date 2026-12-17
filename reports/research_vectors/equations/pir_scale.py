"""Does J (W=1, realized KL of the forecast) favour a small alphabet when the listener must
learn the song's own transitions within the song, with fading memory (time constant tau events)?
Song: each of A symbols has a preferred successor (a random cycle) with prob q, else uniform.
Listener: decayed counts + flat prior alpha (the style knows nothing of this song's rules)."""
import numpy as np
def run(A, tau, q=0.7, N=200, alpha=0.5, seeds=40):
    out=[]
    for s in range(seeds):
        rng=np.random.default_rng(s); perm=rng.permutation(A)
        P=np.full((A,A),(1-q)/(A-1)); P[np.arange(A),perm]=q
        C=np.zeros((A,A)); x_prev=rng.integers(A); x=rng.choice(A,p=P[x_prev]); C[x_prev,x]+=1
        tot=0.0
        for t in range(N):
            M=(C+alpha)/(C+alpha).sum(1,keepdims=True)
            x_next=rng.choice(A,p=P[x])
            before=M[x_prev]@M          # forecast of x_{t+1} before hearing x_t
            after=M[x]                  # after hearing x_t
            tot+=np.sum(after*np.log2(after/before))
            C*= (1-1/tau); C[x,x_next]+=1; x_prev, x = x, x_next
        out.append(tot/N)
    return np.mean(out)
for tau in [16,32,64,128]:
    print(f"tau={tau:>3}: "+"  ".join(f"A{A}:{run(A,tau):.3f}" for A in [2,3,4,5,6,7,8,10,12,16]),flush=True)
