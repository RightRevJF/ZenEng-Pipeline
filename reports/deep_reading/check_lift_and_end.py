# Made-up lines only. First principles' formula takes the MEAN height from the turn on; the Muse's tune lifts and then comes home.
# Compare: mean form; top form (highest from the turn on, less highest before); and the end (below the line's middle or not).
import itertools
L=[p for p in itertools.product(range(6),repeat=6) if p[-1]==0 and all(1<=abs(a-b)<=3 for a,b in zip(p,p[1:]))]
print('lines that end at home and begin anywhere, steps of one to three:',len(L))
sg=lambda x:(x>0)-(x<0)
tot=ag=opp=tie=0
for T in range(1,6):
    for p in L:
        top=max(p[T:])-max(p[:T]); mean=sum(p[T:])/(6-T)-sum(p[:T])/T
        a,b=sg(top),sg(mean); tot+=1
        if a==0 or b==0: tie+=1
        elif a==b: ag+=1
        else: opp+=1
print('same line, same turn: agree',round(ag/tot,2),'opposite',round(opp/tot,2),'one of them silent',round(tie/tot,2))
for T in range(1,6):
    o=[p for p in L if sg(max(p[T:])-max(p[:T]))*sg(sum(p[T:])/(6-T)-sum(p[:T])/T)<0]
    print(' turn at note',T+1,': opposite in',round(len(o)/len(L),2),'e.g.',o[:1])
up=(1,2,1,0,4,0); print('a line that lifts once at the turn and falls home, turn at note 5:',up,'top form',max(up[4:])-max(up[:4]),'mean form',sum(up[4:])/2-sum(up[:4])/4)
up=(2,3,2,2,4,0); print('the same, from a higher start:',up,'top form',max(up[4:])-max(up[:4]),'mean form',sum(up[4:])/2-sum(up[:4])/4)

# only lines whose highest note stands once and from the turn on (the Muse's second tune): does the mean form call them 'coming out' too?
n=w=0
for T in range(3,6):
    for p in L:
        if max(p[T:])>max(p[:T]): n+=1; w+= sum(p[T:])/(6-T)-sum(p[:T])/T<=0
print('lines that lift to their top after the turn and then fall home:',n,'of which the mean form calls holding back or nothing:',w,round(w/n,2))
