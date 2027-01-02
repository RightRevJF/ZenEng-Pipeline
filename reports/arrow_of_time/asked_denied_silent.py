"""Check of CANDIDATE_20: pairs of lines are asked to share a tune (A), denied it (D), or nothing is said. Forecasts K1-K4 came first."""
import itertools, statistics as st
from a_tune_points_once import plans
def steps(n):                                       # every way to cut n lines into steps
    for cut in itertools.product((0,1),repeat=n-1):
        s=[0]
        for c in cut: s.append(s[-1]+c)
        yield s
def pairset(p): return {(i,j) for i,j in itertools.combinations(range(len(p)),2) if p[i]==p[j]}
if __name__=='__main__':
    P=list(plans(8)); S=[pairset(p) for p in P]; K=[max(p)+1 for p in P]; allp=set(itertools.combinations(range(8),2))
    hit=sum(any(s==allp-pairset(w) for s in S) for w in steps(8)); print('K1 S = R can be had in',hit,'of',2**7)
    none=0; floor=[]; allowed=[]; least=[]; ceil=[]
    for c in itertools.product((0,1),repeat=4):     # joins 1-2, 2-3, 5-6, 6-7; the refrain lines stand alone
        s=[0]; 
        for x in (c[0],c[1],1,1,c[2],c[3],1): s.append(s[-1]+x)
        for a in range(3):
            for b in (4,5,6):
                A={(3,7),(a,b)}; D=pairset(s)|{(x,b) for x in range(b) if x!=a}
                ok=[i for i,q in enumerate(S) if A<=q and not q&D]
                if not ok: none+=1; continue
                k=min(K[i] for i in ok); floor.append(k); allowed.append(len(ok)); least.append(sum(K[i]==k for i in ok)); ceil.append(max(K[i] for i in ok))
    n=len(floor); print('songs',n,'| K2 none possible',none,'| K3 fewest tunes: mean',round(st.mean(floor),2),'spread',{k:floor.count(k) for k in sorted(set(floor))},'| most',set(ceil))
    print('K4 plans allowed: middle',st.median(allowed),'from',min(allowed),'to',max(allowed),'| with the fewest tunes: middle',st.median(least),'from',min(least),'to',max(least))
    # the example: lines 1,2 one step; 3 alone; refrain; 5,6 one step; 7 answers 3; refrain
    s=[0,0,1,2,3,3,4,5]; A={(3,7),(2,6)}; D=pairset(s)|{(x,6) for x in range(6) if x!=2}
    ok=[P[i] for i,q in enumerate(S) if A<=q and not q&D]; k=min(max(p)+1 for p in ok); nm=lambda p:''.join('ABCDEFGH'[c] for c in p)
    print('example: allowed',len(ok),'| fewest',k,[nm(p) for p in ok if max(p)+1==k],'| verse two on verse one\'s tune among the allowed',[nm(p) for p in ok if p[:4]==p[4:]])
    # only safe leaves, two-valued (candidate 20 read strictly): every shared pair not asked is told falsely
    print('read strictly, A B C D A B C D tells falsely',len(pairset((0,1,2,3,0,1,2,3))-A),'pairs')
