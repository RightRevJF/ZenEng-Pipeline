"""What a high note says of the singer: the mark, less the mark the words needed. Made-up numbers only.
A singer chooses how much to mark a word, m = 0, 1, 2, 3. An unmarked word goes by unheeded with chance e; each mark halves it. w = what the story loses if the word goes by (the NEED);
s = what SHE would lose (what she means). She is a rational speaker with slips (Frank and Goodman's rule): chance of m  ~  exp( L * ( (w+s)*g(m) - c*m ) ),  g(m) = e*(1 - 1/2**m).
The hearer knows w and not s; he holds s = 0 or s = 1 alike likely, hears m, and asks how likely it is that she means it.
By hand, before the run:  log odds = L*g(m) - [A(w+1) - A(w)], A the log of the sum; A bends upward, so the odds FALL as the need grows, for every L, c, e and every m.
FORECASTS: F1 no exception in 5,000 random settings. F2 to within a tenth, over the grid, log odds = L*( g(m) - the average g(m) for needs between w and w+1 ).
 F3 a refrain: need w at the first singing, half of it at the second, nothing after: the same top says more each time, and then stays.
 F4 if besides he comes to expect the top at that place (a habit weight h growing by one each time, added as h*[m = top]), the evidence rises and then falls, with its top at the second or third singing, in most of 1,000 random settings."""
import math,random
M=range(4)
def setup(r): return r.uniform(.5,20),r.uniform(.01,.5),r.uniform(.05,.9)
def dist(x,L,c,e,h=0,top=3):
    v=[L*(x*e*(1-.5**m)-c*m)+(h if m==top else 0) for m in M]; A=math.log(sum(map(math.exp,v))); return [math.exp(a-A) for a in v]
def odds(m,w,*p,**k): return math.log(dist(w+1,*p,**k)[m]/dist(w,*p,**k)[m])
r=random.Random(3); bad=0; worst=0
for _ in range(5000):
    p=setup(r); w=r.uniform(0,5); w2=w+r.uniform(0,5)
    for m in M:
        bad+=odds(m,w2,*p)>odds(m,w,*p)+1e-12
        L,c,e=p; n=200; Eg=sum(sum(q*e*(1-.5**k) for k,q in zip(M,dist(w+(i+.5)/n,*p))) for i in range(n))/n
        worst=max(worst,abs(odds(m,w,*p)-L*(e*(1-.5**m)-Eg)))
print('F1 exceptions',bad,'| F2 worst gap',worst)
p=(8,.1,.5); print('F3 refrain, top mark, log odds at singings 1 to 5:',[round(odds(3,w,*p),2) for w in (4,2,0,0,0)])
print('   a plain low word, unmarked though needed:',[round(odds(0,w,*p),2) for w in (4,2,0)])
peak=[0]*7
for _ in range(1000):
    p=setup(r); w=r.uniform(1,5); o=[odds(3,[w,w/2,0,0,0,0,0][j],*p,h=j) for j in range(7)]; peak[o.index(max(o))]+=1
print('F4 where the evidence is greatest, singings 1 to 7:',peak)
