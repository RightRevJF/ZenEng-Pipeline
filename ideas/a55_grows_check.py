import math
from scipy.special import betaln
def lm(c1,c0,a=0.5): return betaln(c1+a,c0+a)-betaln(a,a)
def taught(cnt):
    (o1,o0),(f1,f0)=cnt[1],cnt[0]
    return (lm(o1,o0)+lm(f1,f0)-lm(o1+f1,o0+f0))/math.log(2)
song=[(1,1),(0,0),(1,1),(0,0),(1,1),(0,0),(1,0)]   # four promises, the last broken
def run(K=5.0,H=8):
    cnt={1:[0,0],0:[0,0]}; rows=[]
    for h in range(H):
        s=[]
        for ctx,q in song:
            if taught(cnt)>=K:   # goes by the usage: tied learner for this context
                c1,c0=cnt[ctx]
            else:                # not yet: one learner for all
                c1=cnt[1][0]+cnt[0][0]; c0=cnt[1][1]+cnt[0][1]
            p1=(c1+.5)/(c1+c0+1); p=p1 if q else 1-p1
            s.append(-math.log2(p))
            cnt[ctx][0 if q else 1]+=1
        rows.append(s)
    return rows
rows=run()
for h,s in enumerate(rows,1):
    print('hearing',h,'broken place',round(s[-1],2),' other places mean',round(sum(s[:-1])/6,2))
# asymptote: one break in k=4 chances -> log2(4)=2; first-hearing tied value log2(2k)=3
print('law: log2(k/m) =',math.log2(4/1))
