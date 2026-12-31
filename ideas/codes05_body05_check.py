import itertools, random
def forms(n):
    def rec(p,m):
        if len(p)==n: yield tuple(p); return
        for k in range(m+1): yield from rec(p+[k],max(m,k+1))
    yield from rec([],0)
def props(s):
    n=len(s); k=len(set(s))
    pos={c:[i for i,x in enumerate(s) if x==c] for c in set(s)}
    b=min(pos[c][-1]-pos[c][0] for c in pos) if all(len(v)>1 for v in pos.values()) else 0
    R=max(len(set(s[:t])&set(s[t:])) for t in range(1,n))
    return k,b,R
bad=0; shape_bad=0; at=0
for n in range(2,10):
    for s in forms(n):
        k,b,R=props(s)
        if R>n//2: continue
        if k*b>R*(n-R): bad+=1
        if R>0 and k*b==R*(n-R):
            at+=1
            ok=s[:R]==s[n-R:] and len(set(s[:R]))==R and set(s[R:n-R])<=set(s[:R])
            shape_bad+= not ok
print('letter forms 2..9 lines: against k*b <= R(n-R):',bad,'; at the ceiling:',at,'; not of the open-R close-R shape:',shape_bad)
# body's response page 5: sum of y over the song, and peak
def ys(x,lam):
    y=0; out=[]
    for v in x: y=v+lam*y; out.append(y)
    return out
x=[1,2,3,4,5]
for lam in (.5,.9):
    up=ys(x,lam); down=ys(x[::-1],lam)
    print('lambda',lam,': rising, sum within the song %.2f, peak %.2f; falling, sum %.2f, peak %.2f; with the tail after the song both %.2f'%(sum(up),max(up),sum(down),max(down),sum(x)/(1-lam)))
