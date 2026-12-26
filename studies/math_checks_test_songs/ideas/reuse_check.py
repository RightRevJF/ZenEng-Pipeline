# Test songs, 24 Dec: JOB_B section 9, use-again within the second half, exact log2 code. Joins formulas' understood/rote. Not run on any song.
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import unit_learner_check as u
def reuse(lines):
    n=len(lines); E=set(); C=set(); prev=[]; Ks=[(set(),set())]; used=set(); stored_at={}
    for k,x in enumerate(lines):
        for t,b,raw in u.parse_log(x,E,C):
            if not raw: used.add(t)
        before=set(C); u.learn(x,prev,E,C); prev.append(x); Ks.append((set(E),set(C)))
        for ch in C-before: stored_at[ch]=k+1
    h=n//2
    # spared in lines h+3..n by what was learned in lines h+1..h+2 (5-6 -> 7-8 for n=8)
    g2=sum(u.cost_log(lines[j],*Ks[h])-u.cost_log(lines[j],*Ks[h+2]) for j in range(h+2,n))
    reused=[ch for ch in stored_at if ch in used]; never=[ch for ch in stored_at if ch not in used]
    return round(g2,2), len(reused), len(never)
if __name__=='__main__':
    for n,s in [('JOB_B','abcd abce fgfg fgfh abcd abci fgfg fgfd'),('difference first','dabc eabc gfgf hfgf dabc iabc gfgf dfgf'),('loop','abcd '*8),('noise','abcd efgh ijkl mnop qrst uvwx yzAB CDEF')]:
        print(n, reuse(s.split()))
