"""Hostile check of wall_readings.py, by its own writer, before judging research's. Made-up lines only, drawn at random.
'Noticed' is a yes or no for each reading:
 3 the line sung oftenest is the boldest of all, by mean move AND by width     5 two lines one step apart at one place that is not the last
 6 some line's early waits are the far ones     7 a longer line, holding a stretch of an earlier one, comes when that one has been sung only once
 8 the line with most that is new is one sung once     9 an odd note does not come back with its line     10 notes of rest are rarer on the strong places than off them
FORECASTS, written before the run:
 F1 taken song by song and not line by line, 6 leaves alone 2,779 plans of eight lines (codes' figure), against my 2,603 line by line.
 F2 of the fifteen plans of four lines 6 notices A B A A and no other.
 F3 3 goes off in about a third of random songs of two lines: too often to mean anything by itself.
 F4 10 goes off in just under half of random songs: the same.
 F5 A A B A is not the plan least often noticed: the loop is, and A A B B and A B A B do as well as A A B A.
"""
import random
from wall_readings import *
def notice(song,plan):
    r={}; a=w3(song); r[3]=bool(a) and a[0]==a[1]==a[2]; r[5]=w5(song)[1]>0; r[6]=w6(plan)>0
    first={}; cnt={}; n7=False
    for s in song:
        x=s['line']
        if x not in first:
            for e,(nn) in first.items():
                m,me=moves(s['notes']),moves(nn)
                if len(s['notes'])>len(nn) and cnt[e]==1 and any(m[i:i+2]==me[k:k+2] for i in range(len(m)-1) for k in range(len(me)-1)): n7=True
            first[x]=s['notes']
        cnt[x]=cnt.get(x,0)+1
    r[7]=n7; r[8]=w8(song)['the line with most that is new is sung once']; r[9]=w9(song)>0
    g=w10(song); r[10]=g is not None and g<0
    return r
def line(rng):
    n=rng.choice([6,7,8]); up=[0,2,4,5,7,9,11,12]; k=rng.randrange(8); L=[up[k]]
    while len(L)<n: k=max(0,min(7,k+rng.choice([-2,-1,-1,0,1,1,2]))); L.append(up[k])
    return L
def whole(names):   # song by song: heavier this way round than backwards for some way of learning (steps are enough)
    d={}
    for i,x in enumerate(names): d.setdefault(x,[]).append(i)
    for t in range(1,len(names)):
        c=0
        for v in d.values():
            h=len(v)
            for j in range(1,h): g=v[j]-v[j-1]; c+=g*((j<=t)-((h-j)<=t))
        if c>0: return True
    return False
if __name__=='__main__':
    F=list(forms(8)); print('F1 song by song, left alone:',sum(not whole(f) for f in F))
    print('F2 noticed by 6:',[''.join('ABCD'[x] for x in f) for f in forms(4) if w6(f)])
    rng=random.Random(1); T=4000
    for f in forms(4):
        c={k:0 for k in (3,5,6,7,8,9,10)}; none=0; few=0
        for _ in range(T):
            L=[line(rng) for _ in range(4)]; s=[dict(line=x,notes=L[x],first=[i%3 for i in range(len(L[x]))],by='one') for x in f]
            r=notice(s,f); none+=not any(r.values()); few+=not any(v for k,v in r.items() if k not in (3,10))
            for k in c: c[k]+=r[k]
        print(''.join('ABCD'[x] for x in f),' '.join(f'{k}:{100*v/T:3.0f}' for k,v in c.items()),'| none goes off',round(100*none/T),'| none but 3 and 10',round(100*few/T))
