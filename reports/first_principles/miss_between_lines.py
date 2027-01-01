"""Seed one, part (c): can a miss turn one line of a song into another line of it? All lines of five notes, heights 0 to 5.
FORECASTS, by hand, before the run: 1. never both ways. 2. turned round: the same way at a top or a bottom, the other way on a passing note, no way at the line's last note.
3. a song handed on with nobody to put it right: two lines one miss apart become one, and it is always the nearer-stepping one that is left."""
import itertools
from collections import Counter
def one(l):
    for i in range(1,len(l)):
        d=l[i]-l[i-1]
        if d: yield i,l[:i]+(l[i]-(1 if d>0 else -1),)+l[i+1:]
L=list(itertools.product(range(6),repeat=5)); to={l:{m for _,m in one(l)} for l in L}
both=0;c=Counter()
for x in L:
    for i,y in one(x):
        both+= x in to[y]
        xr,yr=x[::-1],y[::-1]; w='same way' if yr in to[xr] else 'other way' if xr in to[yr] else 'no way'
        k='last note' if i==4 else 'top or bottom' if (x[i]-x[i-1])*(x[i]-x[i+1])>0 else 'passing or level'
        c[k,w]+=1
print('pairs one miss apart',sum(c.values()),'| both ways',both); print(dict(c))
print('steps added up go down by a miss of the last note or at a turn, and else stay:',Counter((sum(abs(a-b) for a,b in zip(x,x[1:]))-sum(abs(a-b) for a,b in zip(y,y[1:]))) for x in L for _,y in one(x)))
