import itertools, random, collections, math
rng=random.Random(8); H=5; n=4
L=list(itertools.product(range(H),repeat=n))
def slips(x):
    o=[]
    for i in range(1,n):
        if x[i]!=x[i-1]: y=list(x); y[i]+=1 if x[i-1]>x[i] else -1; o.append((tuple(y),abs(x[i]-x[i-1])))
    return o
print('F1 lines',len(L),'; lines no slip leads out of:',[x for x in L if not slips(x)])
# is anything else shut? every line reaches a flat one
def reach(x):
    S={x}; Q=[x]
    while Q:
        for y,_ in slips(Q.pop()):
            if y not in S: S.add(y); Q.append(y)
    return S
assert all(sum(not slips(y) for y in reach(x))==1 and (x[0],)*n in reach(x) for x in L); print('   every line leads to its first note over and over, and to no other flat line')
# F2 Bayes: songs of 6 lines over 3 letters up to naming; prior: loop .1, rest shared evenly
S=[s for s in itertools.product(range(3),repeat=6)]; loops={s for s in S if len(set(s))==1}
prior={s:(.1/len(loops) if s in loops else .9/(len(S)-len(loops))) for s in S}; e=.15
def hear(s): return tuple(c if rng.random()>e else rng.randrange(3) for c in s)
pl={(a,b):(1-e if a==b else 0)+e/3 for a in range(3) for b in range(3)}
def learn(h):
    w=[prior[s]*math.prod(pl[a,b] for a,b in zip(s,h)) for s in S]; return rng.choices(S,w)[0]
for name,s0 in (('a loop',(0,)*6),('noise',(0,2,1,1,0,2))):
    at=collections.Counter(); R=400
    for _ in range(R):
        s=s0
        for g in range(1,41):
            s=learn(hear(s))
            if g in (1,5,40): at[g]+=s in loops
    print(f'F2 begun at {name}: a loop after 1, 5, 40 learners: ',[round(100*at[g]/R) for g in (1,5,40)],'in 100')
# F3
two=safe=0; one=oneS=0
for a,b in itertools.combinations(L,2):
    d=sum(u!=v for u,v in zip(a,b))
    A={a}|{y for y,_ in slips(a)}; B={b}|{y for y,_ in slips(b)}
    if d==2: two+=1; safe+=not(A&B)
    if d==1: one+=1; oneS+=not(A&B)
print(f'F3 two places apart: {two} pairs, safe from one one-way slip each: {100*safe/two:.0f} in 100; one place apart: {one} pairs, safe: {100*oneS/one:.0f} in 100')
# F4 greedy book of lines three places apart
book=[]
for x in rng.sample(L,len(L)):
    if all(sum(u!=v for u,v in zip(x,y))>=3 for y in book): book.append(x)
near=lambda h:min(book,key=lambda b:sum(u!=v for u,v in zip(b,h)))
lost=0; flat=0
for x in book:
    s=x; t=x
    for _ in range(1000):
        c=slips(s); s=near(rng.choices([y for y,_ in c],[w for _,w in c])[0]) if c else s
        c=slips(t); t=rng.choices([y for y,_ in c],[w for _,w in c])[0] if c else t
    lost+=s!=x; flat+=t==(x[0],)*n
print(f'F4 book of {len(book)} lines: put right at every link, lost {lost}; never put right, worn to the first note {flat}')
