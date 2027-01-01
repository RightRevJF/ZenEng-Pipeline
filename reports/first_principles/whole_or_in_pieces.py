"""Bettering arrow of time's 'the refrain must not know the ending'. Made-up numbers only; no song.
p = the chance he gives a GLAD ending. Each time p moves he feels mu(move): mu(0)=0, rising, and the second small piece of good news gladdens less than the first, the second piece of bad hurts less than the first
(mu bends down for gains and up for losses); a loss weighs at least as much as a like gain. (Duraj and He, Dynamic information design with diminishing sensitivity over news; their Propositions 4 and 6.)
mu(x) = ap*x - bp*x*x for gains, an*x + bn*x*x for losses, ap > 2bp, an > 2bn.
Four ways for a refrain sung three times to tell, each honest on the average (p is right):
 once: nothing until the turn, then all.   climb: p 1/2 -> 3/5 -> 3/4 -> 1, or at any return straight to 0 (the lift that does not come).   sink: the mirror, sad news in pieces and glad news at once.
 both: 1/2 -> 1/2+-1/5 -> ... in pieces both ways.
FORECASTS: F1 by hand: if the ending IS glad, pieces beat once for every hearer; if it IS sad and told in pieces (1/2 -> 2/5 -> 1/4 -> 0), once beats pieces for every hearer. No exception.
 F2 sink is worse than once for every hearer, on the average over endings (their Proposition 6).
 F3 climb beats once, on the average, for more than half of the hearers drawn, and for none of those to whom a loss weighs over twice a gain.
 F4 for a song whose ending is sad, climbing first and then failing (1/2 -> 3/5 -> 0) beats once for more than half of the hearers drawn.
 F5 whatever the way, the average of the squared moves of p comes to 1/4, the doubt he started with (Augenblick and Rabin)."""
import random
def hearer(r):
    while True:
        ap=r.uniform(.2,3); bp=r.uniform(0,ap/2); an=r.uniform(.2,6); bn=r.uniform(0,an/2); mu=lambda x:(ap*x-bp*x*x) if x>=0 else (an*x+bn*x*x)
        if bp>.01*ap and bn>.01*an and all(-mu(-k/20)>=mu(k/20) for k in range(1,21)): return mu,an/ap
walk=lambda mu,*p: sum(mu(b-a) for a,b in zip(p,p[1:]))
def paths(way):   # (chance, path), honest
    up=[.5,.6,.75,1.]
    if way=='once': return [(.5,(.5,.5,.5,1)),(.5,(.5,.5,.5,0))]
    if way=='climb': out=[]; c=1
    if way=='climb':
        for i in range(3): out.append((c*(1-up[i]/up[i+1]),tuple(up[:i+1])+(0,))); c*=up[i]/up[i+1]
        return out+[(c,tuple(up))]
    if way=='sink': return [(c,tuple(1-x for x in p)) for c,p in paths('climb')]
    if way=='both':
        out=[]
        for a in (.3,.7):
            for e in (0,1): out.append((.5*(a if e else 1-a),(.5,a,e)))
        return out
r=random.Random(7); N=20000; c=dict.fromkeys(['glad pieces lose','sad pieces win','sink>=once','climb>once','climb>once, loss over twice','n loss over twice','false hope better','climb best of four'],0)
for _ in range(N):
    mu,l=hearer(r); E={w:sum(q*walk(mu,*p) for q,p in paths(w)) for w in ('once','climb','sink','both')}
    c['glad pieces lose']+=walk(mu,.5,.6,.75,1)<mu(.5); c['sad pieces win']+=walk(mu,.5,.4,.25,0)>mu(-.5)
    c['sink>=once']+=E['sink']>=E['once']; c['climb>once']+=E['climb']>E['once']; c['n loss over twice']+=l>2; c['climb>once, loss over twice']+=l>2 and E['climb']>E['once']
    c['false hope better']+=walk(mu,.5,.6,0)>mu(-.5); c['climb best of four']+=E['climb']==max(E.values())
print({k:round(v/N,3) for k,v in c.items()})
print('F5',{w:round(sum(q*sum((b-a)**2 for a,b in zip(p,p[1:])) for q,p in paths(w)),4) for w in ('once','climb','sink','both')})
# later hearings: three tunes; which makes the turn largest at the first hearing, and which leaves most room for both meanings?
same=0; M=20000
for _ in range(M):
    a=[r.expovariate(1) for _ in range(3)]; b=[r.expovariate(1) for _ in range(3)]; A=[x/sum(a) for x in a]; B=[x/sum(b) for x in b]
    lean=[x/(x+y) for x,y in zip(A,B)]; same+=min(range(3),key=lambda i:lean[i])==min(range(3),key=lambda i:abs(lean[i]-.5))
print('the tune that makes the first turn largest is also the quietest:',round(same/M,3),'(forecast F6: under one in four)')
