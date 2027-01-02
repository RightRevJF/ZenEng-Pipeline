# Where two lines go alike and then part. Made-up rooms and plans only.  Learning progress, 1 Jan 2027.
import random
r=random.Random(11)
def heldB(al,be,p,q,f=0.):      # al: share without A's note, be: share without B's
    return be*(2-al*(1+p-q))<1-1e-12 and be*(1-al*(p-f))<1-1e-12
# H1: the sum against a room of voices
bad=0
for _ in range(60):
    al,be,p=r.random(),r.random(),r.random(); q=(1-p)*r.random(); f=(1-p-q)
    N=40000;v=[0,0,0]
    for _ in range(N):
        if r.random()>be: v[0]+=1
        elif r.random()>al: v[1]+=1
        else:
            u=r.random(); v[0 if u<p else 1 if u<p+q else 2]+=1
    w=(1-be*(1-al*p), be*(1-al)+be*al*q, be*al*f)
    bad+=max(abs(x/N-y) for x,y in zip(v,w))>.012
print('H1 mixes of sixty where room and sum part by more than the throw of the dice:',bad)
# H2: harder with every coming of A
b=0
for _ in range(20000):
    p=r.random();q=(1-p)*r.random();a1,a2=sorted((r.random(),r.random()))   # a1<a2: A better known in the first
    need=lambda al:1/(2-al*(1+p-q))
    b+=need(a1)>need(a2)+1e-12
print('H2 cases of 20,000 where a better known A makes B easier:',b)
# rooms: any falling table of who has still not got a note
def room():
    t=[1.0];
    while t[-1]>.001 and len(t)<400: t.append(t[-1]*r.choice([1,.95,.8,.6,.3,r.random()]))
    return lambda k:t[min(k,len(t)-1)]
def J(c,m,pq,twin):               # whole singings till both lines are held for good  (c=(A,B) comings in one singing)
    (p,q,f)=pq; last=0
    for j in range(0,120):
        al,be=m[0](j*c[0]),m[1](j*c[1])
        if twin: ok=heldB(al,be,p,q,f) and heldB(be,al,q,p,f)
        else: ok=be*(1+max(q,f)-p)<1-1e-12 and al*(1+max(p,f)-q)<1-1e-12
        if not ok: last=j+1
    return last
def some(twin,strange,n=1500,rooms=60):
    sure=later=laterroom=tot=0
    for _ in range(n):
        x=(r.randint(1,4),r.randint(1,4));y=(r.randint(1,4),r.randint(1,4))
        if x==y or not(x[0]>=y[0] and x[1]>=y[1]): continue
        sure+=1;hit=0
        for _ in range(rooms):
            if strange: p,q=r.uniform(0,.3),r.uniform(0,.3);f=r.uniform(max(p,q),1-p-q) if 1-p-q>max(p,q) else 1-p-q
            else: p=r.random();q=(1-p)*r.random();f=1-p-q
            one=room() if r.random()<.5 else None
            m=(one,one) if one else (room(),room())
            tot+=1
            if J(x,m,(p,q,f),twin)>J(y,m,(p,q,f),twin): hit+=1
        later+=hit>0;laterroom+=hit
    return sure,later,laterroom,tot
for twin in (True,False):
    for st in (True,False):
        print('lines','part' if twin else 'stand alone','| both notes strange' if st else '| any notes','| called sure, later for somebody, later in rooms, rooms:',some(twin,st))
# the same learning for all notes, m=a^k: does a later case exist?
c=0;ex=None;t=0
for a in [i/20 for i in range(1,20)]:
  for p in [i/10 for i in range(0,5)]:
    for q in [i/10 for i in range(0,5)]:
      f=.5*(1-p-q); m=lambda k,a=a:a**k
      for x in [(i,j) for i in range(1,5) for j in range(1,5)]:
        for y in [(i,j) for i in range(1,x[0]+1) for j in range(1,x[1]+1)]:
          if x!=y:
            t+=1
            if J(x,(m,m),(p,q,f),True)>J(y,(m,m),(p,q,f),True): c+=1; ex=ex or (a,p,q,x,y)
print('one even way of learning: later in',c,'of',t,'e.g. (a,p,q,X,Y)',ex)
# H5
w=0;n=0
for a in [i/20 for i in range(1,20)]:
  for p in (0,.05,.1,.2,.3,.4):
    f=.5*(1-2*p); m=lambda k,a=a:a**k
    js={k:J((k,6-k),(m,m),(p,p,f),True) for k in range(1,6)}
    n+=1; w+=js[3]==min(js.values())
print('H5 equal split is (one of) the soonest in',w,'of',n)
