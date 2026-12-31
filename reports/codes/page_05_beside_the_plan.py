"""One question from the maintainer (17:25): is AABBCC.ABC the same plan as page 5's? Letters only."""
exec(open('/home/claude/zeneng-pipeline/reports/codes/page_05_lapse.py').read().split("n=8; F=list")[0]) if False else None
def b(f): return min(max(i for i,c in enumerate(f) if c==x)-min(i for i,c in enumerate(f) if c==x) for x in set(f))
def carry(f): return max(len(set(f[:t])&set(f[t:])) for t in range(1,len(f)))
def waits(f): return {x:[j-i for i,j in zip(p,p[1:])] for x in sorted(set(f)) for p in [[i for i,c in enumerate(f) if c==x]]}
for f in ('AABBCCABC','ABCABCABC','ABCCBAABC','ABCBACABC','AAABBBCCC','ABCAABBCC'):
    print(f,'free',len(set(f)),'lapse',b(f),'k*b',len(set(f))*b(f),'of',18,'carried',carry(f),'waits',waits(f))
# every song of three lines sung three times each: longest lapse, and how the plan stands
import itertools
S=set(itertools.permutations('AAABBBCCC')) if False else None
def gen(c,s=''):
    if not any(c.values()): yield s; return
    for x in 'ABC':
        if c[x] and (x=='A' or c[chr(ord(x)-1)]<3): c[x]-=1; yield from gen(c,s+x); c[x]+=1
L=list(gen({'A':3,'B':3,'C':3})); print(len(L),'songs of three lines three times each; lapse survived:',{v:sum(b(f)==v for f in L) for v in range(0,8)})
D=[f for f in L if any(f[i]==f[i+1] for i in range(8)) and all(f.count(x*2) for x in 'ABC')]
print('of those where every line comes twice running at its first singing:',[(f,b(f)) for f in L if all(f[f.index(x)+1]==x for x in 'ABC')][:20])
