"""The maintainer's question of 1 Jan 09:55: is the Muse's 'where the high note stands against the turn of the sentence' a case of A48?
Made-up lines: the 101 orders of six notes with seven dear pairs (all cost alike). The turn of the sentence is at syllable T (2 to 6).
A48 as mended: the mark at T is how far the note leaves the mean of those before it, UP OR DOWN ALIKE: |m_T|.
The Muse: s = +1 (from the turn on she shows herself) or -1 (she keeps herself back); reading s*D, D = mean height from T on, less mean height before T.
FORECASTS before the run:
 G1 by A48 the two sentences, turning at the same syllable, have the same best lines at every T; by s*D never the same.
 G2 of pairs of lines tied in |m_T|, fewer than half are parted by the sign of m_T.
 G3 s*D parts more than nine pairs in ten, and every pair it parts changes sides with s.
 G4 with a place and a sign there are ten wishes, and they name fewer than thirty of the 101 lines as best."""
import itertools
from fractions import Fraction as Fr
L=[p for p in itertools.permutations(range(6)) if sum(a<b for a,b in itertools.combinations(p,2))==7]
mean=lambda v: Fr(sum(v),len(v)); m=lambda p,T: p[T-1]-mean(p[:T-1]); D=lambda p,T: mean(p[T-1:])-mean(p[:T-1])
best=lambda f: {p for p in L if f(p)==max(map(f,L))}
print(len(L),'lines'); named=set(); tied=parted=nt=sw=tot=0
for T in range(2,7):
    e=best(lambda p:abs(m(p,T))); u=best(lambda p:D(p,T)); d=best(lambda p:-D(p,T)); named|=u|d
    print('turn at',T,'| A48 best, for both sentences:',len(e),'| shows herself:',len(u),sorted(u)[:2],'| keeps back:',len(d),sorted(d)[:2],'| in common',len(u&d))
    for a,b in itertools.combinations(L,2):
        tot+=1
        if abs(m(a,T))==abs(m(b,T)): tied+=1; parted+=m(a,T)!=m(b,T)
        nt+=D(a,T)!=D(b,T)
print('pairs tied by A48',tied,'of',tot,'; of these parted by up or down',parted,round(parted/tied,3))
print('pairs the Muse\'s reading parts',nt,round(nt/tot,3),'; lines named best by some wish',len(named))
