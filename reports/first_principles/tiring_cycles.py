"""WORKING SUMS (held). The song goes on for ever and every line is known. Line x gives S_x g(x's fullness). Which cycle gives most per place?
FORECASTS by hand (31 Dec, about 16:52; not committed first): (i) lines alike: a round of all of them, or as many as the hearer wants, never a mixed cycle.
(ii) three lines of unlike size: mixed cycles in which the largest comes oftenest; A B A C A B A among them for some lam.
(iii) no long random song beats the best cycle."""
import itertools, math, random
from tiring_halves import G,nm
def rate(c,S,lam,g):
    p=len(c); tot=0
    for t,x in enumerate(c):
        f=sum(lam**d for d in range(1,p+1) if c[(t-d)%p]==x)/(1-lam**p); tot+=S[x]*g(f)
    return tot/p
def best(S,lam,g,P):
    top=(-1,None); K=len(S)
    for p in range(1,P+1):
        for c in itertools.product(range(K),repeat=p):
            if c[0]!=min(c): continue
            v=rate(c,S,lam,g)
            if v>top[0]+1e-9: top=(v,c)
    return top
if __name__=='__main__':
    random.seed(1)
    for S in ([1,1,1],[3,2,1],[4,2,1],[2,1,1],[2,1.5,1],[2,1,1,1]):
        for gn in ('1/(1+x)','exp(-x)','exp(-2x)'):
            row=[]
            for lam in (.3,.5,.7,.85):
                v,c=best(S,lam,G[gn],8 if len(S)==3 else 7); row.append(f'{nm(c)} {v:.2f}')
            print(S,gn,row)
    # (iii)
    S=[4,2,1];lam=.5;g=G['exp(-x)'];v,c=best(S,lam,g,9);bad=0;hi=0
    for _ in range(3000):
        w=[random.random() for _ in S];x=[0]*3;tot=0;n=400
        for t in range(n):
            i=random.choices(range(3),w)[0]; tot+=S[i]*g(x[i]); x[i]+=1; x=[y*lam for y in x]
        hi=max(hi,tot/n)
    print('best cycle',nm(c),round(v,3),'best of 3000 random songs',round(hi,3))
    # how the best cycles look to one who looks back one line
    def UH(c):
        p=len(c);K=len(set(c));f=[c.count(x)/p for x in set(c)];H0=-sum(q*math.log2(q) for q in f)
        from collections import Counter
        P2=Counter((c[i-1],c[i]) for i in range(p));P1=Counter(c);H=-sum(n/p*math.log2(n/P1[a]) for (a,b),n in P2.items());return round(H0-H,2),round(H,2),round(math.log2(K),2)
    for w in ('A','AB','ABC','AAB','ABACABA','ABAC','ABACAB','AABAC'): print(w,'U,H,log2K looking back one line:',UH(tuple('ABC'.index(x) for x in w)) if len(set(w))>1 else (0,0,0))
