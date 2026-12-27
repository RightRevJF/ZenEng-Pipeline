"""(Needs formulas' one_calculation.py and one_state_walk.py, branch formulas at 37ea18b6, beside it.)  Count of test songs' replacement (section 6 of DOUBT_BOUNDED_proposal_test_songs.md, committed at d406e4d5 before this count).
Load = max Open + log2 N <= 17; least probable reading given up first; Open bound as ruled.  Toy as doubt_bounded_check.py."""
import math, time
exec(open('doubt_bounded_check.py').read().split("tune = [0, 2, 1, 4, 3, 6, 5]\nmost")[0])
def run2(tune):
    longs=[0]*len(tune); held=[()]; most=1; t0=time.time()
    for t in range(1,len(tune)+1):
        cand={g:w_of(tune,longs,g) for g in (h+(b,) for h in held for b in (0,1))}
        kept={g:w for g,w in cand.items() if open_bits(g)<=CH}; cand=kept if kept else cand
        order=sorted(cand,key=cand.get)
        while len(cand)>1 and max(open_bits(g) for g in cand)+math.log2(len(cand))>CH:
            cand.pop(order.pop(0))
        most=max(most,len(cand)); held=list(cand)
    end={g:w for g,w in cand.items() if g[-1]}; z=sum(end.values()) or 1.0
    def cuts(g): return ' | '.join(str(x) for x in [b-a for a,b in zip([0]+[i+1 for i in range(len(g)-1) if g[i]],[i+1 for i in range(len(g)-1) if g[i]]+[len(g)])])
    d={}
    for g,w in end.items(): d[cuts(g)]=d.get(cuts(g),0)+w/z
    best=max(cand,key=cand.get)
    return most,d,cuts(best),time.time()-t0
m,d,b,s=run2([0,2,1,4,3,6,5])
print('R2 fresh seven-note line: most held %d; 3|4 %.2f  4|3 %.2f; end: %s'%(m,d.get('3 | 4',0),d.get('4 | 3',0),'; '.join('%s %.2f'%kv for kv in sorted(d.items(),key=lambda x:-x[1])[:5])))
for name,tune in (('line heard twice',[0,2,1,4,3,6,5]*2),('line heard eight times (56 notes)',[0,2,1,4,3,6,5]*8)):
    m,d,b,s=run2(tune); print('%s: most held %d; likeliest reading %s; %.1fs'%(name,m,b,s))
import random; random.seed(0)
for n in (28,56):
    tune=[random.randrange(7) for _ in range(n)]; m,d,b,s=run2(tune); print('fresh %d notes: most held %d; %.1fs'%(n,m,s))
