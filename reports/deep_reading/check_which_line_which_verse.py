# Made-up songs only. Counts G1..G5 of FORECAST_which_line_which_verse.md
import random, itertools, math
R=random.Random(1101)
def classes(c):
    d={}
    for i,x in enumerate(c): d.setdefault(x,[]).append(i)
    return list(d.values())
def mix(c):                      # a random matching inside each class of look-alikes
    out=[None]*len(c)
    for g in classes(c):
        h=g[:]; R.shuffle(h)
        for i,j in zip(g,h): out[i]=j
    return out
def sing(tune,story,N=40000):
    n,V=len(tune),len(story); right=0; whole=0; sameline=0; sameverse=0; wrong=0; verses=0
    for _ in range(N):
        vs=mix(story); ok=0
        for v in range(V):
            ls=mix(tune)
            for l in range(n):
                if vs[v]==v and ls[l]==l: ok+=1
                else:
                    wrong+=1
                    if ls[l]==l: sameline+=1
                    if vs[v]==v: sameverse+=1
            verses+=vs[v]==v
        right+=ok; whole+=ok==n*V
    return right/N, whole/N, wrong/N, sameline/max(1,wrong), sameverse/max(1,wrong), verses/N
print("G1  tune  story   k*m  counted  of")
worst=0
for tune,story in [("ABCD","123"),("AABA","123"),("ABAB","123"),("AAAA","123"),("ABCD","111"),("AABA","111"),("ABCD","112"),("AABC","1122"),("ABAC","1112"),("AAAA","1111")]:
    k,m=len(set(tune)),len(set(story)); r=sing(tune,story)
    worst=max(worst,abs(r[0]-k*m)/(len(tune)*len(story)))
    print("   ",tune,story.ljust(5),k*m,round(r[0],2),len(tune)*len(story)," wrong lines: same line of another verse %.0f%%, another line of the same verse %.0f%%"%(100*r[3],100*r[4]))
print("    worst gap, in hundredths of the song:",round(100*worst,2))
print("G3 verses in no order, verses right on average:",[(V,round(sing("ABCD","1"*V,20000)[5],2)) for V in range(2,9)])
a=sing("ABCD","1112",200000); 
def exact(tune,story):
    t=math.prod(math.factorial(len(g)) for g in classes(tune)); s=math.prod(math.factorial(len(g)) for g in classes(story))
    return s*t**len(story)
print("G4 loose story: lines",round(a[0],2),"whole song right 1 in",exact("ABCD","1112"),"counted",round(a[1],3)); b=sing("AABA","1234",200000)
print("   loose tune : lines",round(b[0],2),"whole song right 1 in",exact("AABA","1234"),"counted",round(b[1],5))
def half(V,s,N=100000):           # no order but a hint that works with chance s at each verse
    tot=0
    for _ in range(N):
        left=list(range(V))
        for v in range(V):
            p=v if (R.random()<s and v in left) else R.choice(left)
            left.remove(p); tot+=p==v
    return tot/N
print("G5 verses, hint works: right verses counted, halfway mark, gap in hundredths of the song")
for V in (3,4,6,8):
    for s in (.25,.5,.75):
        c=half(V,s); h=1+s*(V-1); print("   ",V,s,round(c,2),round(h,2),round(100*(c-h)/V,1))
