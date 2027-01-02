import random
r=random.Random(31)
# each note i: need[i] = hearings a given crowd needs before the room holds it (0 for a plain note); any learning at all is just some such list
def held(c,need): return max(-(-n//k) for n,k in zip(need,c)) if c else 0      # whole singings of the song
bad=0;rev=0;und=0;T=0
for _ in range(3000):
    k=r.randint(2,5);plain=[r.random()<.4 for _ in range(k)]
    X=[r.randint(1,4) for _ in range(k)];Y=[r.randint(1,4) for _ in range(k)]
    S=[i for i in range(k) if not plain[i]]
    sure=all(X[i]>=Y[i] for i in S)
    later=False
    for t in range(200):
        need=[0 if plain[i] else r.randint(1,40) for i in range(k)]
        if t<k*2 and not plain[t%k]: need=[0 if plain[i] else (40 if i==t%k else 1) for i in range(k)]
        if held(X,need)>held(Y,need): later=True;break
    T+=1;bad+=(sure and later); und+=(not sure and not later)
print('pairs of plans',T,'| called sure and yet a crowd found for whom X is later:',bad,'| not called sure and no crowd found:',und)
