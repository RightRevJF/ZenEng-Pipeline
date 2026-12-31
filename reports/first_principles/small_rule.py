"""THE SMALL RULE A SONG KEEPS: the counts. Made-up lines only. (First principles, 31 Dec 2026, for the maintainer's 13:22.)

A line, as the rule sees it: an opening o (one of K), L-2 notes the rule does not look at, and a stop c (short or full).
  The rule, one-sided:  if a line stops short, the next opens as it opened. (After a full line, anything.)
  The rule, both sides: a line stops short if and only if the next opens as it opened.
Three hearers, each carrying the least he can:
  (a) the checker (codes' count: how many unlike beginnings / endings),
  (b) one who knows the rule and its chances (what he holds, in bits),
  (c) one who is still finding out whether the sign is tied to its reason (half his belief on tied, half on untied).
arrow = sum over ALL the joins between notes of (held forwards - held backwards), in bits. Above nought: heavier the way it is sung.

FORECASTS, written by hand before the first run and committed first:
 F1 (a), line joins only: +(n-1)h, h = log2(1+1/K) one-sided, 1 both sides (K >= 3), 0 both sides with K = 2.
 F2 (a), every join between notes: -(n-1)(L-2)h. So the sign of the arrow TURNS when the notes are counted and not only the lines.
 F3 (b), both sides, K >= 3, stops even: as F2 with h = 1.
 F4 (b), one-sided: per inner join (1-p)log2 K - H(p), so with p = 1/2 it turns over at K = 4: lighter as sung below four openings, heavier above.
 F5 (c), any K >= 3: -(n-1)(L-2)H(p), whatever K. (He must hold the opening in any case, to see whether it comes back.)
"""
import itertools, math, collections
from fractions import Fraction as Fr   # exact chances: the first run rounded, and one row (c, p=0.7) came out wrong for that reason alone
S,F='S','F'
def lines(K,L,inside=1):
    # inside = 1: the notes between do nothing. inside = 2 (L = 4 only): the third note says the second again, one of two: something in the line to follow
    if inside==1: return [(o,)+(0,)*(L-2)+(c,) for o in range(K) for c in (S,F)]
    return [(o,x,x,c) for o in range(K) for x in range(inside) for c in (S,F)]
def songs(K,L,n,inside=1):
    for t in itertools.product(lines(K,L,inside),repeat=n): yield sum(t,()), [(x[0],x[-1]) for x in t]
def p_known(sk,K,p,both):
    q=Fr(1,K); p=Fr(str(p))
    for i,(o,c) in enumerate(sk):
        q*= p if c==S else 1-p
        if i:
            po,pc=sk[i-1]
            if pc==S: q*= 1 if o==po else 0
            else: q*= (0 if o==po else Fr(1,K-1)) if both else Fr(1,K)
    return q
def p_unsure(sk,K,p,e=Fr(1,10),r=Fr(9,20)):
    p=Fr(str(p))
    def one(tied):
        q=Fr(1,K)
        for i,(o,c) in enumerate(sk):
            q*= p if c==S else 1-p
            if i:
                po,pc=sk[i-1]; ec=(1-e if pc==S else e) if tied else r
                q*= ec if o==po else (1-ec)/(K-1)
        return q
    return (one(True)+one(False))/2
def held(P,T,count=False):
    """bits held at each join, forwards and backwards: the least that tells apart beginnings with unlike futures."""
    fw=[];bw=[]
    for rev in (0,1):
        Q={(s[::-1] if rev else s):v for s,v in P.items() if v>0}
        out=[]
        for t in range(1,T):
            d=collections.defaultdict(dict)
            for s,v in Q.items(): d[s[:t]][s[t:]]=v
            cl=collections.Counter()
            for a,f in d.items():
                m=sum(f.values()); cl[frozenset(f) if count else frozenset((k,v/m) for k,v in f.items())]+=m
            out.append(math.log2(len(cl)) if count else -sum(v*math.log2(v) for v in map(float,cl.values()) if v>0))
        if rev: bw=out[::-1]
        else: fw=out
    return fw,bw
