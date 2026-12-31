import math, itertools
from scipy.special import digamma
from collections import Counter
K=3
def g(a): return (digamma(a+1)-math.log(a))/math.log(2)
def kl2(p,q):
    return sum(a*math.log2(a/b) for a,b in ((p,q),(1-p,1-q)) if a>0)
def run(songs_seq, q0=0.5, fixq=None):
    """songs_seq: list of hearings (each a string); learner keeps counts across hearings.
    returns per-hearing totals: lesson total, trust lesson, q at end, and per-line q"""
    c1=Counter(); r1=Counter(); c0=Counter(); n0=0
    q=q0; out=[]
    for h in songs_seq:
        tot=0; tr=0
        # first line given: book0 counts it? take: book0 sees it as a datum (given, not predicted) -> count it without lesson
        pass
        for a,b in zip(h,h[1:]):
            p1=(c1[(a,b)]+.5)/(r1[a]+K/2); p0=(c0[b]+.5)/(n0+K/2)
            L1=g(c1[(a,b)]+.5)-g(r1[a]+K/2); L0=g(c0[b]+.5)-g(n0+K/2)
            qn=q*p1/(q*p1+(1-q)*p0)
            if fixq is not None: qn=q=fixq
            tr+=kl2(qn,q); tot+=kl2(qn,q)+qn*L1+(1-qn)*L0
            q=qn; c1[(a,b)]+=1; r1[a]+=1; c0[b]+=1; n0+=1
        out.append((tot,tr,q))
    return out
for s in ('AAAAAAAA','ABCABCAB','AABACABA','ABACABAA'):
    print(s, 'first-hearing lesson %.2f'%run([s])[0][0], 'q after 1st %.2f, 3rd %.2f'%(run([s])[0][2], run([s]*3)[2][2]))
# the claim: with trust held still, no arrow. Test forms that begin and end on different lines
def forms(n):
    def rec(p,m):
        if len(p)==n: yield ''.join(p); return
        for k in range(min(m+1,K)): yield from rec(p+[chr(65+k)],max(m,k+1))
    yield from rec([],0)
def canon(x):
    m={};r=[]
    for ch in x:
        if ch not in m: m[ch]=chr(65+len(m))
        r.append(m[ch])
    return ''.join(r)
worst=(0,None); same_end=0; n_tot=0; worst_same=0
for x in forms(8):
    xr=canon(x[::-1])
    for c in (0.3,0.5,0.9):
        d=run([x],fixq=c)[0][0]-run([xr],fixq=c)[0][0]
        if x[0]==x[-1]: worst_same=max(worst_same,abs(d))
        elif abs(d)>worst[0]: worst=(abs(d),(x,c,round(d,3)))
print('trust held still: largest arrow, songs that end where they began:', worst_same)
print('trust held still: largest arrow, songs that do not:', worst)
# finding time table
for s in ('ABCABCAB','ABACABAC','AABACABA','AABAAABA'):
    o=run([s]*40)
    sure=next((j+1 for j,(t,tr,q) in enumerate(o) if q>=0.95),None)
    peak=max(range(40),key=lambda j:o[j][1])+1
    print(s,'sure (19 to 1) at hearing',sure,' trust lesson greatest at hearing',peak, ' trust lessons:',[round(o[j][1],2) for j in range(6)])
print('--- log2 odds for the rule, after each hearing (starting at 0)')
for s in ('ABCABCAB','ABACABAC','AABACABA','AABAAABA'):
    o=run([s]*12)
    lo=[math.log2(q/(1-q)) if q<1 else float('inf') for _,_,q in o]
    d=[round(lo[i]-lo[i-1],2) for i in range(1,len(lo))]
    print(s,[round(v,1) for v in lo[:10]],' gain per hearing late:',d[-3:])
