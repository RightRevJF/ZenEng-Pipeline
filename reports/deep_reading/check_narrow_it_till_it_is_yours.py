# Made-up days and hearers only. Counts H1..H5 of FORECAST_narrow_it_till_it_is_yours.md
import math, random
R=random.Random(77)
call=lambda f,s,N: f*s/(s+N)
print("H1  p   q   N/s  rivals' share at the best whole step   r   steps  formula's step")
bad=0;n=0
for p in (.9,.8,.7,.5,.3):
    for q in (.6,.4,.25,.1,.05):
        if q>=p: continue
        for N in (3,10,30,100,1000):
            k=max(range(0,200),key=lambda k:call(p**k,1,N*q**k)); r=math.log(p)/math.log(q)
            # N q^k/(1+N q^k)=r
            x=r/(1-r); ks=max(0,math.log(x/N)/math.log(q)) if x<N else 0
            n+=1; bad+=abs(k-ks)>1
            if (p,q) in ((.5,.25),(.8,.4),(.9,.25)) and N in (10,100): print("   ",p,q,N,round(N*q**k/(1+N*q**k),2),round(r,2),k,round(ks,2))
print("   cases",n,"further than one step:",bad)
print("H2"); 
for f,s,N in ((.3,1,3),(.05,1,.2),(.8,1,20)):
    D=400000; c=sum(R.random()<f and R.random()<s/(s+N) for _ in range(D)); print("   ",f,s,N,"counted",round(c/D,4),"formula",round(call(f,s,N),4))
print("H3 gain of n things over one (same namings in all):")
for S,N in ((1,10),(1,1),(5,1)):
    print("   S/N",S/N,[(m,round(m*call(1,S/m,N)/call(1,S,N),2)) for m in (2,4,8)])
def urn(f,s,N,days):
    a,b=s,N; c=0
    for _ in range(days):
        if R.random()<f:
            if R.random()<a/(a+b): a+=1; c+=1
            else: b+=1
    return a/(a+b),c
H=4000; sh=[urn(1,1,3,400)[0] for _ in range(H)]
print("H4 mean share",round(sum(sh)/H,3),"start .25; more than half:",round(sum(x>.5 for x in sh)/H,3)," less than a twentieth:",round(sum(x<.05 for x in sh)/H,3))
print("H5 equal at first: common and crowded (f=.8,s=1,N=7) against rarer and own (f=.2,s=1,N=1)")
for nm,(f,s,N) in (("common",(.8,1,7)),("rarer ",(.2,1,1))):
    c=[urn(f,s,N,365)[1] for _ in range(6000)]; c.sort(); print("   ",nm,"returns in a year, mean",round(sum(c)/6000,1),"middle hearer",c[3000],"never",round(sum(x==0 for x in c)/6000,3),"fewer than three",round(sum(x<3 for x in c)/6000,3))
