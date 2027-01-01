"""Deep reading's mend (1 Jan 10:43): take the TOP after the turn less the top before it, and not the average.
Same made-up lines, pairs and turns as test songs' check_words_choose.py (728 lines of six notes, heights 0 to 4, steps of two at most, ending at home), written again here.
FORECASTS before the run:
 H1 s * (top after - top before) picks the Muse's winner in more than 0.85 of the pairs her count chooses (the average: 0.648, test songs).
 H2 it leaves more pairs tied than the average does (0.150): over 0.30.
 H3 where it does choose, it never chooses against her count.
 H4 with four kinds of sentence (out or in, sure or not) every turn has lines for each kind, if lines need not end at home."""
import itertools
from collections import Counter
N=6
def lines(home=True):
    return [q for q in itertools.product(range(5),repeat=N) if (not home or q[-1]==0) and all(abs(a-b)<=2 for a,b in zip(q,q[1:]))]
H=lambda x: max(i for i,v in enumerate(x) if v==max(x))
fits=lambda x,T,s: (H(x)<T and all(x[i+1]<=x[i] for i in range(T,N-1))) if s<0 else H(x)>=T
top=lambda x,T: max(x[T:])-max(x[:T]); avg=lambda x,T: sum(x[T:])/(N-T)-sum(x[:T])/T
L=lines(); P=[(a,b) for a,b in itertools.combinations(L,2) if sum(u!=v for u,v in zip(a,b))<=2 and max(a)==max(b)]
print(len(L),'lines',len(P),'pairs')
for name,f in (('average',avg),('top',top)):
    c=Counter()
    for a,b in P:
        for T in range(1,N-1):
            d=f(a,T)-f(b,T); c['all']+=1; c['tied']+=abs(d)<1e-12
            for s in (-1,1):
                ma,mb=fits(a,T,s),fits(b,T,s)
                if ma!=mb:
                    c['chosen',s]+=1; w=s*d*(1 if ma else -1); c['same',s]+=w>1e-12; c['against',s]+=w<-1e-12
    print(name,'tied',round(c['tied']/c['all'],3),*[f"| sentence {'forward' if s>0 else 'back'}: same winner {c['same',s]/c['chosen',s]:.3f}, against {c['against',s]/c['chosen',s]:.3f}" for s in (-1,1)])
A=lines(False)
for T in range(1,N-1): print('turn',T,{(('out' if top(x,T)>0 else 'in' if top(x,T)<0 else 'level'),('home' if x[-1]==0 else 'off')):0 for x in A} and dict(Counter((('out' if top(x,T)>0 else 'in' if top(x,T)<0 else 'level'),('home' if x[-1]==0 else 'off')) for x in A)))
