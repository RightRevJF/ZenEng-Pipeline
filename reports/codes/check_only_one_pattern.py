"""Count for FORECAST_only_one_pattern.md. Made-up signs only; no song."""
from itertools import product, combinations
def parts(L):
    out=set()
    for w in product(range(L),repeat=L):
        m={}; out.add(tuple(m.setdefault(x,len(m)) for x in w))
    return sorted(out)
def run(L,n,m):
    P=parts(L); pairs=list(combinations(range(L),2)); bad=cases=undoable=0; o4=0
    tunes=list(product(product(range(m),repeat=L),repeat=n))   # per place, a note for each line
    for words in product(P,repeat=n):
        ok=tu=wo=0; alldiff=allsame=False
        for t in tunes:
            cases+=1
            A=all((words[i][a]==words[i][b]) or (t[i][a]!=t[i][b]) for i in range(n) for a,b in pairs)  # holds the tune
            B=all((words[i][a]!=words[i][b]) or (t[i][a]==t[i][b]) for i in range(n) for a,b in pairs)  # holds the words
            ok+=A and B; tu+=A; wo+=B
            if all(len(set(x))==L for x in t): alldiff=alldiff or A; 
            if all(len(set(x))==1 for x in t): allsame=allsame or B
            if A and B:
                # O1: the pattern of changes is the words' own
                if any((t[i][a]!=t[i][b])!=(words[i][a]!=words[i][b]) for i in range(n) for a,b in pairs): bad+=1
        want=1
        for w in words:
            for j in range(len(set(w))): want*=max(m-j,0)
        if ok!=want: bad+=1
        if want==0: undoable+=1
        if not allsame or (m>=L and not alldiff): o4+=1
    print(f"lines {L} places {n} notes {m}: word patterns {len(P)**n}, cases {cases}, exceptions O1-O3 {bad}, O4 {o4}, cannot be done {undoable}")
run(2,3,3); run(2,3,4); run(3,3,3); run(3,3,2)
