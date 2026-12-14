import random, m2_carry_from_notes as c, m1_spacing_optimum as m1
rng = random.Random(3)
fig = {}
def bar(label):
    if label not in fig:
        if label == "r": fig[label] = []
        else:
            durs = rng.choice([[1,1,1,1],[2,1,1],[1,1,2],[1.5,0.5,2]])
            fig[label] = [(d, rng.choice([-2,-1,0,1,2,3])) for d in durs]
    return fig[label]
def notes(labels, pad=0):
    out, t, p = [], 4.0*pad, 60
    for lb in labels:
        b = bar(lb); tt = t
        for d, step in b:
            p += step; out.append((tt, d, p)); tt += d
        t += 4.0
    return out
V=[f"v{i}" for i in range(8)]; C=["c0","c1","c2","c3","c0","c1","c4","c5"]; B=["b0","b1","b2","b3"]; R=["r","r"]
song=V+C+V+C+B+C+C; gaps=V+R+C+R+V+R+C+R+B+R+C+C
for name,P in m1.SETS.items():
    a=c.carry(notes(song),4,100,P); o=c.carry(notes(song,1),4,100,P); g=c.carry(notes(gaps),4,100,P)
    a=a[0] if isinstance(a,tuple) else a; o=o[0] if isinstance(o,tuple) else o; g=g[0] if isinstance(g,tuple) else g
    print(name, "aligned", round(a,4), "one-bar offset", round(o,4), "with rest breaks", round(g,4))
