# My own build, to check arrow of time's mend. Made-up lines only.
# All lines given could change places. He sings note by note; at each place he has the words and notes so far AND the note now due.
# He is lost if, at some place, two lines he cannot tell apart have different words there.
from itertools import product, combinations
def first(x,y):
    for i,(a,b) in enumerate(zip(x,y)):
        if a!=b: return i
    return len(x)
def lost(W,T):
    n=len(W[0])
    for me in range(len(W)):
        for i in range(n):
            live=[j for j in range(len(W)) if W[j][:i]==W[me][:i] and T[j][:i+1]==T[me][:i+1]]
            if len({W[j][i] for j in live})>1: return True
    return False
bad=tot=0
for L,n,k in ((2,4,2),(3,3,2)):
    S=list(product(range(k),repeat=n))
    for W in product(S,repeat=L):
        if len(set(W))<L: continue
        for T in product(S,repeat=L):
            rule=all(first(T[a],T[b])<=first(W[a],W[b]) for a,b in combinations(range(L),2))
            tot+=1; bad+= rule==lost(W,T)
print("cases",tot,"rule and singer disagree",bad)
