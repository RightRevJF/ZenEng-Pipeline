"""The swap test: change the names of the heights all through a song, and ask each formula again. First principles, 2 Jan 2027.
The song is deep reading's made-up exercise (WHAT_THEY_SAY_TOGETHER, 3c). Heights in half-steps from home: 5, = -5, 1 = 0, 2 = 2, 3 = 4, 4 = 5, 5 = 7, 6 = 9, 8 = 12.
FORECASTS, written before the one run:
 S1 (proved) top, bottom and home kept, the five others changed about: all 120 songs are different songs, and all 120 pass what the first passes.
 S2 how many of the 119 keep the first line's ups and downs as they were: fewer than 15.
 S3 a formula that does see heights (the line turns once, on a named note): of made-up lines of seven that pass, a swap of the same kind leaves the verdict as it was in fewer than 15 of 100.
"""
import itertools, random
random.seed(3)
L=-5
V1=[[L,0,0,0,2,4,5,2],[L,0,0,0,2,4,2,0],[9,9,7,4,7,7,5,4],[L,0,0,0,2,4,5,2]]
R=[[12,12,9,7,9,7,4],[4,4,2]]; Rlast=[[12,12,9,7,9,7,4],[4,4,0]]
song=V1+R+V1+R+Rlast
def part(a,b): return next((i for i,(x,y) in enumerate(zip(a,b)) if x!=y),99)
def verdicts(s):
    v=s[:4]; r1=s[4:6]; r2=s[10:12]; r3=s[12:14]
    return (v==s[6:10],                              # the verses on one tune (nothing denies it)
            r1==r2,                                  # the same words, the same tune
            part(v[2],v[3])<=1,                      # lines 3 and 4 could change places; their words part at the second word
            [i for i,(a,b) in enumerate(zip(sum(r2,[]),sum(r3,[]))) if a!=b]==[9],   # the last refrain: changed on the changed word and nowhere else
            max(map(max,r3))-min(map(min,r3))<=12,   # what all sing is an octave wide or less
            r3[-1][-1]==0)                           # the last note of all is home
hs=sorted({x for l in song for x in l}); inner=[h for h in hs if h not in (min(hs),max(hs),0)]
base=verdicts(song); seen=set(); ok=0; same=0; sh=lambda l:[(b>a)-(b<a) for a,b in zip(l,l[1:])]
for p in itertools.permutations(inner):
    m=dict(zip(inner,p)); m.update({min(hs):min(hs),max(hs):max(hs),0:0})
    t=[[m[x] for x in l] for l in song]; seen.add(str(t)); ok+=verdicts(t)==base; same+=sh(t[0])==sh(song[0])
print('heights',hs,'all pass' if all(base) else base,'| songs',len(seen),'| with the same verdicts',ok,'| of these the first line goes the same ways in',same)
kept=n=0
while n<20000:
    l=random.sample(range(7),7); d=sh(l); tu=[i+1 for i in range(5) if d[i]!=d[i+1]]
    if len(tu)!=1: continue
    top,bot,home=6,0,l[-1]
    inn=[h for h in range(7) if h not in (top,bot,home)]; q=inn[:]; random.shuffle(q)
    if q==inn: continue
    m=dict(zip(inn,q)); t=[m.get(x,x) for x in l]; d2=sh(t); tu2=[i+1 for i in range(5) if d2[i]!=d2[i+1]]
    n+=1; kept+= tu2==tu
print('S3 verdict kept in',round(100*kept/n,1),'of 100')
