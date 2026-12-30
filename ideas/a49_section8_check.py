import itertools, math, numpy as np
n=6; P=np.array(list(itertools.permutations(range(n))),float)
w=np.array([0,1,0,1,0,1.])
M=np.zeros_like(P)
for t in range(1,n): M[:,t]=np.abs(P[:,t]-P[:,:t].mean(1))
Fp=M@w                           # pitch voice: departure on strong syllables
Fl=P@w                           # length voice: a permutation of six lengths, longer on strong syllables
Fl=(Fl-Fl.mean())/Fl.std()*Fp.std()   # equal spread: "as strongly"
def shares(s,lam):
    A=Fp; B=s*Fl
    wa=np.exp(lam*A); wa/=wa.sum(); wb=np.exp(lam*B); wb/=wb.sum()
    da=(wa*A).sum()-A.mean(); db=(wb*B).sum()-B.mean()
    # bits taken from each voice: KL
    kla=(wa*np.log2(wa*len(A))).sum(); klb=(wb*np.log2(wb*len(B))).sum()
    return da/(da+db), kla, klb
for s in (1,2,3):
    out=[]
    for lam in (0.01,0.3,0.6,1.0):
        sh,ka,kb=shares(s,lam); out.append((lam,round(sh,3),round(kb,2)))
    print('rhythm',s,'x as strong; law 1/(1+s^2) =',round(1/(1+s*s),3),' (lambda, pitch share, bits from rhythm):',out)
