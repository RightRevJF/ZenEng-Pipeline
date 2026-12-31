import itertools, math
from scipy.special import betaln
def lm(c1,c0,a):  # log marginal of c1 ones and c0 zeros under Beta(a,a)
    return betaln(c1+a,c0+a)-betaln(a,a)
def taught(pairs,a):
    # pairs: list of (context open?, next quotes?)
    n=lambda ctx,y: sum(1 for c,q in pairs if c==ctx and q==y)
    tied=lm(n(1,1),n(1,0),a)+lm(n(0,1),n(0,0),a)
    Y=sum(q for _,q in pairs); N=len(pairs)-Y
    nottied=lm(Y,N,a)
    return (tied-nottied)/math.log(2)
for a,name in ((0.5,'KT'),(1.0,'Laplace')):
    # (i): k-th keeping, a song that only ever has open lines answered by quotes (one context)
    inc=[round(taught([(1,1)]*k,a)-taught([(1,1)]*(k-1),a),2) for k in range(1,5)]
    # alternative (i): pairs of (open->quote) and (finished->no quote)
    inc2=[round(taught([(1,1),(0,0)]*k,a)-taught([(1,1),(0,0)]*(k-1),a),2) for k in range(1,5)]
    qa=[(1,1),(0,0)]*3+[(1,1)]   # Q A Q A Q A Q A : 7 transitions
    loop=[(0,0)]*7; never=[(1,0),(0,0)]*3+[(1,0)]; allalike=[(1,1),(0,1)]*3+[(1,1)]
    contrary=[(1,0),(0,1)]*3+[(1,0)]
    print(name,'(i) one-context increments',inc,' paired',inc2,
          '| QA',round(taught(qa,a),1),'loop',round(taught(loop,a),1),'never',round(taught(never,a),1),'all alike',round(taught(allalike,a),1),'contrary',round(taught(contrary,a),1))
    # (vi) layouts: 7 transitions, each with context open/finished and quote yes/no -> 4^7 = 16384
    vals=[taught(list(L),a) for L in itertools.product([(0,0),(0,1),(1,0),(1,1)],repeat=7)]
    top=max(vals); cnt=sum(1 for v in vals if abs(v-top)<1e-9)
    print('   layouts',len(vals),'top',round(top,2),'count at top',cnt,'decides',round(math.log2(len(vals)/cnt),2),'leaves',round(math.log2(cnt),2))
a=0.5
seq=[(1,1),(0,0)]*5
prev=0; out=[]
for i,ev in enumerate(seq):
    t=taught(seq[:i+1],a); out.append((ev,round(t-prev,2))); prev=t
print('increments along Q A Q A ...:',out)
print('log2(2k-1):',[round(math.log2(2*k-1),2) for k in range(1,6)])
