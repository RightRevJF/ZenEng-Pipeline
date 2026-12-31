"""May A55's breaks be added up? (Asked by body's response, 31 Dec 15:38.) A usage is offered N times and broken m times.
FORECASTS, by hand, before the run:
 1. One who already knows the share m/N: the breaks say m log2(N/m) together, wherever they fall. Exact.
 2. The fair learner (both ways even at first): what the breaks say depends on where they fall, and always broken is not nought (about 2.3 bits for 8).
 3. For him the most is said by a run of keepings and then a run of breaks, about half and half: a change of usage, and not a usage broken now and then.
"""
import itertools, math
def learner(s):   # s: 1 = broken, 0 = kept. Bits said by the breaks alone.
    t=0;b=0
    for n,x in enumerate(s):
        if x: t-=math.log2((b+.5)/(n+1)); b+=1
    return t
if __name__=='__main__':
    for N in (8,12,16):
        best={}
        for s in itertools.product((0,1),repeat=N):
            m=sum(s); v=learner(s); lo,hi,top,su,c=best.get(m,(9e9,-1,None,0,0)); best[m]=(min(lo,v),max(hi,v),s if v>hi else top,su+v,c+1)
        print(f'N={N}')
        for m in range(0,N+1):
            lo,hi,top,su,c=best[m]
            print(f'  {m:2d} broken | knows the share {(m*math.log2(N/m) if m else 0):5.2f} | learner: least {lo:5.2f} mean {su/c:5.2f} most {hi:5.2f}  {"".join(map(str,top))}')
