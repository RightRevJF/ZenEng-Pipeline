"""Sketch of a P1 match table with returns: beginnings hold pool lines by a stated incidence; each ending returns one pool
line. Toy listeners only: a whole-line store (cost of a met line log2((N+1)/count), new line 1 + 7*log2 7 bits) and an
end-degree listener. Shows the interaction rank and pattern a whole-line state forecasts, and that a listener holding
no lines shows none (so a declared incidence pattern can fail)."""
import numpy as np, itertools, math
P=6; NEW=1+7*math.log2(7)
# 12 beginnings of 4 lines: pairs (A,B) of distinct pool lines in pattern A B A B or A B fresh fresh etc.
pairs=[(0,1),(2,3),(4,5),(0,2),(1,4),(3,5)]
beg=[]
for a,b in pairs:
    beg.append([a,b,a,b])          # structure X Y X Y
    beg.append([a,b,'f1','f2'])    # structure X Y new new
ends=[[ 'g1', j, 'g2','g3'] for j in range(P)] + [['g1','g2','g3',j] for j in range(P)]  # return at ending line 2 or 4
def cost(song):
    store={}; tot=0; n=0
    for i,ln in enumerate(song):
        key=ln if not isinstance(ln,str) else (ln,i,id(song))  # fresh lines never meet again
        if key in store: tot+=math.log2((n+1)/store[key]); store[key]+=1
        else: tot+=math.log2(n+1)+NEW; store[key]=1
        n+=1
    return tot
V=np.array([[cost(b+e) for e in ends] for b in beg])
C=V-V.mean(1,keepdims=True)-V.mean(0,keepdims=True)+V.mean()
s=np.linalg.svd(C,compute_uv=False); print('whole-line toy: singular values', np.round(s/s[0],3)[:8], 'rank at .05:', int((s>.05*s[0]).sum()))
inc=np.array([[1.0 if (e[1] if not isinstance(e[1],str) else e[3]) in b else 0 for e in ends] for b in beg])
I=inc-inc.mean(1,keepdims=True)-inc.mean(0,keepdims=True)+inc.mean()
print('corr(interaction, -incidence) =', round(np.corrcoef(C.ravel(),-I.ravel())[0,1],3))
# end-degree listener: V depends only on line end degrees -> random per line id, additive
rng=np.random.default_rng(1); deg={}
def dcost(song): return sum(deg.setdefault(ln if not isinstance(ln,str) else (ln,i), rng.integers(0,7))==0 for i,ln in enumerate(song))
V2=np.array([[dcost(b+e) for e in ends] for b in beg],float); C2=V2-V2.mean(1,keepdims=True)-V2.mean(0,keepdims=True)+V2.mean()
s2=np.linalg.svd(C2,compute_uv=False); print('end-degree toy: max |interaction|', round(abs(C2).max(),3), 'corr with incidence', 'n/a (zero)' if abs(C2).max()<1e-9 else round(np.corrcoef(C2.ravel(),-I.ravel())[0,1],3))
