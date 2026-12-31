"""More checks for PAGE_01: the fourth line, the room bound on random plans, the notes. Made-up only."""
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from gain import *
# fourth lines after A B C and after A B A, A A A, as combinations with small coefficients, or new
def best4(first,free):
    out={}
    for co in itertools.product((-2,-1,0,1,2),repeat=free):
        if not any(co): continue
        n,k,d,_,_=props(first+[list(co)]); out.setdefault(k*d,[]).append(co)
    new=[r+[0] for r in first]+[[0]*free+[1]]; n,k,d,_,_=props(new); print('  new line',k*d)
    for v in sorted(out,reverse=True): print('  ',v,out[v][:8],len(out[v]))
I=[[1,0,0],[0,1,0],[0,0,1]]
print('after A B C');best4(I,3)
print('after A B A');best4([[1,0],[0,1],[1,0]],2)
print('after A A A');best4([[1],[1],[1]],1)
# windows contiguous? and what wins outside
for n in (4,8,16):
    s=[f(n,i/1000)[0]>f(n,i/1000)[1] for i in range(1,700)]
    print(n,'changes of sign:',sum(x!=y for x,y in zip(s,s[1:])))
    for a in {4:(.07,.42),8:(.03,.28),16:(.015,.2)}[n]:
        print('   at',a,max(parts(n),key=lambda p:len(p)*math.prod(1-a**r for r in p)))
# room bound, brute check on random plans
import random
random.seed(1);bad=0
for _ in range(3000):
    n=random.randint(3,8);k=random.randint(1,n)
    c=[[random.choice((0,0,1,-1,2)) for _ in range(k)] for _ in range(n)]
    if rank(c,P)<k: continue
    n,k,d,ok,st=props(c)
    if d>=2:
        if k*(d-1)>max(st)*n: bad+=1
print('room bound broken:',bad)
# notes
A,B,C=[0,2,1,3],[1,3,3,2],[3,5,2,5]; D=[c+b-a for a,b,c in zip(A,B,C)]; print(D,[a+d-c for a,d,c in zip(A,D,C)])
A2,B2,C2=[2,1,0,2],[4,1,1,0],[1,3,4,5]; D2=[c+b-a for a,b,c in zip(A2,B2,C2)]; print(D2)
for nm,(X,Y,Z,W) in {'home1':(A,B,C,D),'home2':(A2,B2,C2,D2),'away1':(A,B,C,D2),'away2':(A2,B2,C2,D)}.items():
    print(nm,[w-z for w,z in zip(W,Z)],[y-x for x,y in zip(X,Y)])
print('halves a b/a c/d b/d c',props(form('abacdbdc'))[:3])
