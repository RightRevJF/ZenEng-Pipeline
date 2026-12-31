import math
K=6
def heart_cost(j,a=.5):  # KT by heart: price of the j-th hearing of one place (note always the same)
    return -math.log2((j-1+a)/(j-1+K*a))
for w in (3,1):
    tie_cost=math.log2(w)  # tie with a choice of w: pays log2 w at each hearing (w=1: none)
    lbf=0; row=[]
    for j in range(1,21):
        lbf+=heart_cost(j)-tie_cost   # bits in favour of the tie over knowing by heart
        if j in (1,2,4,10,20): row.append((j,round(lbf,2)))
    print('tie leaving a choice of',w,': bits for the tie over knowing by heart, by hearing',row)
# by-heart learner who is sure after one hearing (L1: same song is the same): no gain after the first
print('by-heart learner sure after one hearing: the no-choice tie gains',round(math.log2(K),2),'bits at the first hearing and nothing after')
