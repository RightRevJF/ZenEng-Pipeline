import itertools
dear=lambda p: sum(1 for i in range(len(p)) for j in range(i+1,len(p)) if p[j]>p[i])
n=6; cnt={}; ex={}
for p in itertools.permutations(range(n)):
    for t in range(1,n):
        d=p[t]-p[t-1]
        for k in range(1,abs(d)):
            s=-k if d>0 else k
            for kind,q in (('rest follows',list(p[:t])+[x+s for x in p[t:]]),('one note only',[*p[:t],p[t]+s,*p[t+1:]])):
                key=('up' if d>0 else 'down',kind); cnt[key]=cnt.get(key,[0,0]); cnt[key][0]+=1
                if dear(q)>dear(p): cnt[key][1]+=1; ex.setdefault(key,(p,t,k,q))
for k,v in cnt.items(): print(k,'cases',v[0],'adds a dear pair',v[1], ex.get(k,''))
