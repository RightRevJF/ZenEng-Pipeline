"""Page 3 counts. Plans listed whole; joins counted between lines, and then between notes. Made-up only; no song read.
Heights are counted round (mod K) so that a change can be made again to any line."""
import numpy as np, math, itertools
rng=np.random.default_rng(5)
def classes(X,Y):
    ux,ix=np.unique(X,axis=0,return_inverse=True); uy,iy=np.unique(Y,axis=0,return_inverse=True)
    h=rng.integers(0,2**63,size=(len(uy),2),dtype=np.uint64); out=np.zeros((len(ux),2),dtype=np.uint64)
    np.add.at(out,ix.ravel(),h[iy.ravel()]); return len(np.unique(out,axis=0))
def arrows(M,cuts): return [math.log2(classes(M[:,:c],M[:,c:])/classes(M[:,c:],M[:,:c])) for c in cuts]
def show(name,M,n,L,K):
    q=K**L; k=math.log(len(M),q); lines=[M[:,i*L:(i+1)*L] for i in range(n)]
    def fixed(drop): return len(np.unique(np.concatenate([lines[i] for i in range(n) if i not in drop],1),axis=0))==len(M)
    d=next(m for m in range(1,n+1) if not all(fixed(s) for s in itertools.combinations(range(n),m))) if n<=8 else None
    between=arrows(M,[i*L for i in range(1,n)]); notes=arrows(M,range(1,n*L))
    most=max(math.log(classes(M[:,:c],M[:,c:]),q) for c in [i*L for i in range(1,n)])
    print(f'{name:38s} songs {len(M):7d} k {k:.2f} d {d} k*d {k*d:.2f} par {n} most carried {most:.2f} lines')
    print('    between lines',[round(x,2) for x in between],'sum',round(sum(between),2)); print('    between notes',[round(x,2) for x in notes],'sum',round(sum(notes),2))
def allnotes(m,K): return np.array(list(itertools.product(range(K),repeat=m)),dtype=np.int16)
def used(M,e,a,L): return (M[:,[e]]==M[:,a*L:(a+1)*L]).any(1)
for K,L in((3,2),(4,2),(3,3)):
    print('--- heights',K,'notes to a line',L)
    F=allnotes(3*L,K); A,B,C=F[:,:L],F[:,L:2*L],F[:,2*L:]; D=(C+B-A)%K; M=np.concatenate([F,D],1)
    show('the change made again',M,4,L,K); show('and D ends on a note A used',M[used(M,4*L-1,0,L)],4,L,K)
    M2=allnotes(3*L,K); show('three free lines, last ends on A\'s note',M2[used(M2,3*L-1,0,L)],3,L,K)
# one tie through all the lines: the changes, taken in turn, come to nothing. n=6 and (one note a line would be no line) L=2,K=2; n=8 with K=2
for n,K,L in((6,3,1),(8,2,2),(6,2,2)):
    F=allnotes((n-1)*L,K); s=sum(((-1)**i)*F[:,i*L:(i+1)*L] for i in range(n-1)); H=((-1)**n*s)%K if False else (s if n%2==0 else -s)%K
    M=np.concatenate([F,H],1).astype(np.int16); print(f'--- {n} lines, one tie through all, heights {K}, notes {L}'); show('the changes come to nothing',M,n,L,K)
    if L>1: show('and the last ends on a note A used',M[used(M,n*L-1,0,L)],n,L,K)
# 3 of 6 different notes, by formula: joins inside the first line, then every join until the last note
K=6;w=3
ins=[math.log2(math.comb(K,i)/(K+1)) for i in range(1,w)]; print('first line of 3 different notes of 6: inside it',[round(x,2) for x in ins],'then',round(math.log2(math.comb(K,w)/K),2),'at every join until the last note')
# the ceiling with a room of c lines, eight lines, any kind of tie (page 1, 3 (ii) and (iii))
for c in (1,1.25,1.5,1.55,1.6,1.8,2): print('room',c,'k*d at most',round(max(d*min(8-d+1,c*(math.ceil(8/(d-1))-1)) for d in range(2,9)),2))
