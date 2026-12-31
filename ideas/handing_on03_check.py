import itertools, math, sys
q=3; L=[(a,b) for a in range(q) for b in range(q)]   # a line: two notes, three heights
def add(x,y): return tuple((u+v)%q for u,v in zip(x,y))
def sub(x,y): return tuple((u-v)%q for u,v in zip(x,y))
def par(a,b,c): return add(c,sub(b,a))   # d is to c as b is to a
def classes(code,t):
    fut={}
    for x in code: fut.setdefault(x[:t],[]).append(x[t:])
    return len({hash(frozenset(v)) for v in fut.values()})
def report(name,code,n):
    code=list(set(code))
    k=math.log(len(code),9)
    # d: smallest distance in lines; plans are not linear, so check pairs smartly: sample all if small
    if len(code)<=3000:
        d=min(sum(a!=b for a,b in zip(x,y)) for x,y in itertools.combinations(code,2))
    else:
        # distance 1 test: two songs differing in one line only?
        seen=set(); d=None
        for x in code:
            for i in range(n):
                key=(i,x[:i]+x[i+1:])
                if key in seen: d=1; break
                seen.add(key)
            if d: break
        d=d or 2  # (3 or more not expected for these plans; checked below on the four-line one)
    f=[classes(code,t) for t in range(1,n)]
    b=[classes([x[::-1] for x in code],n-t) for t in range(1,n)]
    arrow=sum(math.log2(u/v) for u,v in zip(f,b))
    carry=max(math.log(max(u,v),9) for u,v in zip(f,b))
    print(f'{name}: songs {len(code)}, k {k:.2f}, d {d}, k*d {k*d:.2f} (par {n}), arrow {arrow:+.2f} bits, joins fwd {f} bwd {b}, most carried {carry:.2f} lines'); sys.stdout.flush()
# four lines, tie of three only, and with the IF
four=[(A,B,C,par(A,B,C)) for A in L for B in L for C in L]
report('four, change only',four,4)
report('four, change + D ends on a note of A',[s for s in four if s[3][1] in s[0]],4)
# eight lines: two fours; long IF (H ends on a note of A); local IF (D on A's, H on E's)
eight_long=[(A,B,C,par(A,B,C),E,F,G,par(E,F,G)) for A in L for B in L for C in L for E in L for F in L for G in L]
report('eight, two changes, no IF',eight_long,8)
report('eight, long IF (H ends on a note of A)',[s for s in eight_long if s[7][1] in s[0]],8)
report('eight, local IFs (D on A, H on E)',[s for s in eight_long if s[3][1] in s[0] and s[7][1] in s[4]],8)
