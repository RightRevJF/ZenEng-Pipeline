exec(open('lenfree.py').read().split('for n in')[0])
exec(open('mixdefs.py').read().split('\n',1)[1])
def log2pml_lo(c):
    # lower bound on best steady habit: k equally likely atoms (+ continuous for singletons not needed: k large covers)
    n=sum(c); m=len(c); best=-1e9
    for k in range(m, 4*n+50):
        v=(math.lgamma(k+1)-math.lgamma(k-m+1)-n*math.log(k))/math.log(2); best=max(best,v)
    # mixed: put singletons on continuous part: atoms for non-singletons only, mass q to continuous
    return best
def bounds(n,lq):
    lo=max(log2pml_lo(c)-lq(c) for c in partitions(n))
    hi=max(-(log2M(c)+lq(c)) for c in partitions(n))
    return round(lo,2),round(hi,2)
for n in (8,16,32):
    pn=sum(1 for _ in partitions(n))
    uni=lambda c,pn=pn:-math.log2(pn)-log2M(c)
    print(n,'known-length even-over-counts',bounds(n,uni),' told (CRP 1)',bounds(n,lambda c:log2_crp(c,1.0)),' mixture over theta',bounds(n,mixq),flush=True)
