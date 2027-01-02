"""Count for FORECAST_room_where_the_words_change.md. Made-up notes only; no song."""
from itertools import product, combinations, permutations
H=range(1,7)
def straight(l): 
    u=all(x<=y for x,y in zip(l,l[1:])); d=all(x>=y for x,y in zip(l,l[1:])); return u or d
def ground(l): return sum(abs(x-y) for x,y in zip(l,l[1:]))
# R1: lines of 5 places, place p inside, d=2,3,4
ex=cases=0
for p in (1,2,3):
    for rest in product(H,repeat=4):
        a,b=rest[p-1],rest[p]; ok=[x for x in H if straight(rest[:p]+(x,)+rest[p:])]
        for d in (2,3,4):
            cases+=1
            if (len(ok)>=d)!=(straight(rest) and abs(a-b)>=d-1): ex+=1
print("R1 cases",cases,"exceptions",ex)
# R2: 7 places, changed places 1,3,5 (inside, none adjacent), fixed notes at 0,2,4,6
ex=cases=0
for A,B in product(H,repeat=2):
    fx=list(product(H,repeat=2))
    for ds in product((1,2,3,4),repeat=3):
        cases+=1; can=False
        for m1,m2 in fx:
            f=(A,m1,m2,B)
            if not straight(f): continue
            sets=[[x for x in H if min(f[i],f[i+1])<=x<=max(f[i],f[i+1])] for i in range(3)]
            if all(len(s)>=d for s,d in zip(sets,ds)):
                # every version, built whole, must be straight
                ch=[s[:d] for s,d in zip(sets,ds)]
                if all(straight((A,x,m1,y,m2,z,B)) for x in ch[0] for y in ch[1] for z in ch[2]): can=True;break
        if can!=(sum(d-1 for d in ds)<=abs(A-B)): ex+=1
print("R2 cases",cases,"exceptions",ex)
# R3: wide range so there are notes on both sides
ex=cases=0; seen={}
for s in range(0,5):
    a,b=20,20+s
    for d in range(1,9):
        m=d-s-1
        if m<=0: continue
        c=sorted(abs(x-a)+abs(x-b)-s for x in range(0,45))[:d]; cases+=1; seen[m]=sum(c)
        if sum(c)!=2*((m+1)**2//4): ex+=1
print("R3 cases",cases,"exceptions",ex,seen)
# R4
sg=lambda x:(x>0)-(x<0)
st=al=0
for a,b in product(range(1,13),repeat=2):
    f=lambda x:(sg(x-a),sg(b-x))
    al=max(al,len({f(x) for x in range(1,13)})); st=max(st,len({f(x) for x in range(min(a,b),max(a,b)+1)}))
print("R4 straight",st,"in all",al)
# R5
k=r=0
for p in permutations((2,3,4,5,6)):
    s=dict(zip((2,3,4,5,6),p)); s[1]=1; s[7]=7
    rest=[s[h] for h in (1,2,5,6,7)]
    room=abs(rest[1]-rest[2])>=2
    k+=straight(rest) and room; r+=room
print("R5 keep",k,"turn",120-k,"room alone keeps",r)
# R6
def need(rest,p,d):
    a,b=rest[p-1],rest[p]; base=ground(rest)
    extra=sorted(ground(rest[:p]+(x,)+rest[p:])-base for x in range(-5,15))[:d]
    return sum(extra)
P=(5,5,3,3,2,2,1); Q=(5,5,5,5,3,2,1)   # seven syllables, first version
for n,l in (("P",P),("Q",Q)):
    print("R6",n,"place 2:",need(l[:1]+l[2:],1,3),"place 4:",need(l[:3]+l[4:],3,3))
