"""For a song of copies: carry at each join (stretches crossing it) and the least loss with room R. Made-up letter forms."""
import itertools
def stretches(form):
    last={};out=[]
    for i,c in enumerate(form):
        if c in last: out.append((last[c],i))   # carried over joins last[c]..i-1
        last[c]=i
    return out
def carry(form): return [sum(1 for a,b in stretches(form) if a<=t<b) for t in range(len(form)-1)]
def least_loss(form,R):
    S=stretches(form); best=len(S)
    for r in range(len(S)+1):
        for keep in itertools.combinations(S,len(S)-r):
            if all(sum(1 for a,b in keep if a<=t<b)<=R for t in range(len(form)-1)): return r
for f in ['AAAA','ABAB','AABA','AABACADA','ABCABCAB','ABAC','ABABCBB']:
    print(f, 'carry',carry(f),'backwards',carry(f[::-1])[::-1],'least loss R=1:',least_loss(f,1),'backwards',least_loss(f[::-1],1),' R=2:',least_loss(f,2))
