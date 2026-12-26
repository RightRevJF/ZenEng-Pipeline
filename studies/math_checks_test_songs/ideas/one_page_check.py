# Test songs, 24 Dec: every quantity of the one page, on the made-up JOB_B song, from the existing checks. Not run on any song.
import io, contextlib, itertools, statistics
with contextlib.redirect_stdout(io.StringIO()):
    import unit_learner_check as u, retrieval_check as rc
song='abcd abce fgfg fgfh abcd abci fgfg fgfd'.split()
out,Ks=u.run(song); c=[x[1] for x in out]; L=sum(c)
E,C=Ks[-1]; r=sum(u.cost(x,E,C)[0] for x in song); S1=L-r
naive=sum(u.cost(x,set(),set())[0] for x in song); spared=naive-L
LP=[u.cost(x,*Ks[max(k-2,0)])[0]-u.cost(x,*Ks[k-1])[0] for k,x in enumerate(song,1)]
S=sum(l*k/len(song) for k,l in enumerate(LP,1))
tot=[sum(x[1] for x in u.run(list(p))[0]) for p in itertools.permutations(song)]
G=(statistics.mean(tot)-L)/32
s=[sum(1 for p in x[2] if not p.startswith('[')) for x in out]; Om=sum(min(4,v) for v in s)/len(s)
D=len(set(song))/len(song)
pairs=list(itertools.combinations(song,2))
share=lambda a,b: a!=b and any(a[i:i+2] in b for i in range(len(a)-1))
Cc=sum(share(a,b) for a,b in pairs)/len(pairs)
_,R=rc.retrieval(song)
print(dict(paid=L,taught=S1,spared=spared,gearing=round(spared/S1,2),late_progress=S,order_gain=round(G,3),open_load=Om,K=round(Cc*D,2),retrieval=R))
