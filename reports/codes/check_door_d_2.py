import re
src=open('check_door_d.py').read().split("for place in (False,True):")[0]
exec(src)
for place in (False,True):
    rng=np.random.default_rng(4); n=3000; own=de=plain=0
    for _ in range(n):
        L=song(rng)[:4]; A,_b=both(L,10,place); s=np.array([S(x) for x in L]); k=A.argmax()
        own+=k<3; de+=s[k]>s.mean()
    print('no lone strange line;','tied to places' if place else 'anywhere','| a line with the habit tops',round(100*own/n),'| dearer than the mean',round(100*de/n))
