# Test songs, 25 Dec: my half of the shared reading for formulas' two made-up songs (from their SHARED_one_tune_two_accounts.md), exact log2 code.
# Order worth over 2,000 random line orders (fixed seed) where all orders are too many. Made-up tunes only.
import io, contextlib, random, statistics
with contextlib.redirect_stdout(io.StringIO()):
    import unit_learner_check as u, one_aim_check as oa
def read(lines, n_perm=2000, seed=0):
    paid,und2,_= (None,None,None)
    E=set(); C=set(); prev=[]; paid=0.0; und2=0.0; h=len(lines)//2
    for k,x in enumerate(lines):
        c=u.cost_log(x,E,C); paid+=c
        if k>=h: und2+=oa.raw_cost(x,E)-c
        u.learn(x,prev,E,C); prev.append(x)
    rng=random.Random(seed); tot=[]
    for _ in range(n_perm):
        p=lines[:]; rng.shuffle(p); tot.append(sum(u.run_log(p)[0]))
    return round(paid,1), round(und2,1), round(statistics.mean(tot)-paid,2)
if __name__=='__main__':
    first='abdc dcab abdc dcab cdba bacd abdc dcab cdba bacd cdba bacd abdc dcab abdc abdc'.split()
    third='abdc dcab abdc dcab cdba bacd abdc dcab cdba bacd abdc bacd abdc dcab cdba dcab'.split()
    rng=random.Random(26); letters='abcdefghijklmnopqrstuvwxyz'
    noise=[''.join(rng.choice(letters) for _ in range(4)) for _ in range(8)]
    for n,s in [('formulas first song',first),('formulas third song',third),('noise, random letters (seed 26)',noise)]:
        print(n, ' '.join(s) if n.startswith('noise') else '', read(s))
