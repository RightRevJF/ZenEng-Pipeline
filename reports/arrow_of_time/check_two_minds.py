import random
R=random.Random(23); N=20000; diff=lean=0; gain=0; u=2/3
for _ in range(N):
    P=[(R.random(),R.random()) for _ in range(20)]; a=max(P,key=min); b=max(P,key=lambda t:min(u*t[0],t[1])); diff+=a is not b; lean+=b[0]>b[1]; gain+=min(u*b[0],b[1])-min(u*a[0],a[1])
print("another tune",round(100*diff/N),"leans to the seeming",round(100*lean/N),"gain",round(gain/N,3))
bad=0
for _ in range(20000):
    g,s,u=R.uniform(.1,5),R.uniform(.1,5),R.random(); first=max(min(q/400*g,(1-q/400)*s) for q in range(401)); later=min(u*g,s); bad+=(later>=g*s/(g+s)-1e-12)!=(u>=s/(g+s)-1e-12); bad+=first>g*s/(g+s)+1e-9
print("exceptions",bad)
