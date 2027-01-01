"""Second count; forecast D1-D3 came first. Best reader: weighs the whole table, knows the making (h0, h1, where a turn may stand, rate of mistakes)."""
import random,math
from can_she_still_say_it import n,H0,H1,song,most
R=random.Random(47)
def answers(end,eps): return [[(b>=end[a])!=(R.random()<eps) for b in range(a+1,n)] for a in range(n)]
def simple(T):
    out=[]
    for a in range(n): out.append(min(range(a+1,n+1),key=lambda e:(sum(x!=(b>=e) for b,x in zip(range(a+1,n),T[a])),-e)))
    return most(out)[0]
def best(T,eps):
    top=(-1e99,None)
    for t in range(4,n):
        L=0
        for a in range(n-1):
            p=0; alive=1
            for e in range(a+1,n+1):
                h=(H1 if e==t else H0) if e<n else 1
                lik=1
                for b,x in zip(range(a+1,n),T[a]): lik*=(1-eps) if x==(b>=e) else eps
                p+=alive*h*lik; alive*=1-h
            L+=math.log(p)
        if L>top[0]: top=(L,t)
    return top[1]
if __name__=='__main__':
    N=4000; eps=.1; r=s=sr=ss=0; big=[0,0]; small=[0,0]; mid=[0,0]
    for _ in range(N):
        t,e=song(True); A,B=answers(e,eps),answers(e,eps); x,y=best(A,eps),best(B,eps); r+=x==t; s+=x==y
        u,v=simple(A),simple(B); sr+=u==t; ss+=u==v; k=sum(z==t for z in e); same=(u==v and u is not None); g=big if k>=5 else small if k<=2 else mid; g[0]+=same; g[1]+=1
    print('D1 best reader right',round(100*r/N,1),'two the same',round(100*s/N,1),'| simple rule right',round(100*sr/N,1),'two the same',round(100*ss/N,1))
    for nm,g in (('D2 ends five or more',big),('three or four',mid),('D3 ends two or fewer',small)): print(nm,'| songs',g[1],'| both name the same line',round(100*g[0]/max(1,g[1]),1))
