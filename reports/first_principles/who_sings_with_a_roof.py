"""A56 with the roof in (judging research, 1 Jan 02:27: a hearer takes in at most c at a hearing, so a line heard r times tells at most r*c).
By hand: the best line costs the LESSER of two amounts: what its price allows, S'(e) = theta*n*r/M, and what can be taken in, S(e) = r*c.
FORECASTS, before the run:
 1. sung oftener is NOT always plainer: where the roof binds, the line sung three times by one is dearer than the line sung once. (Theirs; reproduced.)
 2. for the same number of singings, the line sung by more voices is never the dearer, whatever c, theta and M. It may be the same.
 3. so (verse less refrain) is never smaller in a joined song than in a solo one, whatever c. That is what RULE_who_sings stakes, and its sign does not hang on c; its size does, down to nothing.
 4. a line sung once by one is never fuller than one hearing: with a low roof it is as plain as a line sung once by all.
"""
import itertools, math
from collections import Counter
W=Counter(sum(l[i]<l[j] for i,j in itertools.combinations(range(6),2)) for l in itertools.permutations(range(6)))
def g(t):
    z=sum(w*math.exp(-t*e) for e,w in W.items()); m=sum(e*w*math.exp(-t*e) for e,w in W.items())/z
    return m,(math.log(z)+t*m)/math.log(2)
def line(theta,n,r,M,c):
    t=theta*n*r/M; m,S=g(t)
    if S<=r*c: return m
    lo,hi=t,300.
    for _ in range(100):
        mid=(lo+hi)/2
        if g(mid)[1]>r*c: lo=mid
        else: hi=mid
    return g(hi)[0]
bad2=bad3=turn=same=tot=0
for theta in (.1,.3,1,3):
    for M in (2,5,20,200):
        for c in [x/4 for x in range(1,48)]:
            for r in (1,2,3,4,8):
                a=[line(theta,n,r,M,c) for n in (1,max(1,M//2),M)]; bad2+= a[1]>a[0]+1e-6 or a[2]>a[1]+1e-6
            v=line(theta,1,1,M,c); rs,rj=line(theta,1,3,M,c),line(theta,M,3,M,c); tot+=1
            bad3+=(v-rj)<(v-rs)-1e-6; same+=abs(rj-rs)<1e-3; turn+=rs>v+1e-6
print('settings',tot,'| more voices ever dearer at the same singings:',bad2,'| joined gap ever smaller than solo gap:',bad3,'| gaps the same:',same,'| solo refrain dearer than its verse:',turn)
print('M=20, price 1: roof c | verse, one, once | refrain, one, three times | refrain, all, three times | all, once')
for c in (1,2,3,4,6,8,10): print('  ',c,[round(line(1,n,r,20,c),2) for n,r in ((1,1),(1,3),(20,3),(20,1))])
