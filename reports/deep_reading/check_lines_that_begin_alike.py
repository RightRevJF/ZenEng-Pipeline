# Forecast: FORECAST_what_the_tune_gives_back.md (pushed first). Made-up lines only: the 101 orders of six notes with seven rising pairs.
import itertools, random
random.seed(5)
L=[p for p in itertools.permutations(range(6)) if sum(a<b for a,b in itertools.combinations(p,2))==7]
h=lambda a,b: next((i for i in range(6) if a[i]!=b[i]),6); d=lambda a,b: sum(x!=y for x,y in zip(a,b))
P=[(h(a,b),d(a,b)) for a,b in itertools.combinations(L,2)]
n=len(P); print(len(L),'lines,',n,'pairs')
for k in range(3,7):
    q=[x for x,y in P if y==k]; print(f'differ at {k} places: {len(q)} pairs; notes shared from the start 0..4:',[round(100*sum(x==i for x in q)/len(q)) for i in range(5)])
mh=sum(x for x,_ in P)/n; md=sum(y for _,y in P)/n
c=sum((x-mh)*(y-md) for x,y in P)/(sum((x-mh)**2 for x,_ in P)*sum((y-md)**2 for _,y in P))**.5
print('F4 the two together:',round(c,2))
s=[sum(h(a,b)==0 for b in L if b!=a)/100 for a in L]; print('F2 share that part at the first note, for a given line: from',min(s),'to',max(s),'mean',round(sum(s)/len(s),2))
t=sum(len({x[0] for x in random.sample(L,4)})==4 for _ in range(200000))/200000; print('F3 four lines at random, all part at the first note:',round(t,2))
t2=sum(len({x[:2] for x in random.sample(L,4)})==4 for _ in range(200000))/200000; print('   all part by the second note:',round(t2,2))
