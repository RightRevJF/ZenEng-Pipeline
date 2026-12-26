# Unit learner for Job B hand example (test songs). Not run on any song.
# unknown event 4 bits, known event 2, stored chunk (len>=2) 1; greedy longest chunk.
def cost(line, E, C):
    E=set(E); i=0; c=0; parts=[]
    while i<len(line):
        best=None
        for ch in C:
            if len(ch)>=2 and line.startswith(ch,i) and (best is None or len(ch)>len(best)): best=ch
        if best: c+=1; parts.append('['+best+']'); i+=len(best); continue
        e=line[i]
        if e in E: c+=2; parts.append(e+'2')
        else: c+=4; parts.append(e+'4'); E.add(e)
        i+=1
    return c,parts
def learn(line, prev, E, C):
    E|=set(line); C.add(line)
    hist=''.join(prev)
    n=len(line); found=set()
    for L in range(n,1,-1):
        for s in range(n-L+1):
            sub=line[s:s+L]
            rest=line[:s]+'|'+line[s+L:]
            if sub in hist or sub in rest:
                if not any(sub in f for f in found): found.add(sub)
    C|=found
def run(lines):
    E=set(); C=set(); prev=[]; out=[]; Ks=[(set(),set())]
    for x in lines:
        c,p=cost(x,E,C); out.append((x,c,p)); learn(x,prev,E,C); prev.append(x); Ks.append((set(E),set(C)))
    return out,Ks
song=['abcd','abce','fgfg','fgfh','abcd','abci','fgfg','fgfd']
out,Ks=run(song)
for x,c,p in out: print(x,c,' '.join(p))
print('total',sum(c for _,c,_ in out))
# LP_k = c(x_k|K_{k-2}) - c(x_k|K_{k-1})
LP=[]
for k,x in enumerate(song,1):
    Ka=Ks[max(k-2,0)]; Kb=Ks[k-1]
    LP.append(cost(x,*Ka)[0]-cost(x,*Kb)[0])
print('LP',LP,'S',sum(l*(k)/8 for k,l in enumerate(LP,1)))
r,_=run(song[::-1]); print('reverse',[c for _,c,_ in r],sum(c for _,c,_ in r))
E,C=Ks[-1]; print('final chunks',sorted(C,key=len))
print('second hearing',[cost(x,E,C)[0] for x in song])

# ---- 24 Dec 16:54: the log2 code of JOB_B section 2, added beside the unit code (the unit code above is unchanged).
import math as _m
RANGE = 26   # size of the event range for the made-up letter songs; for real notes, intervals x lengths
def cost_log(line, E, C):
    E=set(E); i=0; c=0.0
    while i<len(line):
        best=None
        for ch in C:
            if len(ch)>=2 and line.startswith(ch,i) and (best is None or len(ch)>len(best)): best=ch
        if best: c+=_m.log2(len(C)+len(E)+1); i+=len(best); continue
        e=line[i]
        if e in E: c+=_m.log2(len(E)+1)
        else: c+=_m.log2(len(E)+1)+_m.log2(RANGE); E.add(e)
        i+=1
    return c
def run_log(lines):
    E=set(); C=set(); prev=[]; costs=[]; Ks=[(set(),set())]
    for x in lines:
        costs.append(cost_log(x,E,C)); learn(x,prev,E,C); prev.append(x); Ks.append((set(E),set(C)))
    return costs, Ks

# ---- per-note form of the log2 code: each token's bits spread evenly over the notes it covers; and the raw-event count s.
def parse_log(line, E, C):
    E=set(E); i=0; toks=[]
    while i<len(line):
        best=None
        for ch in C:
            if len(ch)>=2 and line.startswith(ch,i) and (best is None or len(ch)>len(best)): best=ch
        if best: toks.append((best, _m.log2(len(C)+len(E)+1), False)); i+=len(best); continue
        e=line[i]
        if e in E: toks.append((e,_m.log2(len(E)+1),True))
        else: toks.append((e,_m.log2(len(E)+1)+_m.log2(RANGE),True)); E.add(e)
        i+=1
    return toks
def per_note_log(lines):
    E=set(); C=set(); prev=[]; notes=[]; s=[]
    for x in lines:
        toks=parse_log(x,E,C); s.append(min(4,sum(1 for t in toks if t[2])))
        for t,b,_ in toks: notes += [b/len(t)]*len(t)
        learn(x,prev,E,C); prev.append(x)
    return notes, s
def p_stay(notes, h0=0.0125, beta=0.27, star=1.25):
    p=1.0
    for x in notes: p*=1-min(1,h0*_m.exp(beta*(x-star)**2))
    return p

# ---- 25 Dec: the learner given place. A first-order chain over tokens: a token that has followed the previous token before
# costs log2(successors of previous + 1); otherwise that plus the token's own log2 cost. Successors are learned after each line.
from collections import defaultdict as _dd
def cost_place(line, E, C, succ, prev_tok):
    E=set(E); i=0; c=0.0; toks=[]; p=prev_tok
    while i<len(line):
        best=None
        for ch in C:
            if len(ch)>=2 and line.startswith(ch,i) and (best is None or len(ch)>len(best)): best=ch
        if best: tok=best; own=_m.log2(len(C)+len(E)+1); i+=len(best)
        else:
            tok=line[i]; own=_m.log2(len(E)+1) + (0 if tok in E else _m.log2(RANGE)); E.add(tok); i+=1
        s=succ.get(p,set()); k=_m.log2(len(s)+1)
        c+= k if tok in s else k+own
        toks.append(tok); p=tok
    return c, toks
def run_place(lines):
    E=set(); C=set(); prev=[]; succ=_dd(set); p=None; costs=[]
    for x in lines:
        c,toks=cost_place(x,E,C,succ,p); costs.append(c)
        q=p
        for t in toks: succ[q].add(t); q=t
        p=toks[-1] if toks else p
        learn(x,prev,E,C); prev.append(x)
    return costs
