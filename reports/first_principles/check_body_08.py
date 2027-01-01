"""A check of body's response page 8, section 6 (a best length for a phrase; no arrow). Made-up waves only. Forecasts, by hand, before the run:
 1. A swinger that is damped enough answers most to the SLOWEST push: no best pace. The line is at damping ratio 0.707.
 2. A phrase twice as long, made of two alike halves, pushes at the body's pace exactly as hard as the short one. So there is no one best length.
 3. Something that follows the swell a moment later: added up, a swell and its reverse give the same; at its peak the swell gives more. So there IS an arrow, page 5's.
 4. Two slow waves that know nothing of each other look alike far oftener than the usual mark of one in twenty."""
import math, random, cmath
random.seed(2)
amp=lambda w,z:1/math.hypot(1-w*w,2*z*w)
print('1. pace of the strongest answer (own pace = 1):',{z:max((amp(w/100,z),w/100) for w in range(1,300))[1] for z in (.1,.3,.5,.7,.72,1,2)})
def push(f,T,pace,N=6000):   # strength of the part of the push that comes at the given pace, over many phrases
    return abs(sum(f((i*.01*T)%T)*cmath.exp(-2j*math.pi*pace*i*.01*T) for i in range(N)))*2/N
swell=lambda L:(lambda t:math.sin(math.pi*(t%L)/L))
two=lambda L:(lambda t:(1.0 if t<L/2 else .8)*math.sin(math.pi*((t%(L/2))/(L/2))))
print('2. push at the body\'s pace (one in ten): phrase of 10',round(push(swell(10),10,.1),3),'| of 20 in two nearly alike halves',round(push(two(20),20,.1),3),'| of 20 in one swell',round(push(swell(20),20,.1),3),'| of 14',round(push(swell(14),14,.1),3))
up=[i/50 for i in range(50)]; down=up[::-1]
def follow(x,lag=.9,tail=400):
    y=0;o=[]
    for v in x+[0]*tail: y=lag*y+(1-lag)*v; o.append(y)
    return sum(o),max(o)
print('3. follower: swell (sum, peak)',[round(v,3) for v in follow(up)],'| reverse',[round(v,3) for v in follow(down)])
def wave(n,f=.1,dt=1.0,r=.95):   # noise through a slow swinger
    a=2*r*math.cos(2*math.pi*f*dt); y=[0,0]
    for _ in range(n+200): y.append(a*y[-1]-r*r*y[-2]+random.gauss(0,1))
    return y[-n:]
def corr(a,b):
    n=len(a);ma=sum(a)/n;mb=sum(b)/n
    return sum((x-ma)*(y-mb) for x,y in zip(a,b))/math.sqrt(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))
for n in (60,120,300):
    hit=best=0
    for _ in range(1500):
        a,b=wave(n+10),wave(n+10); t=1.96/math.sqrt(n)
        hit+=abs(corr(a[:n],b[:n]))>t; best+=max(corr(a[:n],b[k:k+n]) for k in range(0,10))>t
    print('4. stretch of',n,'seconds: two strangers "alike" at one in twenty:',round(hit/1500,2),'| if the best of ten lags may be taken',round(best/1500,2))
