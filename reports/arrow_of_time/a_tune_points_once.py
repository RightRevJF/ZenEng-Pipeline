"""A tune points to one line only at its second coming. Plans only. Forecasts E1-E3 came first."""
import itertools, collections
from fractions import Fraction as F
def plans(n):                                  # every way of sharing tunes: restricted growth strings
    def go(p,k):
        if len(p)==n: yield tuple(p); return
        for c in range(k+1): yield from go(p+[c],max(k,c+1))
    yield from go([0],1)
def right(p,a,b):                              # best chance to name a, going by b's tune alone (lines counted from 0)
    m=sum(p[i]==p[b] for i in range(b)); return F(1,m) if p[a]==p[b] else F(0)
def dice(f=.8):                                # rule 818 as written (map_words_plans.py)
    d=collections.Counter()
    def go(i,lab,pr,k):
        if i==4: d[tuple(lab)]+=pr; return
        j=i-2 if i>=2 else 0
        go(i+1,lab+[lab[j]],pr*f,k); go(i+1,lab+[k],pr*(1-f),k+1)
    go(1,[0],1.0,1); return d
if __name__=='__main__':
    P=list(plans(8)); print('plans of eight lines',len(P))
    # by hand, checked
    bad=0
    for p in P:
        for a,b in itertools.combinations(range(8),2):
            exact=right(p,a,b)==1; first=p.index(p[b])==a and p[:b].count(p[b])==1; bad+=exact!=first
    print('exact without being first and second coming, or the other way',bad)
    apart=[0,0]; touch=0
    pairs=list(itertools.combinations(range(8),2))
    for x,y in itertools.combinations(pairs,2):
        both=sum(right(p,*x)==1 and right(p,*y)==1 for p in P)
        if set(x)&set(y): touch+=both>0
        else: apart[0]+=both>0; apart[1]+=1
    print('two pairs sharing no line, some plan exact for both:',apart[0],'of',apart[1],'| pairs sharing a line, ever both exact:',touch)
    tot=collections.defaultdict(set)
    for p in P: tot[sum(F(1,1)*(1 if p[b] in p[:b] else 0)*F(sum(p[i]==p[b] for i in range(b)),1)*F(1,max(1,sum(p[i]==p[b] for i in range(b))))*F(1,max(1,sum(p[i]==p[b] for i in range(b)))) for b in range(8))].add(tuple(sorted(collections.Counter(p).values(),reverse=True)))
    top=max(tot); print('most named rightly in all',float(top),'by plans with tunes sung',sorted(tot[top]),'| loop',float([k for k in tot if (8,) in tot[k]][0]))
    # E1
    D=dice(); e=sum(w*sum(float(right(v+v,j,4+j)) for j in range(4))/4 for v,w in D.items()); print('E1 engine as written',round(100*e,1),{''.join('ABCD'[c] for c in v):round(100*w,1) for v,w in D.items()})
    for v in ((0,0,0,0),(0,0,1,0),(0,1,0,1),(0,0,0,1),(0,1,2,3)): print('  ',''.join('ABCD'[c] for c in v),'twice, lines 1 to 4:',[str(right(v+v,j,4+j)) for j in range(4)])
    # E2, E3
    ex=sh=0
    for p in P:
        for a,b in pairs: r=right(p,a,b); ex+=r==1; sh+=r>0
    n=len(P)*len(pairs); print('E2 exact',round(100*ex/n,1),'| b has a\'s tune',round(100*sh/n,1),'| E3 exact among those',round(100*ex/sh,1))
    c=collections.Counter(str(right(p,2,6)) for p in P); print('line 7 answering line 3:',{k:round(100*v/len(P),1) for k,v in c.most_common()})
