import itertools, math
from collections import Counter
K=3; N=8
def counts(x):
    c=Counter(zip(x,x[1:])); return c
def ml(x):
    c=counts(x); row=Counter(a for a,_ in zip(x,x[1:]))
    return math.prod((v/row[a])**v for (a,b),v in c.items())
def kt(x):
    p=1; c=Counter(); row=Counter()
    for a,b in zip(x,x[1:]):
        p*= (c[(a,b)]+.5)/(row[a]+K/2); c[(a,b)]+=1; row[a]+=1
    return p
songs=[('A',)+s for s in itertools.product('ABC',repeat=N-1)]
C=sum(ml(x) for x in songs)
print('Shtarkov sum, log2 C =', round(math.log2(C),3))
reg=[math.log2(ml(x)/kt(x)) for x in songs]
print('KT regret range', round(min(reg),2), round(max(reg),2))
nml={x:ml(x)/C for x in songs}
print('average of 1/2^(KT progress - log C) under NML:', sum(nml[x]*2**-(r-math.log2(C)) for x,r in zip(songs,reg)))
for s in ('AAAAAAAA','ABCABCAB','AABACABA'):
    print(s, round(math.log2(ml(tuple(s))/kt(tuple(s))),2))
# do songs with the same transition counts always tie for a hearer of the family (a mixture over his habits)?
groups={}
for x in songs:
    key=tuple(sorted(counts(x).items()))
    groups.setdefault(key,[]).append(x)
multi=[g for g in groups.values() if len(g)>1]
print('songs:',len(songs),' classes of like counts:',len(groups),' classes with more than one song:',len(multi),' songs in them:',sum(len(g) for g in multi))
