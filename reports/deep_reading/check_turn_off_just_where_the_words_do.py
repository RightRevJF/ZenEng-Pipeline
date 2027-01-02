"""Forecast: FORECAST_turn_off_just_where_the_words_do.md, committed first. Made-up lines only."""
import itertools
N=4
def part(x,y): return next((i for i in range(N) if x[i]!=y[i]),N)
def lost(have,want,k):
    """He has `have` by heart and the last k of it in mind (with the one he is on); he keeps what he has made of `want` so far, for he stays on the line he chose."""
    for s in range(len(have)):
        for j in range(N):
            a=max(0,j-k+1)
            left=[l for l in range(len(have)) if have[l][a:j+1]==have[s][a:j+1] and want[l][:j]==want[s][:j]]
            if len({want[l][j] for l in left})>1: return True
    return False
def window_ok(have,want,k):
    for x,y in itertools.combinations(range(len(have)),2):
        w=part(want[x],want[y])
        if w<N and have[x][max(0,w-k+1):w+1]==have[y][max(0,w-k+1):w+1]: return False
    return True
S=list(itertools.product((0,1),repeat=N))
for m in (2,3):
    pool=S if m==2 else S[::2]+S[1::4]
    c1=c3=e1=e3=e3b=0
    for W in itertools.combinations_with_replacement(pool,m):
        for T in itertools.product(S if m==2 else pool,repeat=m):
            res=[]
            for k in range(1,N+1):
                a,b=lost(T,W,k),lost(W,T,k)
                c1+=2; e1+=(a==window_ok(T,W,k))+(b==window_ok(W,T,k)); res.append((a,b))
            same=all(part(T[x],T[y])==part(W[x],W[y]) for x,y in itertools.combinations(range(m),2))
            c3+=1; e3+=(not any(a or b for a,b in res))!=same; e3b+=(not any(res[-1]))!=same
    print(m,'lines: claims 1 and 2:',c1,'exceptions',e1,'| claim 3:',c3,'exceptions',e3,'| claim 3 with everything kept in mind: exceptions',e3b)
