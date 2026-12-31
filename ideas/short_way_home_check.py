dear=lambda p: sum(1 for i in range(len(p)) for j in range(i+1,len(p)) if p[j]>p[i])
steps=lambda p: sum(abs(p[i+1]-p[i]) for i in range(len(p)-1))
C1=[0,-1,0,1,2,1,0]; C2=[0,1,2,1,0,-1,0]
for c in (-2,1,4):
    for n,C in (('C1',C1),('C2',C2)):
        s=[c]+C; print(c,n,'join',abs(c-C[0]),'steps',steps(s),'squared',sum((s[i+1]-s[i])**2 for i in range(len(s)-1)),'dear',dear(s))
