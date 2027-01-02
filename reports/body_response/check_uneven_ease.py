"""Count for FORECAST_uneven_ease.md. Made-up voices and rooms only. Ease g is given at whole half-steps 0..W. A tune of width w has a note on its lowest and its highest place at least; here it may use every place between."""
import random
random.seed(33)
def sung(g,pos,w):                       # the tune lies from pos to pos+w above the lowest easy note
    W=len(g)-1
    return min(g[pos:pos+w+1]) if 0<=pos and pos+w<=W else 0
def place(g,low,key,w):                  # easiest octave for this voice in this key
    W=len(g)-1; r=(key-low)%12
    return max([sung(g,p,w) for p in range(r,W+1,12)] or [0])
def sure(g,w): return sum(place(g,0,k,w) for k in range(12))/12
def best(g,room,w): return max(sum(place(g,l,k,w) for l in room)/len(room) for k in range(12))
bad=0
for _ in range(3000):
    W=random.randint(10,34); g=[random.random() for _ in range(W+1)]
    if random.random()<.5: m=random.randint(0,W); g=[1-abs(x-m)/(W+1)*random.choice((.5,1)) for x in range(W+1)]
    room=[random.choice((random.randint(0,40),round(random.gauss(12,3)))) for _ in range(random.randint(1,40))]; w=random.randint(0,W)
    bad+=best(g,room,w)<sure(g,w)-1e-12
print('U1 below the claim in',bad,'of 3000')
W=22; pk=W/3
lean=[1-.5*(pk-x)/pk if x<=pk else 1-.5*(x-pk)/(W-pk) for x in range(W+1)]
flat=[1]*(W+1)
print('width: even ease, leaning ease (voices 22 wide)')
for w in (0,3,5,7,9,11,12,14,16,18,20,22): print(w,round(sure(flat,w),3),round(sure(lean,w),3))
a,b,c=sure(lean,7),sure(lean,11),sure(lean,16); print('U2',round(a,3),'>',round(b,3),a>b,'| U3 bought',round(a-b,3),'lost',round(b-c,3),'ratio',round((a-b)/(b-c),2))
for end in (0,.25,.75):
    L=[1-(1-end)*(pk-x)/pk if x<=pk else 1-(1-end)*(x-pk)/(W-pk) for x in range(W+1)]
    a,b,c=sure(L,7),sure(L,11),sure(L,16); print('ends at',end,'bought',round(a-b,3),'lost',round(b-c,3),'ratio',round((a-b)/(b-c),2))
