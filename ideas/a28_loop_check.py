import math, itertools
from functools import lru_cache
from scipy.integrate import quad
@lru_cache(None)
def crp_mix(counts):
    n=sum(counts);k=len(counts)
    def f(v):
        if v<=0 or v>=1: return 0.0
        th=v/(1-v)
        return math.exp(k*math.log(th)+math.lgamma(th)-math.lgamma(th+n)+sum(math.lgamma(c) for c in counts))
    return quad(f,0,1,limit=200)[0]
def stretch_counts(seg):
    from collections import Counter
    return tuple(sorted(Counter(seg).values()))
def price(song):
    n=len(song); tot=0.0
    for k in range(n):
        for gaps in itertools.combinations(range(1,n),k):
            cuts=[0]+list(gaps)+[n]; p=1/(n*math.comb(n-1,k)); seen=set()
            for a,b in zip(cuts,cuts[1:]):
                seg=song[a:b]; p*=crp_mix(stretch_counts(seg))
                used=set()
                for x in seg:
                    if x in used: continue
                    unused_old=len(seen-used)
                    p*=1/(unused_old+1)
                    # must match: x old & in seen-used, or x new; prob uniform among options -> 1/(options)
                    used.add(x)
                seen|=used
            tot+=p
    return -math.log2(tot)
for s in ["ABABABAB","ABCABCABC","ABCDABCD","AAAABBBB","AAAABCDE","ABCDEEEE","ABCDEAAA","ABACADAE","AABBCCDD","ABABCDCD"]:
    print(s, round(price(s),2), flush=True)

def crp_seq_prob(seq):
    # v-mixture CRP probability of a sequence of 'which table' choices given as labels within one context; returns integral over v of product
    pass
def follow_stretch(seg, seen_before):
    # returns probability of seg under 'what follows what', one v per context, v even
    # first line: uniform among unused old + new
    from collections import defaultdict
    ctx=defaultdict(list)
    for a,b in zip(seg,seg[1:]): ctx[a].append(b)
    p=1.0
    stretch_lines=[]; 
    # identity bookkeeping for first line
    p*=1/(len(seen_before)+1)
    present={seg[0]}
    # walk in order to compute "new in context" identity options
    ctxseen=defaultdict(set); ctxcounts=defaultdict(list)
    order=[]
    for a,b in zip(seg,seg[1:]):
        if b in ctxseen[a]:
            order.append((a,'old',b))
        else:
            # options: lines in stretch so far not yet after a, plus unused old outside, plus brand new
            opts=len(present-ctxseen[a]) + len(seen_before-present) + 1
            order.append((a,'new',opts))
            ctxseen[a].add(b); present.add(b)
    # per context CRP mixture over v on the counts of successors
    from collections import Counter
    for a,succ in ctx.items():
        p*=crp_mix(tuple(sorted(Counter(succ).values())))
    for a,kind,o in order:
        if kind=='new': p*=1/o
    return p
def price2(song):
    n=len(song); tot=0.0
    for k in range(n):
        for gaps in itertools.combinations(range(1,n),k):
            cuts=[0]+list(gaps)+[n]; p=1/(n*math.comb(n-1,k)); seen=set()
            for a,b in zip(cuts,cuts[1:]):
                seg=song[a:b]
                # counts kind
                pc=crp_mix(stretch_counts(seg)); used=set()
                for x in seg:
                    if x in used: continue
                    pc*=1/(len(seen-used)+1); used.add(x)
                pf=follow_stretch(seg, seen)
                p*=0.5*pc+0.5*pf; seen|=set(seg)
            tot+=p
    return -math.log2(tot)
print('both kinds:')
for s in ["ABABABAB","ABCABCABC","ABCDABCD","AAAABBBB","AAAABCDE"]:
    print(s, round(price2(s),2), flush=True)
