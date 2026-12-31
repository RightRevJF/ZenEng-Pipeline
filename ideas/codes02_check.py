import itertools, random, math
def classes(code,t):
    fut={}
    for x in code: fut.setdefault(x[:t],set()).add(x[t:])
    return len(set(frozenset(v) for v in fut.values()))
def arrow(code,n): return sum(math.log2(classes(code,t)/classes([x[::-1] for x in code],n-t)) for t in range(1,n))
def per_join(code,n): return [(classes(code,t),classes([x[::-1] for x in code],n-t)) for t in range(1,n)]
# section 2 rows rebuilt my own way: two lines
for m in (2,8):
    code=[((o,s),(p,)) for o in range(m) for s in (0,1) for p in range(m) if s==1 or p==o]
    print('A54 sign,',m,'openings:',per_join(code,2),'%+.2f'%arrow(code,2))
for r in (1,2,3,5):
    code=[(S,(e,)) for S in itertools.combinations(range(6),r) for e in S]
    print('ends on a note of the first line,',r,'of 6:',per_join(code,2),'%+.2f'%arrow(code,2))
# the same tie with free lines between the first and the last: does the arrow stay "under two"?
for mid in (0,1,2):
    for r in (2,3):
        code=[(S,)+tuple((v,) for v in midv)+((e,),) for S in itertools.combinations(range(6),r) for midv in itertools.product(range(3),repeat=mid) for e in S]
        n=2+mid
        print(f'  {mid} free lines between, {r} of 6: joins {per_join(code,n)} arrow {arrow(code,n):+.2f}')
# A54's sign kept at every join of a longer song (each line's stop decides the next opening)
for L in (2,3,4):
    m=2
    code=[]
    for seq in itertools.product(itertools.product(range(m),(0,1)),repeat=L):
        if all(seq[i][1]==1 or seq[i+1][0]==seq[i][0] for i in range(L-1)): code.append(seq)
    print(f'A54 sign at every join, {L} lines, 2 openings: joins {per_join(code,L)} arrow {arrow(code,L):+.2f}')
# 3(iii): own random search, plans of four lines, three kinds: gain = log3|plan| * d / 4, with an arrow
random.seed(4); allw=list(itertools.product(range(3),repeat=4)); best=[]
for _ in range(60000):
    code=random.sample(allw,random.randint(3,30))
    d=min(sum(a!=b for a,b in zip(x,y)) for x,y in itertools.combinations(code,2))
    g=math.log(len(code),3)*d/4
    if g>1+1e-9:
        a=arrow(code,4)
        if abs(a)>1e-9: best.append((g,abs(a),len(code),d))
best.sort(reverse=True)
print('random search: plans with gain over par AND an arrow:',len(best),' top by gain:',[(round(g,2),round(a,2),k,d) for g,a,k,d in best[:5]])
print(' largest arrow among them:',max(best,key=lambda z:z[1]) if best else None)
