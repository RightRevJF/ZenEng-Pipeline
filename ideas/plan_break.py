import itertools, math
def canon(p):
    m={};c=[]
    for x in p:
        if x not in m: m[x]=len(m)
        c.append(m[x])
    return tuple(c)
def forms(counts):
    seq=[i for i,c in enumerate(counts) for _ in range(c)]
    return {canon(p) for p in set(itertools.permutations(seq))}
def worth(s,u,v):
    pos={}
    for i,x in enumerate(s): pos.setdefault(x,[]).append(i)
    w=0
    for p in pos.values():
        if len(p)>1: w+=u(p[1]-p[0])
        if len(p)>2: w+=v(p[2]-p[1])
    return w
def winners(F,u,v):
    vals=[(worth(s,u,v),s) for s in F]; m=max(w for w,_ in vals)
    return [''.join('ABCDE'[x] for x in s) for w,s in vals if abs(w-m)<1e-9]
F3=forms([3,3,3]); F2=forms([3,3])
u0=lambda g:0
print('F1 levelling v:',winners(F3,u0,lambda g:1-.6**g))
print('F2 straight v:',winners(F3,u0,lambda g:g))
print('F3 v faster and faster:',winners(F3,u0,lambda g:g*g))
print('F4 second singing tires at once (u(1)=0.5, u(2..)=1, less with gap after):',winners(F3,lambda g:0.5 if g==1 else 1/(g-1),lambda g:1-.6**g))
print('F4b slight tiring (u(1)=0.95, u(2)=1):',winners(F3,lambda g:0.95 if g==1 else 1/(g-1)**.1,lambda g:1-.6**g))
flat=lambda g:1 if g>=2 else 0
for k in (2,3,4):
    F=forms([3]*k); print('F5 flat third, lines',k,':',len(winners(F,lambda g:1 if g==1 else 0,flat)),'winners')
F6=forms([2,3,3])
print('F6 one line needs two hearings, the others three:',winners(F6,lambda g:1/g,lambda g:1-.6**g))
