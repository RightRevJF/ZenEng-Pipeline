import numpy as np
g=np.random.default_rng(5)
def room(N,v,s,T=200000):
    k=g.binomial(N,s,T); rest=np.array([g.multinomial(n,[1/v]*v) for n in (N-k)[:40000]]); k=k[:40000]
    right=k+rest[:,0]; oth=rest[:,1:].max(1)
    ok=(right>oth)+.5*(right==oth)
    return round(100*ok.mean(),1),round(100*(1-right/N).mean(),1),round(100*(1-s)*(1-1/v),1)
print('N, lines, share that know: (the most are right, blurred, formula)')
for N in(40,10):
    for v,s in((2,.3),(2,.1),(4,.2),(4,.1),(8,.2)):print(N,v,s,room(N,v,s))
# F4 what a room can sing at the first singing: a place is singable if the same word-and-note place in the same line frame has come before
def first(h,n,new):           # h lines, n places; each line after the first has `new` places never met
    return round(100*(h-1)*(n-new)/(h*n),1)
print('F4 one new of eight, eight lines',first(8,8,1)); 
# two lines in three new: lines drawn so that two thirds are wholly new
print('two lines in three wholly new, of nine',round(100*(9-6)/9,1),'of which the first hearing takes away; with refrain heard once first: lines',9,'new',6)
for a,b,a2 in((.5,.5,.5),(.5,.5,.8),(.9,.9,.95),(.3,.8,.7)):
    print('listener a b a\'',a,b,a2,'on',round(a+b-a*b,2),'just before',round((1-b)*a+b*a2,2),'same',a,'elsewhere',round(a*(1-b/2),2))
