import itertools, math, numpy as np
K=6; n=6
# habit: first note uniform-ish, steps prefer small moves
def T(a,b): return 2.0**(-abs(a-b)*0.8)
Tm=np.array([[T(a,b) for b in range(K)] for a in range(K)]); Tm/=Tm.sum(1,keepdims=True)
start=np.ones(K)/K
lines=list(itertools.product(range(K),repeat=n))
def p_fresh(x,first=None):
    p=(start[x[0]] if first is None else Tm[first,x[0]])
    for a,b in zip(x,x[1:]): p*=Tm[a,b]
    return p
endrest=lambda x:x[-1]==0
Zdone=sum(p_fresh(x) for x in lines if endrest(x))
def P_done(x):  # a fresh complete line: habit, conditioned to end at rest
    return p_fresh(x)/Zdone if endrest(x) else 0.0
def P_cut_continue(x,q):  # NO going back: the thought continues from q's last note and must end at rest
    Z=sum(p_fresh(y,first=q[-1]) for y in lines if endrest(y))
    return p_fresh(x,first=q[-1])/Z if endrest(x) else 0.0
def P_cut_restate(x,q,keep=0.7):  # goes back: each opening note restated with chance keep, else fresh; must end at rest
    w={}
    for y in lines:
        if not endrest(y): continue
        pr=1.0; prev=None
        for t,v in enumerate(y):
            fresh=(start[v] if prev is None else Tm[prev,v])
            if t<4: pr*= keep*(v==q[t]) + (1-keep)*fresh
            else: pr*=fresh
            prev=v
        w[y]=pr
    Z=sum(w.values()); return w.get(tuple(x),0.0)/Z
eps=1e-12
Q=(0,1,2,4,3,1); A=(0,1,2,4,1,0); F1=(1,2,1,2,1,0); F2=(2,1,1,0,1,0); R=Q
for name,Pc in (('continues (no going back)',lambda x:P_cut_continue(x,Q)),('restates the opening',lambda x:P_cut_restate(x,Q))):
    out={}
    for lab,x in (('answer 012410',A),('follower 121210',F1),('follower 211010',F2),('repeat',R)):
        a=Pc(x)+eps; b=P_done(x)+eps; out[lab]=round(math.log2(a/b),1)
    print(name,out)
# reversal: the song read backwards note by note: first line = reverse(A) ends at rest (no question)
print('reverse(A) ends at rest:',A[::-1][-1]==0,' reverse(Q) =',Q[::-1])
print()
def P_done_s(x,q,s):   # a finished line: with chance s the next begins like it (restates the opening), else fresh; both end at rest
    return s*P_cut_restate(x,q)+(1-s)*P_done(x)
for r in (1,1/3):
    for s in (0,0.1,1/3):
        res={}
        for lab,x in (('answer',A),('follower 121210',F1)):
            num=r*P_cut_restate(x,Q)+(1-r)*P_cut_continue(x,Q); den=P_done_s(x,Q,s)
            res[lab]=round(math.log2(num/den),2)
        print(f'r={r:.2f} s={s:.2f}',res,' floor',round(8.9-math.log2(1/r),2) if s==0 else '', ' log2(r/s)',round(math.log2(r/s),2) if s>0 else '')
