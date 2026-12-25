# Test songs, 24 Dec: formulas' one aim (understood in the second half, under a budget on Paid) read in test songs' learner, exact log2 code.
# Made-up songs only; nothing run on a real song. Order worth = mean shuffled Paid - own Paid.
import io, contextlib, itertools, statistics, math
with contextlib.redirect_stdout(io.StringIO()):
    import unit_learner_check as u
def raw_cost(line, E):
    E=set(E); c=0.0
    for e in line:
        if e in E: c+=math.log2(len(E)+1)
        else: c+=math.log2(len(E)+1)+math.log2(u.RANGE); E.add(e)
    return c
def read(lines):
    n=len(lines); h=n//2
    E=set(); C=set(); prev=[]; paid=0.0; und2=0.0
    for k,x in enumerate(lines):
        c=u.cost_log(x,E,C); paid+=c
        if k>=h: und2+=raw_cost(x,E)-c          # what the chunks spared in this line, against the same events coded raw
        u.learn(x,prev,E,C); prev.append(x)
    perms=set(itertools.permutations(lines))
    worth=statistics.mean(sum(u.run_log(list(p))[0]) for p in perms)-paid
    return round(paid,1), round(und2,1), round(worth,2)
if __name__=='__main__':
    for n,s in [('JOB_B','abcd abce fgfg fgfh abcd abci fgfg fgfd'),('difference first','dabc eabc gfgf hfgf dabc iabc gfgf dfgf'),('loop','abcd '*8),('noise','abcd efgh ijkl mnop qrst uvwx yzAB CDEF')]:
        print(n, read(s.split()))
