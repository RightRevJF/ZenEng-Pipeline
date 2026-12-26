# Test songs, 24 Dec: checks the hand sums on IDEA_one_note_or_two and IDEA_the_ear_is_the_first_teacher.
# Harmonic height h = log2(p*q) of the lowest ratio within 20 cents of each equal-tempered interval; toy chain.
import math
def height(semis,tol=20):
    best=None
    for q in range(1,33):
        for p in range(q,2*q+1):
            if math.gcd(p,q)!=1: continue
            if abs(1200*math.log2(p/q)-100*semis)<=tol:
                h=math.log2(p*q)
                if best is None or h<best[0]: best=(h,f'{p}/{q}')
    return best
H={k:round(height(k)[0],2) for k in range(13)}
def T(seq,theta=5.0):
    return [k if H[k]<=theta else sorted([j for j in H if H[j]<=theta],key=lambda j:(abs(j-k),H[j]))[0] for k in seq]
if __name__=='__main__':
    print({k:height(k) for k in range(13)})
    s=[1,6,11,2,8,3,10,4]; t=T(s)
    print(s,sum(H[k] for k in s)/8, t, sum(H[k] for k in t)/8, T(t)==t)
