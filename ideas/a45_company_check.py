import numpy as np
rng=np.random.default_rng(5)
p,f=1/20,11/20
def run(N,m,K_other,T=10,R=20000):
    # notes: 0 = maker's, 1 = custom favourite, 2.. = others (rest spread evenly)
    rest=1-p-f; probs=np.array([p,f]+[rest/K_other]*K_other); K=len(probs)
    cur=np.zeros(R,int)
    for t in range(T):
        know=rng.random((R,N))>m
        draw=rng.choice(K,size=(R,N),p=probs)
        voice=np.where(know,cur[:,None],draw)
        if N==1: cur=voice[:,0]; continue
        counts=np.zeros((R,K)); 
        for k in range(K): counts[:,k]=(voice==k).sum(1)
        counts+=rng.random((R,K))*1e-3  # random tie-break
        cur=counts.argmax(1)
    return (cur==0).mean()
for K in (1,4,8):
    print('others spread over',K,'notes')
    for m in (0.3,0.5,0.7):
        print(' m',m,[round(run(N,m,K),2) for N in (1,3,10,40)])
