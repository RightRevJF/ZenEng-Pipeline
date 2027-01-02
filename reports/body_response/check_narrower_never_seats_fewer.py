"""Count for FORECAST_narrower_never_seats_fewer.md. Made-up rooms only. A voice is (lowest easy note, width). A part is (where it lies, width). Anybody may take a part in any octave."""
import random
random.seed(21)
def can(v,key,part):
    low,W=v; a,w=part
    return (key+a-low)%12<=W-w          # some octave puts the part inside the voice
def best(room,parts): return max(sum(all(can(v,k,p) for p in parts) for v in room) for k in range(12))
rooms=lambda: [(random.randint(0,40),random.randint(8,45)) if random.random()<.5 else (random.choice((0,12))+round(random.gauss(0,3)),round(random.gauss(22,4))) for _ in range(random.randint(1,40))]
bad=more=0
for _ in range(5000):
    r=rooms(); w1,w2=sorted((random.randint(1,26),random.randint(1,26))); a,b=best(r,[(0,w1)]),best(r,[(0,w2)])
    bad+=a<b; more+=a>b
print('N1 one part: narrower seats fewer in',bad,'of 5000; more in',more)
bad2=0; ex=None
for _ in range(5000):
    r=rooms(); Y=[(0,random.randint(6,20)),(random.randint(-12,12),random.randint(6,20))]
    X=[(0,random.randint(4,Y[0][1])),(random.randint(-12,12),random.randint(4,Y[1][1]))]
    a,b=best(r,X),best(r,Y)
    if a<b: bad2+=1; ex=ex or (X,Y,a,b,len(r))
print('N2 two parts, each no wider but lying otherwise: seats fewer in',bad2,'of 5000; first:',ex)
# the same, but the narrower parts lie inside their fellows
bad3=0
for _ in range(5000):
    r=rooms(); Y=[(0,random.randint(6,20)),(random.randint(-12,12),random.randint(6,20))]
    X=[]
    for a,w in Y:
        u=random.randint(4,w); X.append((a+random.randint(0,w-u),u))
    bad3+=best(r,X)<best(r,Y)
print('two parts, each lying inside its fellow: seats fewer in',bad3,'of 5000')
