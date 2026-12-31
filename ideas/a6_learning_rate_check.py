import math
def run(seq,g):
    p=0.5; tot=0
    for t,x in enumerate(seq):
        tot+=-math.log2(p if x else 1-p)
        p+=g(t)*(x-p)
    return round(tot,3), round(p,3)
early=[0]+[1]*8; late=[1]*8+[0]
for name,g in [('KT-like 1/(t+2)',lambda t:1/(t+2)),
               ('first count most: g falls fast, 1/(t+2)^1.5',lambda t:1/(t+2)**1.5),
               ('first count most: g = 0.6*0.6^t',lambda t:0.6*0.6**t),
               ('recent count most: g fixed 0.3',lambda t:0.3),
               ('recent count most: 1/(t+2)^0.5',lambda t:1/(t+2)**0.5)]:
    e=run(early,g); l=run(late,g)
    print(f'{name:45s} break early: total {e[0]:6.3f} final p(keep) {e[1]:.3f} | break late: total {l[0]:6.3f} final {l[1]:.3f}')
