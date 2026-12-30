import itertools, math, numpy as np
rng=np.random.default_rng(4)
L=['step','lamp','chairs','cup','train','road','timetable','coat']
# three topics; line chances under each (invented)
T={'two':   dict(step=.15,lamp=.15,chairs=.25,cup=.25,train=.04,road=.04,timetable=.04,coat=.08),
   'house': dict(step=.3,lamp=.3,chairs=.06,cup=.1,train=.04,road=.05,timetable=.05,coat=.1),
   'trip':  dict(step=.05,lamp=.05,chairs=.03,cup=.03,train=.3,road=.2,timetable=.2,coat=.14)}
prior={'two':.2,'house':.5,'trip':.3}; rho=0.3   # a line is a repeat of an earlier one with chance rho
def P(seq):
    tot=0
    for t,pt in prior.items():
        p=pt
        for k,l in enumerate(seq):
            fresh=(1-rho if k else 1)*T[t][l]
            rep=(rho*seq[:k].count(l)/k) if k else 0
            p*=fresh+rep
        tot+=p
    return tot
def cond(i,seq):  # P(line i | other lines of seq), line i in place
    num=P(seq); den=sum(P(seq[:i]+[l]+seq[i+1:]) for l in L); return num/den
def fit(prev,x): return math.log2(P(prev+[x])/(P(prev)*sum(P([x]) for _ in [0])))  # fit vs marginal of a fresh first line
def reply(prev,x):
    s=[]; 
    for i in range(len(prev)):
        a=cond(i,prev+[x]); b=cond(i,prev); s.append(math.log2(a/b))
    return sum(s),[round(v,2) for v in s]
def ask(prev): return [round(-math.log2(cond(i,prev)),2) for i in range(len(prev))]
for prev,x in ((['step','lamp','chairs'],'cup'),(['step','lamp','chairs'],'train'),(['road','timetable','coat'],'train'),(['lamp','lamp','lamp'],'lamp'),(['step','lamp','step'],'cup')):
    f=math.log2(P(prev+[x])/P(prev)/sum(prior[t]*T[t][x] for t in prior))
    r,parts=reply(prev,x)
    print(f'{" ".join(prev):22s} -> {x:6s} fit {f:5.2f}  reply {r:5.2f} {parts}  ask {ask(prev)}')
    assert all(p<=a+1e-9 for p,a in zip(parts,ask(prev)))
print()
for r_ in (0.0,0.3,0.6,0.9,0.99):
    rho=r_
    prev,x=['lamp','lamp','lamp'],'lamp'; f=math.log2(P(prev+[x])/P(prev)/sum(prior[t]*T[t][x] for t in prior))
    print('rho',r_,'loop: fit',round(f,2),'reply',round(reply(prev,x)[0],2))
rho=0.3
T['two'].update(chairs=.3,cup=.3,step=.12,lamp=.12,coat=.04,road=.03,timetable=.03,train=.06); prior.update(two=.34,house=.4,trip=.26)
for prev,x in ((['step','lamp','chairs'],'cup'),(['lamp','lamp','lamp'],'lamp')):
    f=math.log2(P(prev+[x])/P(prev)/sum(prior[t]*T[t][x] for t in prior)); r,parts=reply(prev,x)
    print('retuned', ' '.join(prev),'->',x,'fit',round(f,2),'reply',round(r,2),parts)
