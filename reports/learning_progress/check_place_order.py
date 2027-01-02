# formulas' first word (20:30): count place by place, and not in whole singings. Same proof, tried both ways.
import random
r=random.Random(7)
def comings(plan,i,k):            # the place of the k-th coming of line i, the song sung round and round
    at=[j for j,x in enumerate(plan) if x==i]; q,m=divmod(k-1,len(at)); return q*len(plan)+at[m]+1
T=sure=bad=und=0
for _ in range(3000):
    k=r.randint(2,4); strange=[i for i in range(k) if r.random()<.6] or [0]
    L=r.randint(k,8)
    def mk():
        p=list(range(k))+[r.randrange(k) for _ in range(L-k)]; r.shuffle(p); return p
    X,Y=mk(),mk(); K=3*L
    ok=all(comings(X,i,n)<=comings(Y,i,n) for i in strange for n in range(1,K+1))
    found=False
    for i in strange:                                  # slow at one note, quick at the rest
        for n in range(1,K+1):
            need={j:(n if j==i else 1) for j in strange}
            if max(comings(X,j,need[j]) for j in strange)>max(comings(Y,j,need[j]) for j in strange): found=True
    for _ in range(40):
        need={j:r.randint(1,K) for j in strange}
        if max(comings(X,j,need[j]) for j in strange)>max(comings(Y,j,need[j]) for j in strange): found=True
    T+=1; sure+=ok; bad+=ok and found; und+=(not ok and not found)
    if not ok and not found and und<4: print(X,Y,strange)
print('pairs',T,'sure',sure,'| sure and yet later for somebody:',bad,'| not sure and nobody found:',und)
