"""Fourteen plans of eight chords (Agres and others 2017, table 1), under two laws of returns. Forecast in FORECAST_fourteen_plans.md, committed before the marks were seen."""
P='AABBAAAA ABCDABCD AABBAABB ABCDAECF AABBAACC ABCDBCDB AABBBBAA ABCDCECF AABBCCAA ABCDDABD AABBCCAB ABCDEFAB AABBCCDE ABCDEFGH'.split()
def loss(f,lam,free):
    last={};n={};t=0
    for i,c in enumerate(f):
        if c in last and n[c]>free: t+=lam**(i-last[c])
        n[c]=n.get(c,0)+1; last[c]=i
    return t
if __name__=='__main__':
    for name,free in (('T',0),('P',1)):
        for lam in (.2,.4,.6,.8): print(name,lam,' '.join('%s-%s:%.2f'%(f[:4],f[4:],loss(f,lam,free)) for f in sorted(P,key=lambda f:-loss(f,lam,free))))

# ---- added after the forecast was pushed (36477109): the marks, as printed in their table 3
M=dict(zip('ABCDBCDB AABBAABB ABCDEFAB ABCDABCD ABCDEFGH ABCDAECF ABCDDABD AABBCCAB ABCDCECF AABBCCDE AABBCCAA AABBAACC AABBAAAA AABBBBAA'.split(),(4.38,4.33,4.33,4.29,4.28,4.26,4.09,4.09,4.08,4.08,4.01,3.94,3.53,3.45)))
SEEN='ABCDABCD AABBAABB ABCDEFGH AABBAAAA AABBBBAA'.split(); NEW=[f for f in P if f not in SEEN]
def rk(v):
    s=sorted(v); return [(s.index(x)+len(s)-1-s[::-1].index(x))/2 for x in v]
def tie(a,b):
    a,b=rk(a),rk(b); ma=sum(a)/len(a); mb=sum(b)/len(b); d=(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))**.5
    return sum((x-ma)*(y-mb) for x,y in zip(a,b))/d if d else 0
if __name__=='__main__':
    import random; random.seed(1)
    print('1. CCDE',M['AABBCCDE'],'mean of the three',round((M['ABCDCECF']+M['ABCDBCDB']+M['ABCDDABD'])/3,3)); print('2. lowest of the nine',sorted(NEW,key=M.get)[:2])
    for what,S in (('nine unseen',NEW),('all fourteen',P)):
        for name,free in (('T',0),('P',1)):
            r=[]
            for lam in (.2,.4,.6,.8):
                a=[-round(loss(f,lam,free),9) for f in S]; b=[M[f] for f in S]; t=tie(a,b)
                c=sum(tie(a,random.sample(b,len(b)))>=t-1e-9 for _ in range(4000))/4000; r.append((lam,round(t,2),'by chance %.3f'%c))
            print('3.',what,name,r)
        # the plainest rival: how many times a chord comes straight back; and how many different chords
        for name,f0 in (('straight back, counted',lambda f:-sum(a==b for a,b in zip(f,f[1:]))),('different chords',lambda f:len(set(f)))):
            a=[f0(f) for f in S]; b=[M[f] for f in S]; t=tie(a,b); print('   rival:',name,round(t,2),'by chance %.3f'%(sum(tie(a,random.sample(b,len(b)))>=t-1e-9 for _ in range(4000))/4000))
