"""First principles' third seed, with one formula from Crooks 2007 and Sivak and Crooks 2012. Made-up forms only. No song is read."""
import math, random
from page_01_counts import forms
def dist(p,q): return 2*math.acos(min(1,sum(math.sqrt(a*b) for a,b in zip(p,q))))
def ratio(x,g,K=8,start=None):
    q=start or [1/K]*K; P=[q]
    for c in x:
        i=ord(c)-65; q=[(1-g)*v+(g if j==i else 0) for j,v in enumerate(q)]; P.append(q)
    st=[dist(a,b) for a,b in zip(P,P[1:])]; D=0
    for i in range(len(P)):
        for j in range(i+1,len(P)): D=max(D,dist(P[i],P[j]))
    e=sum(s*s for s in st); return D*D/(len(st)*e) if e>1e-12 else 0.
random.seed(2)
for g in (.1,.3,.5):
    fs=sorted(((round(ratio(x,g),3),x) for x in forms(8)),reverse=True)
    print('g',g,'top',fs[:4],'bottom',fs[-3:]); print('   ',{x:round(ratio(x,g),3) for x in ('AAAAAAAA','ABCABCAB','ABCDEFGH','AAAABBBB','AABBCCDD','AABACADA')},'noise %.3f'%(sum(ratio(''.join(random.choice('ABCDEFGH') for _ in range(8)),g) for _ in range(500))/500))
    print('    one who starts from the song\'s own shares:',{x:round(ratio(x,g,start=[x.count(chr(65+i))/8 for i in range(8)]),3) for x in ('AAAAAAAA','ABCABCAB','AAAABBBB','AABBCCDD','AABACADA')})
