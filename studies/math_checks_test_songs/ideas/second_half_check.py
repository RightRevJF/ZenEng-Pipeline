# Test songs, 24 Dec: JOB_B section 8, learning in the second half per bit still held open (after formulas' point). Exact log2 code. Not run on any song.
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import unit_learner_check as u
def lam(lines):
    n=len(lines); h=n//2
    E=set(); C=set(); prev=[]; costs=[]; held=[]; Ks=[(set(),set())]
    for x in lines:
        toks=u.parse_log(x,E,C); costs.append(sum(b for _,b,_ in toks)); held.append(sum(b for _,b,raw in toks if raw))
        u.learn(x,prev,E,C); prev.append(x); Ks.append((set(E),set(C)))
    Ef,Cf=Ks[-1]; r=[u.cost_log(x,Ef,Cf) for x in lines]
    learn2=sum(costs[h:])-sum(r[h:])           # paid in the second half above what it costs once known
    held2=sum(held[h:])                        # bits of raw (open) events in the second half
    return round(learn2,1), round(held2,1), (round(learn2/held2,2) if held2>0 else None)
if __name__=='__main__':
    for n,s in [('JOB_B','abcd abce fgfg fgfh abcd abci fgfg fgfd'),('difference first','dabc eabc gfgf hfgf dabc iabc gfgf dfgf'),('loop','abcd '*8),('noise','abcd efgh ijkl mnop qrst uvwx yzAB CDEF')]:
        print(n, lam(s.split()))
