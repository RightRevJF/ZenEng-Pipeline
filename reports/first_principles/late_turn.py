"""Where is a turn heard by one who carries the line as a fading memory? First principles, 1 Jan 2027. Made-up lines only.
The memory m goes toward the note now sounding; after a note of length h what is left of the gap is a^h (0 < a < 1).
A turn of the memory falls at the END of note k just when m was moving one way in note k and moves the other way in note k+1.
d = how far the note stood from the memory when it came (A48's departure, with a fading memory in place of the plain mean).
FORECASTS, written before the one run:
 K1 (known) the memory never turns oftener than the line: no exception in 20,000 random lines.
 K2 (proved) on a line that turns once, the turn is heard on its note <=> fall > d * a^h: no exception.
 K3 (proved) heard there by EVERY fading memory <=> the next note is no higher than the line's first (an arch): no exception, tried at a up to 0.9999.
 K4 lines of eight different notes that turn once, a = 1/2, all notes alike: heard on its note in 50 to 80 of 100; with the turning note twice as long, 80 to 95.
 K5 A48 with the plain mean marks the turning note in 50 to 60 of 100 such lines (deep reading has 55); where it marks another, that other comes after the turn in at least 90 of 100.
 K6 one leap more makes it worse: raise the turning note alone by a step (the next note kept): at a = 1/2 and equal lengths the turn is never lost by it. (d and the fall grow by the same step, and only half of d counts.)
"""
import random, itertools
random.seed(1)
def sgn(x): return (x>1e-12)-(x<-1e-12)
def memory(l,a,h=None):
    h=h or [1]*len(l); m=l[0]; moves=[]; deps=[]
    for x,t in zip(l[1:],h[1:]):
        deps.append(x-m); moves.append(sgn(x-m)); m=x-(x-m)*a**t
    return moves,deps
def nturn(moves):
    s=[v for v in moves if v]; return sum(s[i]!=s[i+1] for i in range(len(s)-1))
bad=0
for _ in range(20000):
    n=random.randint(3,14); l=[random.randint(0,12) for _ in range(n)]; h=[random.choice([.5,1,1.5,2,4]) for _ in l]; a=random.random()
    bad+= nturn(memory(l,a,h)[0])>nturn([sgn(l[i+1]-l[i]) for i in range(n-1)])
print('K1 exceptions',bad)
def once(n):
    """arches and bowls of n different notes that turn once, inside; (line, place of the turn)"""
    for r in range(1,n-1):
        for c in itertools.combinations(range(n-1),r):
            up=list(c); dn=[x for x in range(n-1) if x not in c][::-1]
            l=up+[n-1]+dn; yield l,r
            yield [n-1-x for x in l],r
bad2=bad3=N=0
for n in (5,6,7,8):
    for l,k in once(n):
        for a in (.1,.3,.5,.7,.9,.99):
            for hk in (1,2,3):
                h=[1]*n; h[k]=hk; mv,dp=memory(l,a,h); N+=1
                heard = mv[k-1]!=0 and mv[k]==-mv[k-1]
                rule = abs(l[k]-l[k+1])>abs(dp[k-1])*a**hk+1e-12
                bad2+= heard!=rule
        every=all((lambda mv: mv[k]==-mv[k-1])(memory(l,a)[0]) for a in (.01,.1,.3,.5,.7,.9,.97,.99,.999,.9999))
        rule3= (l[k+1]<=l[0]) if l[k]>l[0] else (l[k+1]>=l[0])
        bad3+= every!=rule3
print('K2 tried',N,'exceptions',bad2,'| K3 exceptions',bad3)
S=list(once(8)); print('lines of eight that turn once inside:',len(S))
for a in (.25,.5,.75,.9):
    r=[]
    for hk in (1,2,4):
        c=0
        for l,k in S:
            h=[1]*8; h[k]=hk; mv,_=memory(l,a,h); c+= mv[k]==-mv[k-1]
        r.append(round(100*c/len(S)))
    print('K4 a',a,'heard on its note, of 100, held 1, 2, 4:',r)
same=late=0
for l,k in S:
    d=[0]+[abs(l[i]-sum(l[:i])/i) for i in range(1,8)]; b=max(d); w=[i for i in range(8) if abs(d[i]-b)<1e-9]
    if w==[k] or k in w: same+=1
    elif min(w)>k: late+=1
print('K5 A48 marks the turning note',round(100*same/len(S)),'of 100; elsewhere',len(S)-same,'of which after the turn',late)
lost=0; gained=0
for l,k in S:
    f=lambda L:(lambda mv: mv[k]==-mv[k-1])(memory(L,.5)[0])
    L2=list(l); L2[k]+= 1 if l[k]>l[0] else -1
    lost+= f(l) and not f(L2); gained+= f(L2) and not f(l)
print('K6 lost by one step more',lost,'gained',gained)
