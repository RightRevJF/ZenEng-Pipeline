# The strike made sharp. X has every line at least as often as Y, and two lines part. Is X surely no later?  Only when X is Y sung over, a whole number of times.
def held(be,al,p,q,f): return be*(2-al*(1+p-q))<1-1e-12 and be*(1-al*(p-f))<1-1e-12
def J(c,A,B,p,q,f,top=400):
    last=0
    for j in range(top):
        al,be=A(j*c[0]),B(j*c[1])
        if not(held(be,al,p,q,f) and held(al,be,q,p,f)): last=j+1
    return last
def roomfor(x,y):      # a room that is later with X, built by hand: A's note is got all at once, B's has just not been got
    for s in (0,1):
        a,b=s,1-s
        for j in range(1,60):
            if -(-j*x[a]//y[a])>j*x[b]//y[b]:
                hi=lambda k,at=j*x[a]:1. if k==0 else .501 if k<at else .0001
                lo=lambda k,at=j*x[b]:1. if k==0 else .501 if k<=at else .499 if k<20000 else 0.
                return (hi,lo) if s==0 else (lo,hi)
n=mult=found=miss=wrong=0
for p,q,f in [(.1,.1,.6),(0,0,.99),(.2,.05,.5),(.45,.45,.05)]:
  for x in [(i,j) for i in range(1,8) for j in range(1,8)]:
    for y in [(i,j) for i in range(1,x[0]+1) for j in range(1,x[1]+1)]:
      if x==y: continue
      n+=1; whole=x[0]*y[1]==x[1]*y[0] and x[0]%y[0]==0
      R=roomfor(x,y)
      if whole: mult+=1; wrong+=R is not None; continue
      if R and J(x,*R,p,q,f)>J(y,*R,p,q,f): found+=1
      else: miss+=1
print('pairs X over Y',n,'| X is Y sung over whole:',mult,'(room claimed against one of them:',wrong,') | the rest: a room that is later with X found for',found,', not for',miss)
import random
r=random.Random(3);b=0
for _ in range(20000):
    y=(r.randint(1,4),r.randint(1,4));k=r.randint(2,4);x=(k*y[0],k*y[1]);t=[[1.],[1.]]
    for s in t:
        while len(s)<300: s.append(s[-1]*r.choice([1,1,.97,.8,.5,r.random()]))
    p=r.random();q=(1-p)*r.random();f=1-p-q
    A,B=(lambda n,s=t[0]:s[min(n,299)]),(lambda n,s=t[1]:s[min(n,299)])
    b+=J(x,A,B,p,q,f,60)>J(y,A,B,p,q,f,60)
print('sung over whole, 20,000 random rooms, later in',b)
