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
