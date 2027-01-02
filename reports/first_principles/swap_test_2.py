"""The swap test with the cost of moving (L5) let in. First principles, 2 Jan 2027. Same made-up song as swap_test.py.
FORECAST, written before the one run:
 S4 the sum of all steps, line by line: the song as written is among the five cheapest of its 120; and at least one scramble costs no more than a tenth over it.
"""
import itertools, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import swap_test as s
cost=lambda t: sum(abs(b-a) for l in t for a,b in zip(l,l[1:]))
c0=cost(s.song); C=[]
for p in itertools.permutations(s.inner):
    m=dict(zip(s.inner,p)); m.update({min(s.hs):min(s.hs),max(s.hs):max(s.hs),0:0})
    C.append((cost([[m[x] for x in l] for l in s.song]),p))
C.sort(); print('as written',c0,'| rank',sum(c<c0 for c,_ in C)+1,'of 120 | within a tenth over it',sum(c<=1.1*c0 for c,_ in C),'| dearest',C[-1][0]); print('inner',s.inner,'cheapest',C[:6])
