"""Count for FORECAST_the_one_open_note.md. Made-up notes only; no song."""
from itertools import product, permutations
M=range(1,9)
costs={"size":lambda d:d,"square":lambda d:d*d,"root":lambda d:d**.5,"moves or not":lambda d:int(d>0),"leap or not":lambda d:int(d>2)}
n1={k:0 for k in costs}; n2=0; inside_none=0; two=more=none=same=0
for a,b,o in product(M,repeat=3):
    lo,hi=min(a,b),max(a,b); xs=[x for x in M if x!=o]; ins=[x for x in xs if lo<=x<=hi]
    if not ins: inside_none+=1
    for k,f in costs.items():
        c={x:f(abs(x-a))+f(abs(x-b)) for x in xs}; m=min(c.values())
        if ins and not any(c[x]==m for x in ins): n1[k]+=1
        if k=="size":
            if not ins:
                want={x for x in (o-1,o+1) if x in M}
                if {x for x in xs if c[x]==m}!=want: n2+=1
            out=[c[x] for x in xs if x<lo or x>hi]
            if not out: none+=1
            elif min(out)-m==0: same+=1
            elif min(out)-m==2: two+=1
            else: more+=1
print("N1 no inside note:",inside_none,"exceptions:",n1); print("N2 exceptions:",n2)
print("N3 two more:",two,"same:",same,"more:",more,"none:",none)
ch=0
for p in permutations((2,3,4,5,6)):
    s=dict(zip((2,3,4,5,6),p)); a,x,b=s[3],s[4],s[5]
    if not min(a,b)<=x<=max(a,b): ch+=1
print("N4 swaps that change the verdict:",ch,"of 120")
