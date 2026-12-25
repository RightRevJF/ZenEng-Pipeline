# Test songs, 25 Dec: the learner with place (run_place) on the six shared made-up tunes; order worth over random orders. Made-up tunes only.
import io, contextlib, random, statistics
with contextlib.redirect_stdout(io.StringIO()):
    import unit_learner_check as u
def read(lines, n_perm=500, seed=0):
    paid=sum(u.run_place(lines)); rng=random.Random(seed); tot=[]
    for _ in range(n_perm):
        p=lines[:]; rng.shuffle(p); tot.append(sum(u.run_place(p)))
    return round(paid,1), round(statistics.mean(tot)-paid,2), round(sum(u.run_place(lines[::-1])),1)
if __name__=='__main__':
    rng=random.Random(26); letters='abcdefghijklmnopqrstuvwxyz'
    noise=[''.join(rng.choice(letters) for _ in range(4)) for _ in range(8)]
    tunes=[('my song','abcd abce fgfg fgfh abcd abci fgfg fgfd'.split()),
           ('difference first','dabc eabc gfgf hfgf dabc iabc gfgf dfgf'.split()),
           ('loop',['abcd']*8),
           ('formulas first','abdc dcab abdc dcab cdba bacd abdc dcab cdba bacd cdba bacd abdc dcab abdc abdc'.split()),
           ('formulas third','abdc dcab abdc dcab cdba bacd abdc dcab cdba bacd abdc bacd abdc dcab cdba dcab'.split()),
           ('noise (seed 26)',noise)]
    for n,s in tunes: print(n, read(s))
