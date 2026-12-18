"""U of RULE_units_check.md, exactly as written."""
import numpy as np
from jmel import PROF
KAPPA=0.5
def home(pcs): return int(np.argmax(np.log(PROF)[:, pcs].sum(1)))
def triad(k):
    t=k%12; return {t,(t+4)%12,(t+7)%12} if k<12 else {t,(t+3)%12,(t+7)%12}
def units(pcs):
    T=triad(home(pcs)); us=[]; start=0
    for i in range(1,len(pcs)):
        if pcs[i]==pcs[i-1] and pcs[i] in T and i%8 in (3,7):
            us.append(tuple(pcs[start:i+1])); start=i+1
    return us
def U(pcs):
    us=units(pcs); D=len(pcs)
    if not us: return 0.0, 0, 0.0, 0.0
    counts={}; labels=[]; c_new=0.0; c_l1=0.0; c_lab=0.0
    for m,u in enumerate(us):
        new_cost=-np.log2(1/(m+1))+len(u)*np.log2(12); c_new+=new_cost
        if u in counts: c=-np.log2(counts[u]/(m+1)); c_l1+=c; c_lab+=c
        else: c_l1+=new_cost; c_lab+=-np.log2(1/(m+1))
        counts[u]=counts.get(u,0)+1; labels.append(u)
    # level 2: blended order 1-2 over labels, down to the CRP
    seen={}; ctx={}; c_l2=0.0
    for m,u in enumerate(labels):
        alph=list(seen.keys())+["NEW"]
        p0={a:(seen[a]/(m+1) if a!="NEW" else 1/(m+1)) for a in alph}
        p=dict(p0)
        for n in (1,2):
            if m>=n:
                key=tuple(labels[m-n:m]); c=ctx.get(key)
                if c:
                    N=sum(c.values()); p={a:(c.get(a,0)+KAPPA*p[a])/(N+KAPPA) for a in alph}
        target=u if u in seen else "NEW"; c_l2+=-np.log2(p[target])
        seen[u]=seen.get(u,0)+1
        for n in (1,2):
            if m>=n: ctx.setdefault(tuple(labels[m-n:m]),{}); ctx[tuple(labels[m-n:m])][u]=ctx[tuple(labels[m-n:m])].get(u,0)+1
    s1=c_new-c_l1; s2=c_lab-c_l2
    return (s1+s2)/D, len(us), s1, s2
v1=[7,11,2,11,0,11,9,9]; v1b=[7,11,2,11,9,6,7,7]; w1=[2,4,2,0,11,0,2,2]; w1b=[2,4,6,4,2,6,7,7]
x1=[4,7,6,4,11,9,7,7]; x1b=[4,7,6,4,3,6,4,4]; y1=[11,0,11,9,7,9,11,11]; y1b=[11,0,2,0,11,3,4,4]
V=(v1+v1b+w1+w1b)*2; X=(x1+x1b+y1+y1b)*2
def probes(T,kp):
    rng=np.random.default_rng(11); bars=[T[i:i+4] for i in range(0,64,4)]; out={"tune":T,"retrograde":T[::-1]}
    for s in range(3): out[f"re-dealt {s}"]=[x for i in rng.permutation(16) for x in bars[i]]
    t=list(T)
    for i in rng.choice(64,6,replace=False): t[i]=int(rng.integers(12))
    out["6 wrong notes"]=t; out["random in key"]=[int(rng.choice(kp)) for _ in range(64)]
    return out
if __name__=="__main__":
    for name,T,kp in (("V (G major)",V,[7,9,11,0,2,4,6]),("X (E minor)",X,[4,6,7,9,11,0,2])):
        print(name)
        for n,s in probes(T,kp).items():
            u,k,s1,s2=U(s); print(f"  {n:<14} U {u:.3f}  units {k:<3} level1 {s1:6.1f}  level2 {s2:6.1f}")
    for n,s in (("vamp",[7,11,2,11,0,4,2,11]*8),("v1 x8",v1*8)):
        u,k,s1,s2=U(s); print(f"  {n:<14} U {u:.3f}  units {k:<3} level1 {s1:6.1f}  level2 {s2:6.1f}")
