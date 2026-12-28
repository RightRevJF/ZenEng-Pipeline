exec(open('lenfree.py').read().split('for n in')[0])
ths=[2**(i/2) for i in range(-4,15)]  # 0.25 .. 128, 19 points
def mixq(c):
    vals=[log2_crp(c,t) for t in ths]; m=max(vals)
    return m+math.log2(sum(2**(v-m) for v in vals)/len(ths))
