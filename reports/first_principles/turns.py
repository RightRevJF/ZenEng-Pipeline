"""What a list read off the words can settle about heights. First principles, 1 Jan 2027. Made-up lines only.
A line is an order of n different notes. A TURN at an inner place: the note is above both its neighbours, or below both.
A light place denies a turn. Told falsely = turns on light places.
FORECASTS, written before the one run:
 T1 (proved) betweenness keeps all 101 lines of dear 7 apart; the circle with two ways round (separation) does not.
 T2 the 101 show at least 14 of the 16 possible sets of turning places.
 T3 six notes, light-strong-light-strong: of all 720 lines between 60 and 100 tell nothing falsely; of the 101, between 8 and 16.
 T4 the last twin (upside down and backwards) is told apart by that pattern in at least half of the lines that are not their own twin.
 T5 what the list settles grows in step with the line: each further light place adds between 1.4 and 1.8 bits, for n = 6 to 16.
 T6 (proved) light and strong changed about: for two lines that turn equally often, every verdict by count turns over.
"""
import itertools, math
from collections import Counter
P=list(itertools.permutations(range(6)))
dear=lambda l: sum(l[i]<l[j] for i in range(6) for j in range(i+1,6))
L=[p for p in P if dear(p)==7]
turns=lambda l: frozenset(i for i in range(1,len(l)-1) if (l[i]-l[i-1])*(l[i+1]-l[i])<0)
def orbit(l,flip,rot):
    n=len(l); out=[]
    for r in range(n if rot else 1):
        m=tuple((x+r)%n for x in l); out.append(m)
        if flip: out.append(tuple(n-1-x for x in m))
    return min(out)
print('T1 kinds among the 101 | between',len({orbit(l,1,0) for l in L}),'| circle',len({orbit(l,0,1) for l in L}),'| circle both ways',len({orbit(l,1,1) for l in L}))
print('T2 sets of turning places among the 101:',len({turns(l) for l in L}),'of 16')
pats={'light first (x / x / x /)':{0,2,4},'strong first (/ x / x / x)':{1,3,5},'strong, two light':{1,2,4,5},'two light, strong':{0,1,3,4}}
for k,li in pats.items():
    f=lambda l: len(turns(l)&li)
    print('T3',k,'| of 720:',sum(f(l)==0 for l in P),'| of 101:',sum(f(l)==0 for l in L),'| spread over the 101:',dict(sorted(Counter(map(f,L)).items())))
    tw=lambda l: tuple(5-x for x in reversed(l))
    M=[l for l in L if tw(l)!=l]
    print('T4',k,'parted from the last twin:',sum(f(l)!=f(tw(l)) for l in M),'of',len(M))
def count(n,light):
    """orders of n different notes with no turn on any place in light: by the usual step-by-step count over up/down shapes"""
    # state: (rank of the last note among those so far, last direction)
    st={}
    for a in range(2):
        # two notes: rank 0 or 1 of the second
        st[(a,1 if a else -1)]=1
    for m in range(2,n):      # add note number m (0-based); the inner place is m-1
        new={}
        for (r,d),c in st.items():
            for q in range(m+1):
                e=1 if q>r else -1
                if e!=d and (m-1) in light: continue
                new[(q,e)]=new.get((q,e),0)+c
        st=new
    return sum(st.values())
prev=None
for n in range(6,17,2):
    light=set(range(0,n,2)); k=len([i for i in light if 0<i<n-1]); c=count(n,light); b=math.log2(math.factorial(n)/c)
    print('T5 n',n,'light inner places',k,'lines left',c,'of',math.factorial(n),'| bits settled %.2f'%b,'' if prev is None else '| more by %.2f'%(b-prev)); prev=b
assert count(6,{0,2,4})==sum(len(turns(l)&{2,4})==0 for l in P)
bad=0; N=0
for a,b in itertools.combinations(L,2):
    if len(turns(a))==len(turns(b)):
        N+=1; li={2,4}; st={1,3}
        x=len(turns(a)&li)-len(turns(b)&li); y=len(turns(a)&st)-len(turns(b)&st); bad+= x!=-y
print('T6 pairs that turn equally often',N,'exceptions',bad)
