exec(open('a28.py').read().split("print('both kinds:')")[0].split("for s in [")[0])
from collections import Counter, defaultdict
def shared_mix(list_of_counts):
    def f(v):
        if v<=0 or v>=1: return 0.0
        th=v/(1-v); s=0.0
        for counts in list_of_counts:
            n=sum(counts);k=len(counts)
            s+=k*math.log(th)+math.lgamma(th)-math.lgamma(th+n)+sum(math.lgamma(c) for c in counts)
        return math.exp(s)
    return quad(f,0,1,limit=200)[0]
def follow_shared(seg, seen_before):
    ctx=defaultdict(list)
    for a,b in zip(seg,seg[1:]): ctx[a].append(b)
    p=1/(len(seen_before)+1); present={seg[0]}; ctxseen=defaultdict(set)
    for a,b in zip(seg,seg[1:]):
        if b not in ctxseen[a]:
            known=present|seen_before
            p*=1/(len(known-ctxseen[a])-(0)+1 - (0))  # options: known lines not yet after a, or new
            ctxseen[a].add(b); present.add(b)
    p*=shared_mix([tuple(sorted(Counter(s).values())) for s in ctx.values()])
    return p
def price3(song):
    n=len(song); tot=0.0
    for k in range(n):
        for gaps in itertools.combinations(range(1,n),k):
            cuts=[0]+list(gaps)+[n]; p=1/(n*math.comb(n-1,k)); seen=set()
            for a,b in zip(cuts,cuts[1:]):
                seg=song[a:b]; pc=crp_mix(stretch_counts(seg)); used=set()
                for x in seg:
                    if x in used: continue
                    pc*=1/(len(seen-used)+1); used.add(x)
                p*=0.5*pc+0.5*follow_shared(seg, seen); seen|=set(seg)
            tot+=p
    return -math.log2(tot)
for s in ["ABABABAB","ABCABCABC","ABCDABCD","AAAABBBB","AAAABCDE","ABCDEEEE","ABCDEAAA","ABACADAE","AABBCCDD","ABABCDCD"]:
    print(s, round(price3(s),2), flush=True)
