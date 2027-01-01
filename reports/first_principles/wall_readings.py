"""The walls as readings on a finished tune (maintainer, 1 Jan 08:20, II). NOT part of the engine: it says exactly what each count is, and tries it on made-up songs.
A song: a list of singings in order. Each: dict(line=name, notes=[height in semitones from home], first=[place in the bar of each note, 0 = the strong place], by='one' or 'all').
Every function returns a figure; 'notice' is said beside it. Nothing here is a score. Nothing is to be added up.
FORECASTS before the first run: 6 leaves alone about 2,779 of the 4,140 plans of eight lines (codes' count of plans never heavier than themselves backwards);
  a loop, a round and a noise are noticed by nothing but 10; A A B A is noticed by nothing; A B A A is noticed by 6."""
import itertools
SCALE={0,2,4,5,7,9,11}; REST={0,4,7}
def singings(song):
    d={}
    for i,s in enumerate(song): d.setdefault(s['line'],[]).append(i)
    return d
def moves(n): return tuple(b-a for a,b in zip(n,n[1:]))
def w3(song):      # where the line sung oftenest stands among the different lines, plainest first: by mean move, by width
    d=singings(song); top=max(len(v) for v in d.values()); o=[k for k,v in d.items() if len(v)==top]
    if len(d)<2 or len(o)>1 or top<2: return None
    f={k:(sum(map(abs,moves(song[v[0]]['notes'])))/max(1,len(song[v[0]]['notes'])-1), max(song[v[0]]['notes'])-min(song[v[0]]['notes'])) for k,v in d.items()}
    return tuple(1+sum(f[k][i]<f[o[0]][i] for k in f) for i in (0,1))+(len(d),)
def degree(h): 
    up=[0,2,4,5,7,9,11]; return 7*(h//12)+(up.index(h%12) if h%12 in up else None) if h%12 in up else None
def w5(song):      # pairs of different lines that differ in one note by one step: (at the last note, elsewhere)
    d=singings(song); L=[[degree(h) for h in song[v[0]]['notes']] for v in d.values()]; end=other=0
    for a,b in itertools.combinations(L,2):
        if len(a)==len(b) and None not in a+b:
            x=[i for i in range(len(a)) if a[i]!=b[i]]
            if len(x)==1 and abs(a[x[0]]-b[x[0]])==1:
                if x[0]==len(a)-1: end+=1
                else: other+=1
    return end,other
def turned(w):     # a line's waits: is there any way of learning for which it is heavier to hold this way round than backwards?
    c=0
    for j in range(len(w)//2):
        c+=w[j]-w[-1-j]
        if c>0: return True
    return False
def w6(names):     # lines whose early waits are the far ones
    d={}
    for i,x in enumerate(names): d.setdefault(x,[]).append(i)
    return sum(turned([b-a for a,b in zip(v,v[1:])]) for v in d.values())
def pieces(x,earlier):   # fewest pieces: one note, or a stretch that, moved as a whole, stands in an earlier line
    m=moves(x); E=[moves(e) for e in earlier]; n=len(x); best=[0]+[99]*n
    for i in range(n):
        best[i+1]=min(best[i+1],best[i]+1)
        for j in range(i+2,n+1):
            s=m[i:j-1]
            if any(s==e[k:k+len(s)] for e in E for k in range(len(e)-len(s)+1)): best[j]=min(best[j],best[i]+1)
    return best[n]
def w7(song):      # for each line when first sung: (notes, pieces then, how often the line it owes most to had been sung)
    out={}
    for i,s in enumerate(song):
        if s['line'] in out: continue
        before=song[:i]; e={b['line']:b['notes'] for b in before}; p=pieces(s['notes'],e.values())
        src=max(e,key=lambda k:pieces(s['notes'],[v for q,v in e.items() if q!=k]),default=None)
        out[s['line']]=(len(s['notes']),p,sum(b['line']==src for b in before) if src and p<len(s['notes']) else 0)
    return out
def w8(song,rooms=None):
    d=singings(song); al=[i for i,s in enumerate(song) if s['by']=='all']; r={}
    if al and len(al)<len(song):
        r['sung by all before it was heard']=sum(song[v[0]]['by']=='all' for v in d.values())
        r['different notes that lead in to all']=len({song[i-1]['notes'][-1]%12 for i in al if i and song[i-1]['by']=='one'})
    if al and rooms: lo,hi=max(a for a,_ in rooms),min(b for _,b in rooms); r['notes for all outside the room all have']=sum(not lo<=h<=hi for i in al for h in song[i]['notes'])
    k=w7(song); once=[x for x in k if len(d[x])==1]; 
    r['the line with most that is new is sung once']=bool(once) and len(once)<len(k) and max(k[x][1] for x in once)>max(k[x][1] for x in k if x not in once)
    return r
def w9(song):      # notes outside the scale, in lines that return, that do not come back at their place at every singing
    return sum(1 for v in singings(song).values() if len(v)>1 for i in v for t,h in enumerate(song[i]['notes']) if h%12 not in SCALE and any(t>=len(song[j]['notes']) or song[j]['notes'][t]%12!=h%12 for j in v))
def w10(song):     # share of notes of rest on the strong places, less the same share elsewhere
    a=[h%12 in REST for s in song for h,f in zip(s['notes'],s['first']) if f==0]; b=[h%12 in REST for s in song for h,f in zip(s['notes'],s['first']) if f!=0]
    return round(sum(a)/len(a)-sum(b)/len(b),2) if a and b else None
def forms(n):
    def rec(p,k):
        if len(p)==n: yield p; return
        for x in range(k+1): yield from rec(p+(x,),max(k,x+1))
    yield from rec((0,),1)
if __name__=='__main__':
    A=[0,2,4,2,0,2]; A2=[0,2,4,2,0,0]; B=[7,12,4,9,5,11]; C=[0,2,4,2,0,2,4,7]; bar=[0,1,2,0,1,2,0,1]
    mk=lambda plan,by=None:[dict(line=x,notes={'A':A,'a':A2,'B':B,'C':C}[x],first=bar[:len({'A':A,'a':A2,'B':B,'C':C}[x])],by=(by or 'o'*len(plan))[i].replace('o','one').replace('x','all')) for i,x in enumerate(plan)]
    for plan,by in (('AAAAAAAA',None),('ABCABCAB',None),('AABA',None),('ABAA',None),('AaBA',None),('AABA','oxox'),('ABAB','xoxo'),('AACA',None),('ACAA',None)):
        s=mk(plan,by); print(plan,by or '','| 3',w3(s),'| 5',w5(s),'| 6',w6(plan),'| 7',w7(s),'| 8',w8(s),'| 9',w9(s),'| 10',w10(s))
    o=mk('AABA'); o[0]=dict(o[0],notes=[0,2,3,2,0,2]); print('odd note in the first A only: 9 =',w9(o))
    F=list(forms(8)); q=[w6(f) for f in F]; print('6 on the 4,140 plans of eight: left alone',q.count(0),'noticed',len(F)-q.count(0))
    print('   of those left alone, how many hold no line three times:',sum(1 for f in F if w6(f)==0 and max(f.count(x) for x in f)<3))