def report(name,P,L,n,count,fore):
    f,b=held(P,L*n,count); d=[x-y for x,y in zip(f,b)]
    lj=sum(d[i*L-1] for i in range(1,n)); print(f'{name:60s} line joins {lj:+.3f}  all joins {sum(d):+.3f}  forecast {fore:+.3f}  worst moment f {max(f):.2f} b {max(b):.2f}')
H=lambda p:-p*math.log2(p)-(1-p)*math.log2(1-p)
if __name__=='__main__':
    for K,L,n in ((2,3,3),(3,3,3),(3,4,3),(4,4,3),(5,3,3)):
        A=list(songs(K,L,n))
        for both in (False,True):
            P={s:p_known(k,K,.5,both) for s,k in A}; h=(0 if K==2 else 1) if both else math.log2(1+1/K)
            report(f'(a) checker, {"both sides" if both else "one-sided"}, K={K} L={L} n={n}',P,L,n,True,-(n-1)*(L-2)*h)
    for K,L,n,p in ((3,4,3,.5),(4,4,3,.5),(5,4,3,.5),(8,3,3,.5),(8,3,3,.8)):
        A=list(songs(K,L,n))
        P={s:p_known(k,K,p,True) for s,k in A}; report(f'(b) knows it, both sides, K={K} L={L} p={p}',P,L,n,False,-(n-1)*(L-2)*H(p))
        P={s:p_known(k,K,p,False) for s,k in A}; report(f'(b) knows it, one-sided, K={K} L={L} p={p}',P,L,n,False,(n-1)*(L-2)*((1-p)*math.log2(K)-H(p)))
    for K,L,n,p in ((3,3,3,.5),(3,4,3,.5),(5,3,3,.5),(5,4,3,.5),(8,3,3,.5),(5,3,3,.7),(3,3,4,.5)):
        A=list(songs(K,L,n)); P={s:p_unsure(k,K,p) for s,k in A}
        report(f'(c) finding out, K={K} L={L} n={n} p={p}',P,L,n,False,-(n-1)*(L-2)*H(p))
    # F6, written before it was run: with something in the line to follow (one bit), the worst moment is one bit worse backwards
    for K in (3,5):
        A=list(songs(K,4,3,2)); P={s:p_unsure(k,K,.5)/8 for s,k in A}; report(f'(c) finding out, one bit to follow inside, K={K} L=4',P,4,3,False,-(2)*(2)*1.0)
    print('most that J joins can teach about WHEN, log2 C(J, J//2):',{J:round(math.log2(math.comb(J,J//2)),2) for J in (3,7,11,15,18,23,31)})

def kt(a,b):
    q=1.0
    for i in range(a): q*=(i+.5)/(i+1)
    for j in range(b): q*=(j+.5)/(a+j+1)
    return q
def taught(song):
    """song: list of (opening, 'S' or 'F'). A54's number: log2 of [tied to its reason / not tied], fair beliefs."""
    n=collections.Counter()
    for (o,c),(o2,_) in zip(song,song[1:]): n[c,o==o2]+=1
    return math.log2(kt(n[S,True],n[S,False])*kt(n[F,True],n[F,False])/kt(n[S,True]+n[F,True],n[S,False]+n[F,False]))
if __name__=='__main__':
    X=[(a,c) for a in ('024','542','135','421') for c in (S,F)]        # short, then its echo
    Y=[(a,c) for a in ('312','246','653','130') for c in (F,S)]        # the contrary usage: full, then its echo
    print('X',round(taught(X),2),'Y',round(taught(Y),2))
    X1,Y1=X[:7]+Y[7:],Y[:7]+X[7:]
    print('last lines exchanged: X',round(taught(X1),2),'Y',round(taught(Y1),2))
    print('X turned round (letters, stop now at the start; same deals):',round(taught(X),2))
    AABA=[('024',S),('024',F),('542',F),('024',F)]
    print('A A B A, B new, first line short:',round(taught(AABA),2),' A A B A twice:',round(taught(AABA*2),2))
    print('loop',round(taught([('024',S)]*8),2),' one question and answer four times',round(taught([('024',S),('024',F)]*4),2))
    halves=[(i,c) for i in range(8) for c in (S,F)]; print('kept at every half-line, eight different lines:',round(taught(halves),2),' four different lines, each sung twice, only fresh joins counted (7):',round(math.log2(math.comb(7,3)),2))
