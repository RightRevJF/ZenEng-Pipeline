import itertools,random
random.seed(2)
def given(o,l): return sum(o[i]-sum(l**j*o[i-j] for j in range(1,i+1)) for i in range(len(o)))
def heard(o,l):
    y=0;t=0
    for s in o: y=s-l*y; t+=y
    return t
def plus(o,l):
    y=0;t=0
    for s in o: y=s+l*y; t+=y
    return t
r1=r2=r3=r4=0;n=0
for t in range(600):
    k=random.randint(3,6); s=[random.uniform(.1,1) for _ in range(k)]; l=random.uniform(.05,.95)
    P=list(itertools.permutations(s)); n+=1
    bg=max(P,key=lambda p:given(p,l)); bh=max(P,key=lambda p:heard(p,l)); bp=max(P,key=lambda p:plus(p,l))
    r1+= list(bg)==sorted(s); r2+= bh[-1]==max(s); r3+= bh[-2]==min(s); r4+= list(bp)==sorted(s,reverse=True)
print(n,'given-sum best = rising',r1,'| heard-sum: strongest last',r2,', plainest next to last',r3,'| plus-sum best = falling',r4)
for nme,o in (('rising',[1,2,3,4]),('falling',[4,3,2,1])): print(nme,'given',given(o,.25),'heard',heard(o,.25),'plus',plus(o,.25))
# loop against all: with sum, strongest sung for ever
S=[1,2,3,4]; l=.25
best=max(itertools.product(S,repeat=6),key=lambda p:given(p,l)); print('free choice, given-sum:',best, ' heard-sum:',max(itertools.product(S,repeat=6),key=lambda p:heard(p,l)))
for l in (.4,.6,.9): print(l,max(itertools.product(S,repeat=6),key=lambda p:given(p,l)),max(itertools.product(S,repeat=6),key=lambda p:heard(p,l)))
