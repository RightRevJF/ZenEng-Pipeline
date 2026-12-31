import math, random, sys
from functools import lru_cache
from collections import defaultdict
from page_01_counts import forms, canon, logP
def returns(x):
    last={}; r=[]
    for i,c in enumerate(x):
        if c in last: r.append((last[c],i))
        last[c]=i
    return r
def least(x,R):  # most returns that room R can keep, knowing the song: interval packing on joins (greedy by earliest end is optimal)
    n=len(x)
    # walk the joins left to right; when more than R stretches lie over a join, give up the one that ends last (best possible: Belady's rule)
    act=[]; kept=set(range(len(returns(x)))); rs=returns(x)
    for j in range(n-1):
        act=[i for i in kept if rs[i][0]<=j<rs[i][1]]
        while len(act)>R:
            m=max(act,key=lambda i:rs[i][1]); act.remove(m); kept.discard(m)
    return len(rs)-len(kept)
def lru(x,R):
    st=[]; lost=0; seen=set()
    for c in x:
        if c in st: st.remove(c)
        elif c in seen: lost+=1
        seen.add(c); st.append(c); st=st[-R:]
    return lost
def most(x,R,tie='coin'):  # expected lost, holding the most heard (counts start again once a line is let go)
    @lru_cache(None)
    def rec(i,held,seen):
        if i==len(x): return 0.
        c=x[i]; d=dict(held)
        if c in d:
            d[c]+=1; return rec(i+1,tuple(sorted(d.items())),seen)
        lost=1. if c in seen else 0.
        s2=tuple(sorted(set(seen)|{c}))
        if len(d)<R:
            d[c]=1; return lost+rec(i+1,tuple(sorted(d.items())),s2)
        m=min(d.values())
        if m>1: return lost+rec(i+1,held,s2)
        low=[k for k in d if d[k]==m]
        out=[]
        if tie in('coin','old'): out.append((1/(len(low)+1) if tie=='coin' else 1,held))
        if tie in('coin','new'):
            for k in low:
                e=dict(d); del e[k]; e[c]=1; out.append((1/(len(low)+1) if tie=='coin' else 1/len(low),tuple(sorted(e.items()))))
        return lost+sum(p*rec(i+1,h,s2) for p,h in out)
    return rec(0,(),())
# exact best play under the fair belief: he sees only "held line k came" or "a line I do not hold came"; he chooses what to hold.
def solve(n,R,th=1.0):
    fs=[(x,2**logP(x,lambda a:1.0,th)) for x in forms(n)]
    agree=[0,0,0]; ex=[]
    policy={}
    def rec(t,group,held,hist):
        # group: list of (form, weight, tuple of actual letters held in slot order); held: counts since taken up
        if t==n: return 0.
        by=defaultdict(list); val=0.
        for x,w,s in group:
            c=x[t]
            if c in s: by[s.index(c)].append((x,w,s))
            else:
                if c in x[:t]: val+=w   # a return he had let go: lost
                by['other'].append((x,w,s))
        for o,g in by.items():
            if o!='other':
                h=list(held); h[o]+=1; val+=rec(t+1,g,tuple(h),hist+(o,)); continue
            if len(held)<R:
                val+=rec(t+1,[(x,w,s+(x[t],)) for x,w,s in g],held+(1,),hist+('o',)); continue
            res=[]
            res.append((rec(t+1,g,held,hist+('o','-')),'keep'))
            for k in range(R):
                h=list(held); h[k]=1
                res.append((rec(t+1,[(x,w,s[:k]+(x[t],)+s[k+1:]) for x,w,s in g],tuple(h),hist+('o',k)),k))
            m=min(res,key=lambda r:(round(r[0],13)))[0]
            if t<n-1:
                best=[a for v,a in res if v<m+1e-12]
                low=min(held)
                if low>1: # newcomer is the least heard: rule says keep
                    agree[0 if best==['keep'] else 1 if 'keep' in best else 2]+=1
                    if 'keep' not in best and len(ex)<5: ex.append((hist,held,[(round(v,5),a) for v,a in res]))
                else:
                    policy[(hist,held)]=[(round(v/sum(w for _,w,_ in g),4),a) for v,a in res]
            val+=m
        return val
    v=rec(0,[(x,w,()) for x,w in fs],(),())
    return v,agree,ex,policy

