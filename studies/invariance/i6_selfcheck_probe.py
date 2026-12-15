# I6 self-check probe (test songs, 14 Dec 2026): made-up stepwise diatonic tunes only.
import random, sys
sys.path.insert(0,'.')
import i6_align as m
reg=[(0,0,'major')]
dia=[0,2,4,5,7,9,11]
def song(end_rule, seed):
    rng=random.Random(seed); lines=[]
    for k in range(4):                 # 4 distinct lines, form A B A C A B A C (verbatim returns)
        p=[60+rng.choice(dia)]
        for _ in range(6):
            i=dia.index((p[-1]-60)%12) if (p[-1]-60)%12 in dia else 0
            p.append(60+dia[max(0,min(6,i+rng.choice([-2,-1,1,2])))])
        p.append(60+end_rule(rng)); lines.append(p)
    form=[0,1,0,2,0,1,0,3]
    return m._song([lines[f] for f in form])
res={}
for name,rule in (('ends on tonic',lambda r:0),('ends on a random degree',lambda r:r.choice(dia))):
    vals=[m.align(song(rule,s),reg)['ALIGN'] for s in range(200)]
    res[name]=(round(sum(vals)/len(vals),3), round(sum(v>0.5 for v in vals)/len(vals),2))
print(res)
def song2(seed, form):
    rng=random.Random(seed); lines={}
    for f in set(form):
        p=[60+rng.choice(dia)]
        for _ in range(7):
            i=dia.index((p[-1]-60)%12)
            p.append(60+dia[max(0,min(6,i+rng.choice([-2,-1,1,2])))])
        lines[f]=p
    return m._song([lines[f] for f in form])
for name,form in (('8 distinct lines',list(range(8))),('ABAC ABAC',[0,1,0,2,0,1,0,3]),('AAAA BBBB',[0,0,0,0,1,1,1,1])):
    vals=[m.align(song2(s,form),reg)['ALIGN'] for s in range(200)]
    print(name, round(sum(vals)/len(vals),3), round(sum(v>0.5 for v in vals)/len(vals),2))
