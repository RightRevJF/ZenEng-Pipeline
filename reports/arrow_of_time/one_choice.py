"""Arrow of time, 1 Jan 2027. First principles' rational singer (mark_and_need.py), but a refrain's top is chosen ONCE for all its V singings. Forecasts P1 to P3 in CHECK_what_a_high_note_says.md, pushed first."""
import math, random
M=range(4)
def A(x,L,c,e): return math.log(sum(math.exp(L*(x*e*(1-.5**m)-c*m)) for m in M))
def odds(m,w,L,c,e): return L*e*(1-.5**m)-(A(w+1,L,c,e)-A(w,L,c,e))
need=lambda w1,V:[w1/2**j if j<2 else 0 for j in range(V)]
p=(8,.1,.5); one=[odds(3,sum(need(4,V))/V,V*p[0],*p[1:]) for V in range(1,7)]; fresh=[]; s=0
for j in range(6): s+=odds(3,need(4,6)[j],*p); fresh.append(s)
print("one choice, V = 1..6:",[round(x,2) for x in one]); print("fresh choices added up:",[round(x,2) for x in fresh])
only=[odds(3,sum(need(4,V))/V,*p) for V in range(1,7)]; print("   (the thinner excuse alone, weight unchanged):",[round(x,2) for x in only])
R=random.Random(3); ok=0; less=0
for _ in range(5000):
    L,c,e=R.uniform(.5,20),R.uniform(.01,.5),R.uniform(.05,.9); w=R.uniform(0,5)
    o=[odds(3,sum(need(w,V))/V,V*L,c,e) for V in range(1,7)]; ok+=all(b>=a-1e-12 for a,b in zip(o,o[1:])); f=sum(odds(3,x,L,c,e) for x in need(w,3)); less+=o[2]<=f+1e-12
print("never falls with the singings, in 100:",round(ok/50,1),"| at three singings no more than fresh choices added up, in 100:",round(less/50,1))
