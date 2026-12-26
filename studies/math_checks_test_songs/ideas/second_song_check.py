# Test songs, 25 Dec: rule 17's "a second made-up song", worked through every quantity of the one page in every code,
# beside the JOB_B song. The second song is made up by hand to move one figure up the scale (a sequence). Not run on any song.
import io, contextlib, itertools, statistics
with contextlib.redirect_stdout(io.StringIO()):
    import unit_learner_check as u, retrieval_check as rc, second_half_check as sh, reuse_check as ru
    import one_aim_check as oa, place_check as pc, likeness_check as L, moves_check as M
def unit_side(song):
    out,Ks=u.run(song); L0=sum(x[1] for x in out); E,C=Ks[-1]; r=sum(u.cost(x,E,C)[0] for x in song); S1=L0-r
    naive=sum(u.cost(x,set(),set())[0] for x in song)
    LP=[u.cost(x,*Ks[max(k-2,0)])[0]-u.cost(x,*Ks[k-1])[0] for k,x in enumerate(song,1)]
    S=sum(l*k/len(song) for k,l in enumerate(LP,1))
    tot=[sum(x[1] for x in u.run(list(p))[0]) for p in itertools.permutations(song)]
    G=(statistics.mean(tot)-L0)/32
    s=[sum(1 for p in x[2] if not p.startswith('[')) for x in out]; Om=sum(min(4,v) for v in s)/len(s)
    D=len(set(song))/len(song); pairs=list(itertools.combinations(song,2))
    share=lambda a,b: a!=b and any(a[i:i+2] in b for i in range(len(a)-1))
    K=sum(share(a,b) for a,b in pairs)/len(pairs)*D
    return dict(paid=L0,taught=S1,spared=naive-L0,gearing=round((naive-L0)/S1,2),late=round(S,2),G=round(G,3),open=Om,K=round(K,2),retrieval=rc.retrieval(song)[1])
def exact_side(song):
    costs,Ks=u.run_log(song); E,C=Ks[-1]; P=sum(costs); r=sum(u.cost_log(x,E,C) for x in song)
    return dict(paid=round(P,1),taught=round(P-r,1),lam=sh.lam(song),reuse=ru.reuse(song),one_aim=oa.read(song),
                place=pc.read(song),likeness=L.run(song)[0],moves=M.run(song)[0])
SONGS=[('JOB_B song','abcd abce fgfg fgfh abcd abci fgfg fgfd'),('second song (a sequence)','cdec defd efge fgaf cdec defd efge fgac')]
if __name__=='__main__':
    for n,s in SONGS:
        song=s.split(); print(n); print('  unit ',unit_side(song)); print('  exact',exact_side(song))