def plays(n,R,th=1.0):
    fs=[(x,2**logP(x,lambda a:1.0,th)) for x in forms(n)]
    lo=defaultdict(float); hi=defaultdict(float)
    def rec(t,group,held):
        # returns (expected loss of best play, {form: (least, greatest) loss over all best plays from here})
        if t==n: return 0.,{x:(0,0) for x,_,_ in group}
        by=defaultdict(list)
        for x,w,s in group: by[s.index(x[t]) if x[t] in s else 'o'].append((x,w,s))
        val=0.; out={}
        for o,g in by.items():
            if o!='o':
                h=list(held); h[o]+=1; v,d=rec(t+1,g,tuple(h)); val+=v; out.update(d); continue
            loss={x:(1 if x[t] in x[:t] else 0) for x,_,_ in g}
            val+=sum(w*loss[x] for x,w,_ in g)
            if len(held)<R: res=[rec(t+1,[(x,w,s+(x[t],)) for x,w,s in g],held+(1,))]
            else:
                res=[rec(t+1,g,held)]
                for k in range(R):
                    h=list(held); h[k]=1
                    res.append(rec(t+1,[(x,w,s[:k]+(x[t],)+s[k+1:]) for x,w,s in g],tuple(h)))
            m=min(v for v,_ in res); val+=m
            best=[d for v,d in res if v<m+1e-12]
            for x,_,_ in g: out[x]=(loss[x]+min(d[x][0] for d in best),loss[x]+max(d[x][1] for d in best))
        return val,out
    return rec(0,[(x,w,()) for x,w in fs],())

if __name__=='__main__':
    # Page 3's figures. Made-up forms only (letters for lines). No song is read.
    for n in (6,8):
        fs=list(forms(n))
        for R in (1,2,3): print('forms of',n,'room',R,': least loss differs from its reverse on',sum(least(x,R)!=least(x[::-1],R) for x in fs),'; longest unheard, on',sum(lru(x,R)!=lru(x[::-1],R) for x in fs))
    for n,R in ((7,1),(8,1),(6,2),(7,2)):
        w=[(x,2**logP(x,lambda a:1.,1.)) for x in forms(n)]
        print('lines',n,'room',R,': fair hearer loses on the average: best play %.4f, most heard (ties newer) %.4f, longest unheard %.4f, least possible %.4f'%(solve(n,R)[0],sum(p*most(x,R,'new') for x,p in w),sum(p*lru(x,R) for x,p in w),sum(p*least(x,R) for x,p in w)))
    for R in (1,2):
        for x in ('AAAAAAAA','ABCABCAB','ABCDEFGH','AABA','AABACADA','ABAC','ABABCBB'):
            print('room',R,x,{t:(round(most(x,R,t),2),round(most(x[::-1],R,t),2)) for t in ('new','coin','old')})
    fs=list(forms(8)); r=sorted(((most(x[::-1],1,'new')-most(x,1,'new'),x) for x in fs),reverse=True); print('top arrow, ties newer',r[:3]); r=sorted(((round(most(x[::-1],1)-most(x,1),2),x) for x in fs),reverse=True); print('ties by a coin',r[:3])
    print('forms of four with an arrow, coin:',sum(abs(most(x[::-1],1)-most(x,1))>1e-9 for x in forms(4)))
    for o in ('AAB','BBA'): print('last line after',o,{c:most(o+c,1,'new')-most(o,1,'new') for c in 'AB'})
    random.seed(3); a=[]
    for _ in range(4000):
        x=''.join(random.choice('ABC') for _ in range(8)); a.append(most(x[::-1],1,'new')-most(x,1,'new'))
    print('noise: mean %.2f, typical size %.2f'%(sum(a)/len(a),(sum(v*v for v in a)/len(a))**.5))
    # section 3b: every best play followed; most lost forwards against least lost backwards
    for th in (1.,.5,2.):
        for n,R in ((4,1),(5,1),(8,1),(6,2),(7,2)):
            d=plays(n,R,th)[1]; sure=[x for x in d if d[x][1]<d[canon(x[::-1])][0]]
            print('new lines',th,'lines',n,'room',R,': forwards for certain',len(sure),'of',len(d),[(x,d[x],d[canon(x[::-1])]) for x in sorted(sure,key=lambda x:(d[x][1],x))[:2]])
