"""Sketch: a generator whose phrase ends are carried only by returns of whole lines (G_R), its exact ideal at memory M,
and toy listeners, to show a P3 floor can fail. Toy only; no window's system."""
import random, math, sys
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'P_proof_instruments'))
from ceiling import auc, dprime
K=(2,3,4,5,6); PK=[1/len(K)]*len(K); Q=.85; R=.05; NL=8
def gen(rng):
    k=rng.choice(K); ph=rng.randrange(k)  # song may start mid-phrase
    lines=[]; final=[]; uid=[0]
    def fresh(): uid[0]+=1; return ('L',uid[0])
    open_idx=None; kk=k; pos=ph
    for j in range(NL):
        if pos==0: open_idx=j; ln=fresh()
        elif pos==kk-1: ln=lines[open_idx] if (open_idx is not None and rng.random()<Q) else fresh()
        else: ln=lines[open_idx] if (open_idx is not None and rng.random()<R) else fresh()
        lines.append(ln); final.append(pos==kk-1)
        pos+=1
        if pos==kk: pos=0; kk=rng.choice(K)
    return lines, final
# the ideal: exact Bayes over the hidden phrase plan, by forward pass over (k, pos, opening index)
def ideal(lines, t, M, hear):
    """P(line t final). hear=True: line t heard; else only lines < t. Holds lines max(0,t-M)..(t or t-1)."""
    lo=max(0,t-M); last=t if hear else t-1
    # state: (kk, pos, open) where open = index of current phrase opening or None (before song)
    st={}
    for k,p in zip(K,PK):
        for ph in range(k): st[(k,ph,None if ph>0 else 0)]=st.get((k,ph,None if ph>0 else 0),0)+p/k
    def obs_lik(j,kk,pos,op):
        if j<lo or j>last: return 1.0
        held=[i for i in range(lo,j) ]
        match=[i for i in held if lines[i]==lines[j]]
        vis = op is not None and op>=lo and op<j
        if pos==0: pr=0
        elif pos==kk-1: pr=Q
        else: pr=R
        if not vis: pr=0
        if match: return pr if (op in match) else 1e-12
        return 1-pr
    for j in range(t+1):
        # weight by observation at j
        st={s:w*obs_lik(j,*s) for s,w in st.items()}
        if j==t: break
        nxt={}
        for (kk,pos,op),w in st.items():
            if pos+1<kk: s=(kk,pos+1,op); nxt[s]=nxt.get(s,0)+w
            else:
                for k2,p in zip(K,PK): s=(k2,0,j+1); nxt[s]=nxt.get(s,0)+w*p
        st=nxt
    num=sum(w for (kk,pos,op),w in st.items() if pos==kk-1); den=sum(st.values())
    return num/den
rng=random.Random(20261226); songs=[gen(rng) for _ in range(240)]
qs=[(L,F,t) for L,F in songs for t in range(1,NL)]; truth=[F[t] for L,F,t in qs]
print('questions',len(qs),'yes',sum(truth))
for hear in (True,False):
    row=[]
    for M in range(0,8):
        sc=[ideal(L,t,M,hear) for L,F,t in qs]; row.append(round(dprime(auc(sc,truth)),2))
    print('hear' if hear else 'foretell', 'd_ideal(M=0..7)', row)
# toys: end-degree listener (end degrees uniform: carries nothing) ; count listener; matches-only listener ignoring phase
r2=random.Random(5); deg=[r2.random() for _ in qs]
print('toy end-degree d', round(dprime(auc(deg,truth)),2))
print('toy count-only d', round(dprime(auc([t for L,F,t in qs],truth)),2))
m3=[1.0 if L[t] in L[max(0,t-3):t] else 0.0 for L,F,t in qs]
print('toy any-return-in-last-3 d', round(dprime(auc(m3,truth)),2))
