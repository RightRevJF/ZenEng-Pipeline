import math, random, itertools
f=lambda s:-(s-1.0)**2   # liking, highest at one bit
def fixed(steps):  # a hearer who already knows the coin: up or down, a half each
    return [1.0]*len(steps)
def learner(steps,order=1,K=2):  # learns what step follows what (KT)
    c={}; out=[]
    for i,x in enumerate(steps):
        ctx=tuple(steps[max(0,i-order):i]); d=c.setdefault(ctx,[0]*K)
        out.append(-math.log2((d[x]+.5)/(sum(d)+K/2))); d[x]+=1
    return out
n=16
zig=[0,1]*(n//2)
random.seed(1); walks=[[random.randint(0,1) for _ in range(n)] for _ in range(4000)]
for name,H in (('hearer who knows the coin',fixed),('learner, one step back',learner)):
    zs=sum(f(s) for s in H(zig)); ws=sum(sum(f(s) for s in H(w)) for w in walks)/len(walks)
    best=max(itertools.product((0,1),repeat=n),key=lambda x:sum(f(s) for s in H(list(x))))
    print(f'{name}: zigzag (a loop) {zs:.2f}; coin-toss walk on average {ws:.2f}; best of all {sum(f(s) for s in H(list(best))):.2f}', ''.join('ud'[b] for b in best))
# arrow for the learner: best tune against its reverse
b=list(best); print('learner, best tune forwards %.2f backwards %.2f'%(sum(f(s) for s in learner(b)),sum(f(s) for s in learner(b[::-1]))))
mx=max((abs(sum(f(s) for s in learner(list(x)))-sum(f(s) for s in learner(list(x)[::-1]))),x) for x in itertools.product((0,1),repeat=12))
print('learner, largest arrow over every tune of twelve steps: %.2f'%mx[0], ''.join('ud'[b] for b in mx[1]))
