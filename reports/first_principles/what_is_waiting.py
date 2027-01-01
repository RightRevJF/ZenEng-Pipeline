"""How long a word is held: effort falls as 1/length (c/d), and time has a price (k a unit: what is waiting behind it). Best length d = sqrt(c/k) (Niv, Daw, Joel, Dayan 2007, for acts in general).
Made-up songs: n lines; each line has some news, nu_i; what is waiting behind a place in line i: k_i = k0 + a * (news still to come after it). k0 > 0 small (a hearer's patience, the next breath).
By hand: news still to come never grows as the song goes, so d never falls from line to line, whatever the news and whatever a, k0, c: an ARROW; and a line that comes back with nothing new leaves the price where it was.
FORECASTS: W1 no exception in 5,000 made-up songs. W2 turned about (last line first) the order of lengths is reversed only if news is the same both ways: in fact the last line sung is always the longest, whichever line it is.
 W3 in verse-refrain songs (V R V R V R, each verse the same news, the refrain new only once) a refrain is held longer than the verse just before it in every song, and by more the later it comes."""
import random,math
r=random.Random(5)
def lengths(news,k0,a,c): 
    out=[]; left=sum(news)
    for x in news: left-=x; out.append(math.sqrt(c/(k0+a*(left+x/2))))
    return out
bad=last=0; N=5000
for _ in range(N):
    n=r.randint(3,12); nu=[r.choice([0,r.random()]) for _ in range(n)]; p=(r.uniform(.01,1),r.uniform(.1,5),r.uniform(.1,5)); d=lengths(nu,*p); bad+=any(y<x-1e-12 for x,y in zip(d,d[1:])); e=lengths(nu[::-1],*p); last+=e[-1]>=max(e)-1e-12
print('W1 exceptions',bad,'| W2 last is longest, either way round',last/N); ok=grow=0
for _ in range(N):
    m=r.randint(3,6); nu=[]; 
    for j in range(m): nu+=[1,0.6 if j==0 else 0]
    p=(r.uniform(.01,1),r.uniform(.1,5),r.uniform(.1,5)); d=lengths(nu,*p); g=[d[2*j+1]/d[2*j] for j in range(m)]; ok+=all(x>1 for x in g); grow+=all(y>=x-1e-12 for x,y in zip(g[1:],g[2:]))
print('W3 refrain longer than its verse',ok/N,'| by more each time, from the second on',grow/N)
