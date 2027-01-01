"""Page 4 under L2 as reworded. A line not yet known is m things; once it has come back (heard j times) it is one. Songs of copies.
He holds, at each join, every line heard that is still to come back. m = 4. Made-up letters only."""
def forms(n):
    def go(f,m):
        if len(f)==n: yield tuple(f); return
        for c in range(m+1): yield from go(f+[c],max(m,c+1))
    yield from go([],0)
name=lambda f:''.join('ABCDEFGH'[c] for c in f)
def held(f,m,j=2): return [sum(1 if f[:t].count(x)>=j else m for x in set(f[:t])&set(f[t:])) for t in range(1,len(f))]
m=4; bad=N=lean=0
for n in range(2,9):
    for f in forms(n):
        h=held(f,m); b=held(f[::-1],m); want=0
        for x in set(f):
            p=[i for i,c in enumerate(f) if c==x]
            if len(p)>1: g=[v-u for u,v in zip(p,p[1:])]; want+=(m-1)*(g[0]-g[-1])
        N+=1; bad+= sum(h)-sum(b)!=want; lean+= want!=0
print(N,'forms of copies; against (m-1)(first wait - last wait):',bad,'; that lean:',lean)
L=lambda s:tuple(ord(c)-65 for c in s)
for s in ('AABA','ABAA','AABBCCABC','ABCAABBCC','ABCABCABC','ABCCBAABC','AAAA','ABAB'):
    h=held(L(s),m); b=held(L(s)[::-1],m); print(f'{s:10s} held {h} most {max(h)} | from the end most {max(b)} | lean {sum(h)-sum(b)}')
# every song of three lines three times each: the least he must hold at the worst
best={}
def gen(c,s=''):
    if not any(c.values()): yield s; return
    for x in 'ABC':
        if c[x] and (x=='A' or c[chr(ord(x)-1)]<3): c[x]-=1; yield from gen(c,s+x); c[x]+=1
S=list(gen({'A':3,'B':3,'C':3})); v={s:max(held(L(s),m)) for s in S}
for w in sorted(set(v.values())): print('worst',w,':',sum(x==w for x in v.values()),'songs',[s for s in S if v[s]==w][:12])
