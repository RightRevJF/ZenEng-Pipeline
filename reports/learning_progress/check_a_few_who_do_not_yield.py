# A share h know the note and never yield; each of the rest sings what he mostly heard at his last M comings (odd M, one neighbour each time).
# Made-up rooms only. Learning progress, 2 Jan 2027.
from math import comb
import random
def over(M,v): return sum(comb(M,k)*v**k*(1-v)**(M-k) for k in range(M//2+1,M+1))
def comes(M,h):                         # start: the rest all sing the other note
    v=h
    for _ in range(200000):
        w=h+(1-h)*over(M,v)
        if w>.999: return True
        if w-v<1e-10: return False
        v=w
    return v>.5
def need(M):
    lo,hi=0.,.6
    for _ in range(28):
        m=(lo+hi)/2
        if comes(M,m): hi=m
        else: lo=m
    return hi
for M in (3,5,7,9,11,13,21,51,101): print('goes by his last',M,': needs a share of',round(need(M),3))
r=random.Random(4)
def room(N,h,M,T):                      # a room of N, by lot
    k=round(h*N);mem=[[0]*M for _ in range(N-k)]
    for _ in range(T):
        v=[1]*k+[1 if sum(m)>M/2 else 0 for m in mem]
        for m in mem: m.pop(0);m.append(v[r.randrange(N)])
    return sum(v)/N
for h in (.05,.10,.15,.2): print('room of 400, last 3, share',h,': in the end',round(sum(room(400,h,3,150) for _ in range(10))/10,2))
for h in (.15,.2,.25,.3): print('room of 400, last 9, share',h,': in the end',round(sum(room(400,h,9,300) for _ in range(10))/10,2))
