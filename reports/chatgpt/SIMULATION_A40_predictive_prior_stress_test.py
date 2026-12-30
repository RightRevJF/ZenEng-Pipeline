#!/usr/bin/env python3
"""SIMULATION ONLY: no participant data and no musical-quality claims.
Rebuilds the 505 A-A-B-A songs from A40. Six-note lines permute 0..5;
dear(p) counts pairs i<j with p[j]>p[i]. A has dear=1; B has dear=7.
Four synthetic priors are trained on 3,000 generated lines each, with all
106 target lines withheld. Scores condition on the known dear class and
count each distinct line identity once (returns/form held fixed).
Requires numpy and scipy.
"""
from itertools import permutations, combinations
from collections import Counter
import math
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.stats import spearmanr

SEED, N = 12345, 3000
ALL = list(permutations(range(6)))
def dear(p):
    return sum(p[j] > p[i] for i,j in combinations(range(6),2))
A = [p for p in ALL if dear(p)==1]
B = [p for p in ALL if dear(p)==7]
HOLDOUT = set(A+B)
SONGS = [(a,b) for a in A for b in B]

def sample_step(rng, lam):
    p=[int(rng.integers(6))]; used={p[0]}
    while len(p)<6:
        av=[j for j in range(6) if j not in used]
        w=np.exp(-lam*np.abs(np.array(av)-p[-1]))
        p.append(int(rng.choice(av,p=w/w.sum()))); used.add(p[-1])
    return tuple(p)

def sample_contour(rng,q):
    p=[int(rng.integers(6))]; used={p[0]}; lastdir=None
    while len(p)<6:
        av=[j for j in range(6) if j not in used]; prev=p[-1]
        ds={1:[j for j in av if j>prev],-1:[j for j in av if j<prev]}
        possible=[d for d,v in ds.items() if v]
        if lastdir is None or len(possible)==1:
            pd={d:1/len(possible) for d in possible}
        else:
            raw={d:(q if d==lastdir else 1-q) for d in possible}
            z=sum(raw.values()); pd={d:v/z for d,v in raw.items()}
        d=int(rng.choice(possible,p=[pd[d] for d in possible]))
        nxt=int(rng.choice(ds[d])); p.append(nxt); used.add(nxt); lastdir=d
    return tuple(p)

def sample_home(rng,p0):
    last=0 if rng.random()<p0 else int(rng.integers(1,6))
    first=[x for x in range(6) if x!=last]; rng.shuffle(first)
    return tuple(first+[last])

def train(kind,seed):
    rng=np.random.default_rng(seed); out=[]
    while len(out)<N:
        if kind=="step": p=sample_step(rng,.8)
        elif kind=="contour": p=sample_contour(rng,.8)
        elif kind=="home": p=sample_home(rng,.7)
        elif kind=="uniform": p=tuple(rng.permutation(6))
        else: raise ValueError(kind)
        if p not in HOLDOUT: out.append(p)
    return out

def lp_step(p,lam):
    lp=-math.log2(6); used={p[0]}
    for prev,nxt in zip(p,p[1:]):
        av=[j for j in range(6) if j not in used]
        w=np.exp(-lam*np.abs(np.array(av)-prev))
        lp+=math.log2(float(w[av.index(nxt)]/w.sum())); used.add(nxt)
    return lp

def lp_contour(p,q):
    lp=-math.log2(6); used={p[0]}; lastdir=None
    for prev,nxt in zip(p,p[1:]):
        av=[j for j in range(6) if j not in used]
        ds={1:[j for j in av if j>prev],-1:[j for j in av if j<prev]}
        possible=[d for d,v in ds.items() if v]; d=1 if nxt>prev else -1
        if lastdir is None or len(possible)==1: pd=1/len(possible)
        else:
            raw={dd:(q if dd==lastdir else 1-q) for dd in possible}
            pd=raw[d]/sum(raw.values())
        lp+=math.log2(pd/len(ds[d])); used.add(nxt); lastdir=d
    return lp

def lp_home(p,p0):
    return math.log2((p0 if p[-1]==0 else (1-p0)/5)/120)

def main():
    assert (len(A),len(B),len(SONGS))==(5,101,505)
    tr={k:train(k,SEED+i) for i,k in enumerate(("step","contour","home","uniform"))}
    lam=float(minimize_scalar(lambda x:-sum(lp_step(p,x) for p in tr["step"]),
                              bounds=(0,2),method="bounded",
                              options={"xatol":1e-5}).x)
    same=opp=0
    for p in tr["contour"]:
        lastdir=None; used={p[0]}
        for prev,nxt in zip(p,p[1:]):
            av=[j for j in range(6) if j not in used]
            possible=[d for d in (1,-1) if any((j>prev if d==1 else j<prev) for j in av)]
            d=1 if nxt>prev else -1
            if lastdir is not None and len(possible)==2:
                if d==lastdir: same+=1
                else: opp+=1
            lastdir=d; used.add(nxt)
    q=same/(same+opp)
    p0=sum(p[-1]==0 for p in tr["home"])/N
    def lp(p,m):
        return {"uniform":-math.log2(720),"step":lp_step(p,lam),
                "contour":lp_contour(p,q),"home":lp_home(p,p0)}[m]
    # Condition each line probability on its known dear-cost class.
    norms={m:{d:sum(2**lp(p,m) for p in ALL if dear(p)==d) for d in (1,7)}
           for m in ("uniform","step","contour","home")}
    scores={}
    for m in norms:
        scores[m]=np.array([
            -lp(a,m)+math.log2(norms[m][1])-lp(b,m)+math.log2(norms[m][7])
            for a,b in SONGS])
    print("SIMULATION ONLY; no participant data or quality labels.")
    print(f"A={len(A)}, B={len(B)}, A-A-B-A songs={len(SONGS)}; train/model={N}")
    print(f"fitted step lambda={lam:.4f}; contour persistence q={q:.4f}; home-ending p0={p0:.4f}")
    for m,v in scores.items():
        c=Counter(np.round(v,9)); ties=sum(n*(n-1)//2 for n in c.values())
        total=len(v)*(len(v)-1)//2
        print(f"{m:7s}: {len(c)} score classes; {100*(total-ties)/total:.2f}% "
              f"pairs separated; mean={v.mean():.3f}, SD={v.std():.3f}, "
              f"range={v.min():.3f}..{v.max():.3f} bits")
    for a,b in (("step","contour"),("step","home"),("contour","home")):
        print(f"Spearman {a}/{b}: {spearmanr(scores[a],scores[b]).statistic:.3f}")
    # Largest clear ranking reversal between stepwise and contour models.
    best=None
    for i in range(505):
        for j in range(i+1,505):
            ds=scores["step"][i]-scores["step"][j]
            dc=scores["contour"][i]-scores["contour"][j]
            if ds*dc<0:
                strength=min(abs(ds),abs(dc))
                if best is None or strength>best[0]: best=(strength,i,j)
    _,i,j=best
    print("Reversal pair:")
    print(f"1 A={SONGS[i][0]} B={SONGS[i][1]}")
    print(f"2 A={SONGS[j][0]} B={SONGS[j][1]}")
    print(f"step: {scores['step'][i]:.3f} vs {scores['step'][j]:.3f} bits")
    print(f"contour: {scores['contour'][i]:.3f} vs {scores['contour'][j]:.3f} bits")
    print("Lower surprisal means more expected under that prior, not better.")

if __name__=="__main__": main()
