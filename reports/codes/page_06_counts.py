"""Page 6 counts: one lapse of b lines somewhere in the song; one dear line. All letter forms of eight lines. Made-up only."""
from fractions import Fraction as Fr
def forms(n):
    def go(f,m):
        if len(f)==n: yield tuple(f); return
        for c in range(m+1): yield from go(f+[c],max(m,c+1))
    yield from go([],0)
name=lambda f,d:''.join('A' if c==d else 'xyzuvwpq'[c if c<d else c-1] for c in f)
n=8; F=list(forms(n))
for b in (1,2,3,4):
    m=n-b+1; bad=0; reach=0; rows=[]
    for f in F:
        home=[set(f[:i]+f[i+b:]) for i in range(m)]; av=Fr(sum(map(len,home)),m); worst=min(map(len,home))
        bad+= av>n-b or worst>n-b; reach+= av==n-b
        for d in set(f):
            pA=Fr(sum(d in h for h in home),m); rows.append((pA,av-pA,f.count(d),f,d))
    print(f'lapse {b}: over n-b: {bad}; forms where n-b lines come home on the average: {reach}')
    fr=[r for r in rows if r[3]==(0,1,2,3,4,5,6,0) and r[4]==0][0]
    prev=None
    for w4 in range(4,60):
        w=Fr(w4,4)+Fr(1,1000); best=max(w*r[0]+r[1] for r in rows); top=[r for r in rows if w*r[0]+r[1]==best]
        key=(sorted({r[2] for r in top}),sorted({name(r[3],r[4]) for r in top})[:4],len(top),w*fr[0]+fr[1]==best)
        if key!=prev: print(f'   w just over {float(w4/4):5.2f}: A sung {key[0]} times; {key[2]} best, such as {key[1]}; frame among them: {key[3]}'); prev=key
# the same if a lapse may run over the edge of the song
print('--- a lapse may run over the edges')
for b in (2,3):
    prev=None; st=range(-b+1,n); rows=[]
    for f in F:
        home=[set(c for i,c in enumerate(f) if not s<=i<s+b) for s in st]; av=Fr(sum(map(len,home)),len(st))
        for d in set(f): pA=Fr(sum(d in h for h in home),len(st)); rows.append((pA,av-pA,f.count(d),f,d))
    for w4 in range(4,60):
        w=Fr(w4,4)+Fr(1,1000); best=max(w*r[0]+r[1] for r in rows); top=[r for r in rows if w*r[0]+r[1]==best]
        key=(sorted({r[2] for r in top}),len(top)); 
        if key!=prev: print(f'   lapse {b}, w just over {w4/4}: A sung {key[0]} times, {key[1]} best, such as {sorted({name(r[3],r[4]) for r in top})[:3]}; frame among them:',any(r[3]==(0,1,2,3,4,5,6,0) and r[4]==0 for r in top)); prev=key
