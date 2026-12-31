import random, math
random.seed(5)
def S(t,dur,c):  # forward sum of 2 log2 (rest b / rest a), rest = c + time spent so far
    tm={}; s=0
    for i in range(len(t)-1):
        tm[t[i]]=tm.get(t[i],0)+dur[i]
        a,b=t[i],t[i+1]; s+=2*math.log2((c+tm.get(b,0))/(c+tm[a]))
    return s
worst=0
for _ in range(20000):
    n=random.randint(2,16); t=[random.randint(0,5) for _ in range(n)]; t=[x for i,x in enumerate(t) if i==0 or x!=t[i-1]]
    if len(t)<2: continue
    dur=[random.choice((1,1,2,3,.5)) for _ in t]; c=random.choice((.1,1,5))
    tot={}
    for x,d in zip(t,dur): tot[x]=tot.get(x,0)+d
    pred=2*math.log2((c+tot[t[-1]])/(c+tot[t[0]]))
    worst=max(worst,abs(S(t,dur,c)-S(t[::-1],dur[::-1],c)-pred))
print('4b with unequal lengths of note, largest gap from 2 log2[(c+all time on last)/(c+all time on first)]: %.1e'%worst)
# a fourth way: a pull that is not the same up as down
def asym(t,p): return sum((1 if b>a else -1)*abs(b-a)**p for a,b in zip(t,t[1:]))
tune=[0,4,3,2,1,0]  # leap up, steps down, home to home
for p in (1,2,.5): print('pull up and down unlike, power',p,': forwards',asym(tune,p),' backwards',asym(tune[::-1],p))
