"""Page 4, section 1b: the account for one song at a time. Made-up forms only. No song is read."""
from page_01_counts import forms, canon, logP
from collections import defaultdict
import math
def paid(n,R,b,th=1.0,tie='new'):
    """best play (fewest lines lost), room R; what each form costs him in bits, a line taken afresh costing b; and what it costs one who holds all"""
    fs=[(x,2**logP(x,lambda a:1.0,th)) for x in forms(n)]
    def rec(t,group,held):
        if t==n: return 0.,{x:0. for x,_,_ in group}
        tot=sum(w for _,w,_ in group); by=defaultdict(list)
        for x,w,s in group: by[s.index(x[t]) if x[t] in s else 'o'].append((x,w,s))
        val=0.; out={}
        for o,g in by.items():
            pr=-math.log2(sum(w for _,w,_ in g)/tot)
            if o!='o':
                h=list(held); h[o]+=1; v,d=rec(t+1,g,tuple(h)); val+=v
            else:
                pr+=b; val+=sum(w for x,w,_ in g if x[t] in x[:t])
                if len(held)<R: v,d=rec(t+1,[(x,w,s+(x[t],)) for x,w,s in g],held+(1,))
                else:
                    res=[rec(t+1,g,held)]
                    for k in range(R):
                        h=list(held); h[k]=1; res.append(rec(t+1,[(x,w,s[:k]+(x[t],)+s[k+1:]) for x,w,s in g],tuple(h)))
                    m=min(v for v,_ in res); ok=[r for r in res if r[0]<m+1e-12]; v,d=(ok[-1] if tie=='new' else ok[0])
                val+=v
            for x,_,_ in g: out[x]=pr+d[x]
        return val,out
    c=rec(0,[(x,w,()) for x,w in fs],())[1]
    full={x:-logP(x,lambda a:1.0,th)+b*len(set(x)) for x,_ in fs}
    return c,full
if __name__=='__main__':
    b=10
    for n,R,ex in ((4,1,('AABA',)),(5,1,('AABCA',)),(8,1,('AABCADEA','AAAAAAAA','ABCABCAB')),(7,2,('AABCDEA',))):
        for tie in('new','old'):
            c,f=paid(n,R,b,tie=tie)
            for x in ex:
                y=canon(x[::-1]); print(n,R,tie,x,'whole price %.1f and %.1f | missed fwd %.1f back %.1f'%(f[x],f[y],c[x]-f[x],c[y]-f[y]))
            av=sum(2**logP(x,lambda a:1.,1.)*(c[x]-f[x]) for x in f); print('    missed on the average over his own songs %.2f'%av)
