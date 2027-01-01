"""The join between lines costs its length times what is still open across it. Made-up joins only.
T_i: how long the join after line i is (from the line's last word to the next word). o_i: how many things are unfinished there (the sentence, and what it still owes). w(o): what o open things weigh to a hearer; w(0)=0, never falls.
FORECASTS: J1 x is no heavier than y for EVERY such w  <=>  for every t the joins with at least t open add up to no more in x (no exception, 20,000 pairs, tried against 200 random w each where the criterion fails or holds).
 J2 with the sentence open or shut only (o = 0 or 1) and the same joins in another order: change every stop for a run-on and every run-on for a stop, and every verdict turns over (no exception).
 J3 (by hand) four long joins and three short, three of the seven places running on: two tunes drawn at random are parted 60 times in 100.
 J4 one tune for three verses, each running on at 3 of 7 places drawn apart: the best place for the longest join is one where no verse runs on, in under half of made-up songs."""
import random
r=random.Random(4); bad=0
for _ in range(20000):
    n=7; o=[r.choice([0,0,1,1,2,3]) for _ in range(n)]; x=[r.choice([1,2,3,4,6]) for _ in range(n)]; y=[r.choice([1,2,3,4,6]) for _ in range(n)]
    L=lambda T,t: sum(a for a,b in zip(T,o) if b>=t); crit=all(L(x,t)<=L(y,t) for t in (1,2,3)); ok=True
    for _ in range(200):
        k=r.randrange(4); s=[0,0,0]
        if k<3: s[k]=1
        else: s=[r.random() for _ in range(3)]
        w=[0,s[0],s[0]+s[1],sum(s)]; ok&=sum(a*w[b] for a,b in zip(x,o))<=sum(a*w[b] for a,b in zip(y,o))+1e-9
    bad+=crit!=ok
print('J1 exceptions',bad)
turn=0; part=0; N=20000
for _ in range(N):
    T=[2]*4+[1]*3; x=T[:]; y=T[:]; r.shuffle(x); r.shuffle(y); o=[1]*3+[0]*4; r.shuffle(o); c=lambda T,o: sum(a*b for a,b in zip(T,o)); d=c(x,o)-c(y,o); e=c(x,[1-b for b in o])-c(y,[1-b for b in o]); turn+=(d!=-e); part+=d!=0
print('J2 exceptions',turn,'| J3 parted',round(part/N,3)); free=0
for _ in range(N):
    O=[set(r.sample(range(7),3)) for _ in range(3)]; free+=any(all(i not in s for s in O) for i in range(7))
print('J4 some place where no verse runs on',round(free/N,3))
