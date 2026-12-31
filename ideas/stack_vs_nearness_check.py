import random
random.seed(3)
def opens(tune):
    sung=set(); order=[]; recrossed=False
    for i,x in enumerate(tune):
        if i>0:
            a,b=sorted((tune[i-1],x))
            for y in range(a+1,b):
                if y in sung: continue
                if y in order: recrossed=True; continue
                order.append(y)
        sung.add(x)
        if x in order: order.remove(x)
    return order,recrossed
agree=tot=0; agree_rc=tot_rc=0
for _ in range(200000):
    n=random.randint(6,10); t=[0]
    for _ in range(n-1): t.append(max(-4,min(6,t[-1]+random.choice([-3,-2,-1,1,2,3]))))
    o,rc=opens(t)
    if len(o)<2: continue
    last=t[-1]; recent=o[-1]
    nearest=min(o,key=lambda y:(abs(y-last),-o.index(y)))
    if rc: tot_rc+=1; agree_rc+= nearest==recent
    else: tot+=1; agree+= nearest==recent
print('tunes with 2+ open notes, no open note crossed twice:',tot,' most recent open = nearest to where the tune is:',round(agree/tot,3))
print('tunes where an open note was crossed again:',tot_rc,' agree:',round(agree_rc/tot_rc,3))
print('essay opening:',opens([0,1,3,4,1,0,-2]),' swapped:',opens([1,0,-2,0,1,3,4]))
print('discriminating opening 0 1 3 4 | 0 -2 4:',opens([0,1,3,4,0,-2,4]),'last note 4')
