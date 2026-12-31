"""Page 3, section 3: the room the plan needs, with lines of three notes and two heights. Every song listed. Then page 4's tightest plans."""
import numpy as np, math
rng=np.random.default_rng(3)
def cls(x,y):
    ux,ix=np.unique(x,return_inverse=True); uy,iy=np.unique(y,return_inverse=True)
    h=rng.integers(0,2**63,size=len(uy),dtype=np.uint64); o=np.zeros(len(ux),dtype=np.uint64); np.add.at(o,ix,h[iy]); return len(np.unique(o))
def run(L):
    q=2**L; N=q**7; idx=np.arange(N,dtype=np.int64); cols=[(idx//q**i)%q for i in range(7)]
    H=np.bitwise_xor.reduce(np.stack(cols),0)          # two heights: a change and its undoing are the same, so the changes come to nothing = xor
    A=cols[0]; last=H&1; ok=np.zeros(N,bool)
    for b in range(L): ok|=((A>>b)&1)==last
    cols=[c[ok] for c in cols]+[H[ok]]
    k=math.log(ok.sum(),q); f=[];g=[]
    for t in range(1,8):
        p=sum(cols[i]*q**i for i in range(t)); u=sum(cols[i]*q**(i-t) for i in range(t,8)); f.append(cls(p,u)); g.append(cls(u,p))
    print(f'lines of {L} notes, two heights: songs {ok.sum()} k*d {2*k:.2f} most to be told apart {max(math.log(x,q) for x in f):.2f} lines; joins with an arrow {sum(a!=b for a,b in zip(f,g))}; arrow {sum(math.log2(a/b) for a,b in zip(f,g)):.2f}')
run(2); run(3)
for K,L in((7,6),(7,4),(5,5)):
    sets=sum(math.comb(K,j) for j in range(1,min(K,L)+1)); print('heights',K,'notes',L,'room',round(1+math.log(sets)/(L*math.log(K)),2))
import sys; sys.path.insert(0,'reports/codes')
import page_04_counts as pc
pc.P=11
for n,k in((5,2),(6,3),(7,3),(8,2),(8,3),(8,4),(8,5)):
    cols=[[pow(j,i,11) for i in range(k)] for j in range(1,n+1)]
    pc.rank.__defaults__=(11,); pc.inter_basis.__defaults__=(11,)
    h,b=pc.load(cols); print('any',k,'of',n,'settle the rest: d',n-k+1,'k*d',k*(n-k+1),'held',h,'backwards',b, 'as min(t,k):',h==[min(t,k) for t in range(1,n)])
# A B C C D, D goes on from B as B from A
A,B=[0,2,1,3],[1,3,3,2]; print('D =',[2*b-a for a,b in zip(A,B)])
cols=[[1,0,0],[0,1,0],[0,0,1],[0,0,1],[-1%11,2,0]]; print('A B C C D: held',pc.load(cols)); 
cols=[[1,0,0],[0,0,1],[0,0,1],[0,1,0],[-1%11,2,0]]; print('A C C B D: held',pc.load(cols))
