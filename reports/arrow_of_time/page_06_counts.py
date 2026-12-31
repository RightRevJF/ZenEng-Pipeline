"""Page 6: how many known pieces each line asks for, as sung and from the end. Made-up notes only. No song is read."""
import random, itertools
def load(line,before):
    known=set()
    for l in before:
        for i in range(len(l)):
            for j in range(i+1,len(l)+1): known.add(l[i:j])
    n=len(line); f=[0]+[99]*n
    for j in range(1,n+1):
        for i in range(j):
            if j-i==1 or line[i:j] in known: f[j]=min(f[j],f[i]+1)
    return f[n]
def loads(song): return [load(song[t],song[:t]) for t in range(len(song))]
def show(name,song):
    a=loads(song); b=loads(song[::-1]); print('%-34s as sung %s total %d peak %d | backwards %s total %d peak %d'%(name,a,sum(a),max(a),b,sum(b),max(b)))
if __name__=='__main__':
    P=('012','435','687'); W=''.join(P)
    show('three parts, then the whole',P+(W,))
    show('loop',('0124',)*4); show('round of three',('012','435','687')*2); show('A A B A',('0124','0124','4310','0124')); show('all new',('0124','5768','9ab8','cdef'))
    show('a part used twice in the whole',('012','43','01243012')); show('parts that overlap in the whole',('0123','2345','012345'))
    show('two storeys, room three',tuple(''.join(chr(97+i) for i in range(3*k,3*k+3)) for k in range(9))+tuple(''.join(chr(97+i) for i in range(9*k,9*k+9)) for k in range(3))+(''.join(chr(97+i) for i in range(27)),))
    show('growing by one: 0 1, 0 1 2, ...',tuple('0123456789'[:k] for k in range(2,9)))
    show('line, taken apart',('01243012','0124','012','01'))
    random.seed(1); bad=0
    for _ in range(3000):
        s=[''.join(random.choice('0123') for _ in range(random.randint(2,7))) for _ in range(5)]
        if loads([l[::-1] for l in s[::-1]])!=loads(s[::-1]): bad+=1
    print('P1 exceptions',bad,'of 3000')
    pk=tt=0; sh=0; N=20000; tot=[]
    for _ in range(N):
        s=[''.join(random.choice('0123') for _ in range(random.randint(2,8))) for _ in range(5)]
        a,b=loads(s),loads(s[::-1]); tot.append(sum(b)-sum(a)); d=max(b)-max(a)
        if d: 
            pk+=1; first=sum(len(l) for l in s[:2])<sum(len(l) for l in s[3:])
            if (d>0)==first: sh+=1
    print('P6 random songs of five lines: total arrow mean %.3f, not nought in %.2f; peak not nought in %.2f; of those, the way with the shorter lines first is lighter in %.2f'%(sum(tot)/N,sum(t!=0 for t in tot)/N,pk/N,sh/pk))
    # P4: longest reachable, brute check for R=2, n lines over one note kind and over two
    best={}
    for R in (2,3):
        L=[1]*0; longest=[]; s=[]
        cur='a'*R; s=[cur]; longest=[len(cur)]
        for _ in range(3): cur=cur*R; s.append(cur); longest.append(len(cur))
        print('P4 room',R,'lengths',longest,'loads',loads(s))
    # the 505 look-alike songs (A A B A, six notes to a line, A of dear 1, B of dear 7): how many pieces each weighs in all
    from collections import Counter
    inv=lambda p:sum(p[i]>p[j] for i in range(6) for j in range(i+1,6))
    A=[p for p in itertools.permutations(range(6)) if inv(p)==1]; B=[p for p in itertools.permutations(range(6)) if inv(p)==7]
    S=[tuple(''.join(map(str,x)) for x in (a,a,b,a)) for a in A for b in B]
    print('the 505, pieces in all:',sorted(Counter(sum(loads(s)) for s in S).items()),'; heaviest line differs from the end on',sum(max(loads(s))!=max(loads(s[::-1])) for s in S),'; lightest',[(s[0],s[2]) for s in S if sum(loads(s))==10])
    # mend (b): a line may also use what came earlier in itself
    def load2(line,before):
        known=set()
        for l in before:
            for i in range(len(l)):
                for j in range(i+1,len(l)+1): known.add(l[i:j])
        n=len(line); f=[0]+[99]*n
        for j in range(1,n+1):
            for i in range(j):
                p=line[i:j]
                if j-i==1 or p in known or p in line[:i]: f[j]=min(f[j],f[i]+1)
        return f[n]
    for R in (2,3):
        cur='a'; s=[]
        for _ in range(3):
            for _ in range(R-1): cur=cur+cur
            s.append(cur)
        print('with copying inside the line, room',R,'reaches',[len(x) for x in s],'loads',[load2(s[t],s[:t]) for t in range(3)])
