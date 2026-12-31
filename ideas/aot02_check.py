import random, math, string
from aot_page02_counts_copy import mood, echo, clash
from aot_page01_counts_copy import forms
N=string.ascii_uppercase
random.seed(9); worst_rev=0; worst_corner=-9; ex=None
for _ in range(3000):
    s=random.choice((.01,.05,.2,.5,.8,.97)); th=random.choice((.05,.3,1,4,20)); K=random.choice((2,3,8,30))
    n=random.randint(2,12)
    x=''.join(random.choice(N[:min(K,6)]) for _ in range(n))
    worst_rev=max(worst_rev,abs(mood(x,s,th,K)-mood(x[::-1],s,th,K)))
    for y in ('A'*n, N[:min(n,K)]):
        c=clash(y,s,th,K)
        if c>worst_corner: worst_corner=c; ex=(y,s,th,K)
print('MOOD, song against its reverse, largest gap over 3000 random settings: %.1e'%worst_rev)
print('loop and all-new, greatest clash over 3000 random settings: %.2e'%worst_corner, ex)
# the round, patchwork, blocks: counted, not proved. Look for a setting where they rise above nothing
best={}
for nm,x in (('round ABCABCAB','ABCABCAB'),('patchwork AABBCCDD','AABBCCDD'),('blocks AAAABBBB','AAAABBBB'),('round of 4 twice','ABCDABCD')):
    m=-9;arg=None
    for s in (.01,.05,.1,.2,.4,.7,.95):
        for th in (.05,.2,1,5,20):
            for K in (4,8,16,64):
                c=clash(x,s,th,K)
                if c>m: m=c;arg=(s,th,K)
    best[nm]=(round(m,2),arg)
print('greatest clash found, by setting:',best)
