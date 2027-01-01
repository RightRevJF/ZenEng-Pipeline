import itertools,random
random.seed(1)
def peak(o,l):  # what came before takes away: heard = s_i - sum_j l^(j) s_{i-j}
    return max(o[i]-sum(l**(j)*o[i-j] for j in range(1,i+1)) for i in range(len(o)))
def peakplus(o,l):
    return max(o[i]+sum(l**(j)*o[i-j] for j in range(1,i+1)) for i in range(len(o)))
bad=bad2=0;risebeat=0;n=0
for t in range(400):
    k=random.randint(3,6); s=[random.uniform(.1,1) for _ in range(k)]; l=random.uniform(.05,.9)
    best=max(peak(p,l) for p in itertools.permutations(s))
    fall=sorted(s,reverse=True); rise=sorted(s)
    n+=1
    if best-peak(fall,l)>1e-12: bad+=1
    if peak(rise,l)>=peak(fall,l)-1e-12: risebeat+=1
    if max(peakplus(p,l) for p in itertools.permutations(s))-peakplus(rise,l)>1e-12: bad2+=1
print(n,'sets; taking away: falling order not best',bad,'; rising as good as falling',risebeat,'; adding: rising not best',bad2)
o=[1,2,3,4]
for name,q in (('rising',o),('falling',o[::-1])):
    l=.5; h=[q[i]-sum(l**j*q[i-j] for j in range(1,i+1)) for i in range(4)]; print(name,h)
