"""Songs as tables: does line a still stand after line b? Background ending 1/20 a step; a turn ends each standing line with chance .6. FORECAST_can_she_still_say_it.md came first."""
import random
R=random.Random(31); n=12; H0=.05; H1=.6
def song(turn):
    b0=R.randint(4,n-1) if turn else None; end=[n]*n            # lines 0..n-1; end[a]=first b after which a no longer stands; n = never
    for b in range(1,n):
        h=H1 if b==b0 else H0
        for a in range(b):
            if end[a]==n and R.random()<h: end[a]=b
    return b0,end
def read(end,eps):
    out=[]
    for a in range(n):
        ans=[(b>=end[a])!=(R.random()<eps) for b in range(a+1,n)]  # True = "no longer stands"
        best=min(range(a+1,n+1),key=lambda e:(sum(x!=(b>=e) for b,x in zip(range(a+1,n),ans)),-e)); out.append(best)   # ties: the later ending (slow to say it ends)
    return out
def most(end):
    c=[sum(e==b for e in end) for b in range(n)]; m=max(c); return (max(b for b in range(n) if c[b]==m) if m>=3 else None),c
def share(end):
    best=(0,None)
    for b in range(1,n):
        st=sum(1 for a in range(b) if end[a]>=b); k=sum(e==b for e in end)
        if st and k/st>best[0]: best=(k/st,b)
    return best[1]
if __name__=='__main__':
    N=20000
    def rate(f): return round(100*sum(f() for _ in range(N))/N,1)
    def c1(rule):
        b,e=song(True); return rule(e)==b
    print('C1 most',rate(lambda:c1(lambda e:most(e)[0])),'share',rate(lambda:c1(share)))
    for eps in (.05,.1,.2,.3):
        same=right=both=0
        for _ in range(N):
            b,e=song(True); x,y=most(read(e,eps))[0],most(read(e,eps))[0]; same+=x==y; right+=x==b; both+=x==y and x is not None
        quiet=sum(most(read(song(False)[1],eps))[0] is None for _ in range(N))
        print('wrong in',eps,'| two readers the same',round(100*same/N,1),'(naming a line:',round(100*both/N,1),') | right',round(100*right/N,1),'| going on, said not to turn',round(100*quiet/N,1))
    print('going on, no mistakes, said not to turn',rate(lambda:most(song(False)[1])[0] is None))
