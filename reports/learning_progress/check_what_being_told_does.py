# A line sung for the first time goes as the line they know and then leaves it. The words change there, and share t of those who know the old line heed it.
# Heeding takes the old note away; it does not give the new one. By heads: k=a+(1-a)t are not carried by the old line.
import random
r=random.Random(5);bad=0;tie=0
for _ in range(400):
    a,t,p=r.random(),r.random(),r.random();q=(1-p)*r.random();rest=1-p-q
    k=a+(1-a)*t; said=k*(1+p-q)>1 and p>rest
    if abs(k*(1+p-q)-1)<.03 or abs(p-rest)<.03: tie+=1;continue
    v=[0,0,0]
    for _ in range(6000):
        if r.random()>a and r.random()>t: v[1]+=1; continue
        u=r.random(); v[0 if u<p else 1 if u<p+q else 2]+=1
    bad+=(v[0]>max(v[1],v[2]))!=said
print('mixes tried 400, too near to call',tie,', sum and room disagree',bad)
# everybody heeds: what then?  only custom
print('all heed (k=1): held <=> p>q and p>rest:',all(((1*(1+p/20-q/20)>1)==(p>q)) for p in range(21) for q in range(21-p)))
