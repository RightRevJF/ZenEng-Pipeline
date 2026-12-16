import importlib.util, random, numpy as np, collections
sp = importlib.util.spec_from_file_location("d1", "d5_module.py"); d1 = importlib.util.module_from_spec(sp); sp.loader.exec_module(d1)
ct = d1.ct
seeds=[]; s=0
while len(seeds)<40:
    x=ct.GEN(ct.GEN_SEED+s); s+=1
    if d1.G(x): seeds.append(x)
def form(x):
    lines=[tuple(map(tuple,l)) for sec in x["sections"] for l in sec["lines"]]
    c=collections.Counter(lines); return len(lines), len(c), max(c.values())
b=[];a=[]
for i,x in enumerate(seeds[:12]):
    e,v=ct.push(x,d1.I,d1.G,d1.MOVES,random.Random(1000*i),500,50)
    b.append(form(x)+(round(d1.I(x),2),round(d1.d1b.HELD2(x),3))); a.append(form(e)+(round(v,2),round(d1.d1b.HELD2(e),3)))
print("(lines, line types, most hearings of one line, I, HELD) seed -> end")
for p,q in zip(b,a): print(p,"->",q)
print("H0", round(d1.d1b.H0,3))
