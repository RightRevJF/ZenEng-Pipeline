# arrow of time's own count of first principles' NOTE_the_high_note_and_the_turn: 101 six-note lines of seven climbing pairs (effort = earlier notes below)
from itertools import permutations, combinations
from fractions import Fraction as F
L=[p for p in permutations(range(6)) if sum(p[i]<p[j] for i,j in combinations(range(6),2))==7]; print(len(L))
mark=lambda p,t: abs(F(p[t])-F(sum(p[:t]),t))      # standing off from the mean of the notes before
lean=lambda p,t: F(sum(p[t:]),6-t)-F(sum(p[:t]),t)  # how high from T on, less how high before
up=lambda p,t: 1 if p[t]>F(sum(p[:t]),t) else -1 if p[t]<F(sum(p[:t]),t) else 0
tied=part=tot=sep=flip=0; named=set()
for t in range(1,6):
    b=max(mark(p,t) for p in L); best48={p for p in L if mark(p,t)==b}
    hi=max(lean(p,t) for p in L); lo=min(lean(p,t) for p in L); H={p for p in L if lean(p,t)==hi}; W={p for p in L if lean(p,t)==lo}; named|=H|W
    print("turn at",t+1,"| A48 best",len(best48),"| forward best",len(H),"| back best",len(W),"| in common",len(H&W))
    for p,q in combinations(L,2):
        tot+=1
        if mark(p,t)==mark(q,t): tied+=1; part+= up(p,t)!=up(q,t)
        if lean(p,t)!=lean(q,t): sep+=1
print("tied by A48",tied,"of",tot,"; parted by up or down",round(100*part/tied,1),"in 100; pairs the Muse's reading parts",round(100*sep/tot,1),"; lines named best by some wish",len(named))
