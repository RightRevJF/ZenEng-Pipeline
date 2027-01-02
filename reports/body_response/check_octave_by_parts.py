"""Arithmetic for section 0 of IDEA_an_octave_of_room.md: the formula by parts, and the fact turned about. Made-up rooms only."""
import random
random.seed(9)
W=23
def seated(room,parts,key,switch):
    ok=0
    for low in room:
        if switch: ok+=all((key+a-low)%12<=W-w for a,w in parts)
        else:
            lo=min(a for a,w in parts); hi=max(a+w for a,w in parts); ok+=(key+lo-low)%12<=W-(hi-lo)
    return ok/len(room)
best=lambda r,p,s:max(seated(r,p,k,s) for k in range(12))
claim=lambda p:max(0,1-sum(min(1,max(0,1-(W-w+1)/12)) for a,w in p))
bad=0
for _ in range(4000):
    room=[random.choice((random.randint(0,11),round(random.gauss(0,3)))) for _ in range(random.randint(3,50))]
    parts=[(random.randint(0,14),random.randint(4,22)) for _ in range(random.randint(1,4))]
    bad+=best(room,parts,True)<claim(parts)-1e-12
print('rooms below the claim for parts:',bad,'of 4000')
# the fact turned about: wide part 19 (one voice) and narrow part 12 (all), against the same with the parts changed about
for name,allparts in (('all sing the refrain',1),('all sing the verse',0)):
    X=[(0,19),(5,12)]; Y=[(0,12),(5,19)]
    print(name,'| wide verse, narrow refrain: sure of',round(claim([X[allparts]]),3),'| narrow verse, wide refrain:',round(claim([Y[allparts]]),3))
print('verse 12 and refrain 12, seven apart: as parts',claim([(0,12),(7,12)]),'as one tune',round(claim([(0,19)]),3))
