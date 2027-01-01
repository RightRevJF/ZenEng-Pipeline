"""Bettering arrow of time's 'two ways at once'. g: how strongly what she SEEMS to mean would be felt; s: what it turns out to mean; q: a newcomer's chance for the first;
u: the share of the seeming that is LEFT once he knows the ending (theirs: u = 1). Made-up numbers only.
 first hearing = min(q g, (1-q) s);  later hearing = min(u g, s).
By hand: later is never below first, whatever q is,  <=>  u >= s/(g+s).
FORECASTS: K1 no exception to that in 20,000 draws (at the worst q).
 K2 tunes with fits g, s drawn evenly, twenty to a pool: the best tune by min(u g, s) at u = 2/3 is not the best by min(g, s) in 30 to 60 pools of 100.
 K3 g, s, q drawn evenly: at u = 2/3 the later hearing beats the first in more than 85 of 100."""
import random
r=random.Random(11); bad=0; N=20000; win=0
for _ in range(N):
    g,s,u,q=r.random(),r.random(),r.random(),r.random(); worst=g*s/(g+s); bad+=(min(u*g,s)>=worst-1e-12)!=(u>=s/(g+s)-1e-12); win+=min(2/3*g,s)>min(q*g,(1-q)*s)
print('K1 exceptions',bad,'| K3',round(win/N,3)); ch=0; lean=0; loss=0; M=5000
for _ in range(M):
    P=[(r.random(),r.random()) for _ in range(20)]; a=max(P,key=min); b=max(P,key=lambda p:min(2/3*p[0],p[1])); ch+=a!=b; lean+=b[0]>b[1]; loss+=min(2/3*b[0],b[1])-min(2/3*a[0],a[1])
print('K2 other tune chosen',round(ch/M,3),'| the tune chosen leans to the seeming',round(lean/M,3),'| what the plain rule loses on the average',round(loss/M,3))
