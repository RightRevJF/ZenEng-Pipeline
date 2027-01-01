import math,itertools,random
def kept(song,R=4,after=12):
    first={};last={};n={}
    for i,c in enumerate(song):
        if c in last and i-last[c]>max(last[c]-first[c],R): first[c]=i;n[c]=0
        elif c not in last: first[c]=i;n[c]=0
        last[c]=i;n[c]+=1
    e=len(song)-1+after
    return [c for c in last if e-last[c]<=max(last[c]-first[c],R)],first,last,n
s='ABCACBADCBDAEDCBEFDGEFAGFDCGEBFG'
k,f,l,n=kept(s); print(len(s),'kept',len(k),k,'backwards',len(kept(s[::-1])[0]))
print('hearings / least needed',{c:(n[c],math.ceil(2+math.log2((l[c]-f[c])/4))) for c in k})
print('rounds',{m:len(kept(''.join(chr(65+i%m) for i in range(32)))[0]) for m in range(1,9)},'after 0..12, most over rounds of 5..8',max(len(kept(''.join(chr(65+i%m) for i in range(N)),4,a)[0]) for m in range(5,9) for N in (32,64,200) for a in range(1,13)))
random.seed(1);bad=0
for _ in range(20000):
    R=random.randint(1,6); song=[random.randrange(random.randint(2,8)) for _ in range(random.randint(8,60))]; _,f,l,n=kept(song,R,1)
    bad+=sum(l[c]-f[c]>R*2**(n[c]-2)+1e-9 for c in l if n[c]>1)
print('exceptions to the hearings law',bad)
