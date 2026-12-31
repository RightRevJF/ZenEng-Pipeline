"""After the one run (31 Dec 18:51), and not forecast: the same numbers on formulas' stricter list of twins, alike line by line and join by join (413 pairs), of which my 1,173 are the looser (alike in the total)."""
import sys, io, contextlib, itertools
sys.argv=['x','--run']
with contextlib.redirect_stdout(io.StringIO()):
    from when_a_line_is_missed import *
key=lambda a,b:(body(a),body(b),abs(a[-1]-a[0]),abs(a[-1]-b[0]),abs(b[-1]-a[0]))
tw=[(i,j) for i,j in allpairs if key(*S[i])==key(*S[j])]
print('twins, line by line:',len(tw))
for name,k in (('as in the rule',{}),('every move alike often',{'even':True}),('the rest carried along',{'carried':True})):
    V=[song(a,b,**k) for a,b in S]
    print(name,'| dear pairs',parted([x[0][0] for x in V],tw),'| full body',parted([x[0] for x in V],tw),'| let go',parted([x[1] for x in V],tw))
print('which of the four parts them (as in the rule):')
V=[song(a,b)[0] for a,b in S]
for i,nm in enumerate(('dear pairs','height x place','steps','squared steps')): print('  ',nm,'| 413:',parted([v[i] for v in V],tw)[0],'| 1,173:',parted([v[i] for v in V],twins)[0],'| kinds',kinds([v[i] for v in V]))
print('   all but height x place | 413:',parted([(v[0],v[2],v[3]) for v in V],tw)[0])
print('   first and last note of B alone | 413:',parted([(b[0],b[-1]) for a,b in S],tw)[0], '| last note alone',parted([b[-1] for a,b in S],tw)[0])
assert all(numbers(b)[1][1]==-(7*b[-1]-b[0]-15) for a,b in S)      # by hand: what a miss does to height x place reads the first and last note and nothing else
# by hand: weighted by size, a miss changes the squared steps by  -2*sum d*d + 2*sum|d| - |last d| + 2*sum d*(next d)
def bend(l): d=[y-x for x,y in zip(l,l[1:])]; return sum(x*y for x,y in zip(d,d[1:]))
def pred(l): d=[y-x for x,y in zip(l,l[1:])]; return -2*sum(x*x for x in d)+2*sum(map(abs,d))-abs(d[-1])+2*bend(l)
assert all(numbers(l)[1][3]==pred(l) for l in As+Bs)
print('the bend alone, sum of each move times the next (B only) | 413:',parted([bend(b) for a,b in S],tw)[0],'| 1,173:',parted([bend(b) for a,b in S],twins)[0],'| all pairs',round(parted([bend(b) for a,b in S],allpairs)[0]/len(allpairs),3))
print('bend with the last move | 413:',parted([(bend(b),abs(b[-1]-b[-2])) for a,b in S],tw)[0])
print('does the bend part a line from itself upside down and backwards?',sum(bend(b)!=bend(turned(b)) for b in Bs),'of',len(Bs))
L=lambda l:abs(l[-1]-l[-2])
print('twins with the same A:',sum(S[i][0]==S[j][0] for i,j in tw),'of',len(tw),'| with the same B:',sum(S[i][1]==S[j][1] for i,j in tw))
print('whole song (A thrice, B once): bend',parted([3*bend(a)+bend(b) for a,b in S],tw)[0],'| last moves',parted([3*L(a)+L(b) for a,b in S],tw)[0],'| both',parted([(3*bend(a)+bend(b),3*L(a)+L(b)) for a,b in S],tw)[0])
same=[(i,j) for i,j in tw if S[i][0]==S[j][0]]
print('of twins with the same A: squared steps part',parted([v[3] for v in V],same),'| dear pairs',parted([v[0] for v in V],same),'| steps',parted([v[2] for v in V],same),'| W differs in',sum(numbers(S[i][1])[0]!=numbers(S[j][1])[0] for i,j in same))
