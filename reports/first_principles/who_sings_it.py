"""WHO SINGS IT: the counts for CANDIDATE_18. Made-up lines only. (First principles, 31 Dec 2026, evening)
A line x is sung by n of the M people there, and heard by all M. a = the share of it each one misses at a hearing (A16).
FORECASTS, by hand, committed before the run:
 1. Hearings until all n have every piece of a line of m pieces: about [ln(n*m) + 0.58]/ln(1/a) + 1/2. So it grows with the company only as a logarithm.
 2. With the price of effort proportional to (singers / hearers), the line all sing is always plainer on the average than the line one sings, for every size of company above one, and the gap grows with M and levels off.
 3. If a company counts as singing when a share s of it can, the plainest-needed limit stops falling with the company, but the gap to the best single singer still grows.
"""
import math, random, itertools
from collections import Counter
random.seed(6)
def hearings(n,m,a,T=4000):
    tot=0
    for _ in range(T):
        # the last of n*m pieces to be caught: each needs a geometric number of hearings
        u=random.random()**(1/(n*m)); tot+=max(1,math.ceil(math.log(1-u)/math.log(a)))
    return tot/T
W=Counter(sum(1 for i,j in itertools.combinations(range(6),2) if l[i]<l[j]) for l in itertools.permutations(range(6)))
def mean(theta): z=sum(w*math.exp(-theta*e) for e,w in W.items()); return sum(e*w*math.exp(-theta*e) for e,w in W.items())/z
if __name__=='__main__':
    print('1. hearings until all have it all (count / formula)')
    for a in (.3,.6):
        for m in (4,16): print('   missed',a,'pieces',m,[(n,round(hearings(n,m,a),1),round((math.log(n*m)+.577)/math.log(1/a)+.5,1)) for n in (1,10,100,1000)])
    print('2. dear pairs of a line of six, on the average: (sung by all, sung by one), price of effort 0.5, 1, 2')
    for th in (.5,1,2): print('   ',th,[(M,round(mean(th),1),round(mean(th/M),1)) for M in (1,2,5,20,200)])
    print('3. reach drawn from a bell: the least, the lower fifth, the greatest')
    for M in (1,5,20,100,500):
        r=[sorted(random.gauss(0,1) for _ in range(M)) for _ in range(2000)]; av=lambda f:round(sum(map(f,r))/len(r),2)
        print('   ',M,av(lambda x:x[0]),av(lambda x:x[int(.2*M)]),av(lambda x:x[-1]))
