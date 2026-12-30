import itertools, math
def run(prior=(0.80,0.15,0.05), e=0.01, p=0.03, pw=0.5, song=None):
    # song: list of (line, strange?) soundings; first sounding of B is strange
    lines=sorted(set(l for l,_ in song))
    post=[]
    for h,pr in enumerate(prior):
        tot=0
        own_p={l:(pw if h==2 else p) for l in lines}
        if h in (1,2): own_p['B']=1.0     # meant: B owns it
        if h==0: own_p['B']=0.0           # slip: B does not own it
        for combo in itertools.product([0,1],repeat=len(lines)):
            o=dict(zip(lines,combo)); w=1
            for l in lines: w*= own_p[l] if o[l] else 1-own_p[l]
            if w==0: continue
            for l,s in song:
                ps=(1-e) if o[l] else e
                w*= ps if s else 1-ps
            tot+=w
        post.append(pr*tot)
    Z=sum(post); post=[x/Z for x in post]
    nxt=post[0]*(p*(1-e)+(1-p)*e)+post[1]*(p*(1-e)+(1-p)*e)+post[2]*(pw*(1-e)+(1-pw)*e)
    return post, nxt
songs={'once A B\' C':[('A',0),('B',1),('C',0)],
       "return with A B' C B'":[('A',0),('B',1),('C',0),('B',1)],
       "return without A B' C B":[('A',0),('B',1),('C',0),('B',0)],
       "another line A B' C D'":[('A',0),('B',1),('C',0),('D',1)]}
for k,s in songs.items():
    post,nx=run(song=s); print(f'{k:28s} meant {post[1]+post[2]:.2f}  way {post[2]:.2f}  next-new {nx:.2f}')
print('bits per return, e=0.01/0.1/0.001:',[round(math.log2((1-e)/e),1) for e in (0.01,0.1,0.001)])
import numpy as np
rng=np.random.default_rng(9); N=20000
c1=c2=c3=c2s=0
for _ in range(N):
    e,p,pw=np.sort(rng.random(3)*np.array([0.5,1,1]))  # e < p < pw
    e=min(e,0.49); pr=rng.dirichlet([1,1,1])
    R={k:run(prior=pr,e=e,p=p,pw=pw,song=s) for k,s in songs.items()}
    slip={k:v[0][0] for k,v in R.items()}; nx={k:v[1] for k,v in R.items()}
    ks=list(songs)
    if slip[ks[2]]>=slip[ks[0]]>=slip[ks[3]]>=slip[ks[1]]: c1+=1
    if nx[ks[1]]>nx[ks[0]]>nx[ks[2]]: c2+=1
    if nx[ks[1]]>=nx[ks[0]]>=nx[ks[2]]: c2s+=1
    if nx[ks[3]]>nx[ks[1]]: c3+=1
print('slip order drop>=once>=another>=return:',c1/N,' next-new return>once>drop strict:',c2/N,' weak:',c2s/N,' another>return:',c3/N)
for emax in (0.1,0.02):
    c=0;n=4000
    for _ in range(n):
        p,pw=np.sort(rng.random(2)); e=rng.random()*min(emax,p); pr=rng.dirichlet([1,1,1])
        a=run(prior=pr,e=e,p=p,pw=pw,song=songs["another line A B' C D'"])[1]; b=run(prior=pr,e=e,p=p,pw=pw,song=songs["return with A B' C B'"])[1]
        c+= a>b
    print('e below',emax,': another>return',c/n)
