# The maintainer, 22 Dec 2026: a question put to the Muse's arrow, not a mend of it.
# An antisymmetric measure of direction is largest for the most lopsided order (everything open, then everything closed).
# What if direction must hold at EVERY size: the whole, and each half, each read on its own with the same object?
# EXPECTATION, written before the run: the whole-song arrow alone likes A B A B R R (known, +3.17). With the halves added,
# A B R A B R should rise (each half A B R has an arrow of its own) and A B A B R R should gain little (A B A reads the same
# both ways, arrow 0). I expect the verse order to be first or tied first of the 90 under "whole plus halves"; if it is not, say so.
import itertools, math, sys
sys.path.insert(0, '.')
from arrow_hand_check import A, logP
def halves(x): n = len(x) // 2; return x[:n], x[n:]
def A_scales(x): a, b = halves(x); return A(x) + A(a) + A(b)
def A_mean(x): a, b = halves(x); return (A(x) / len(x) + A(a) / len(a) + A(b) / len(b))       # per line, so a size is not paid for its length
perms = sorted({''.join(p) for p in itertools.permutations('ABRABR')})
for name, f in (('whole only', A), ('whole plus halves', A_scales), ('per line, whole plus halves', A_mean)):
    r = sorted(perms, key=lambda p: -f(p)); v = f('ABRABR')
    print(name, '| verse order %.2f, rank %d of %d | top:' % (v, 1 + sum(f(p) > v + 1e-9 for p in perms), len(perms)), [(p, round(f(p), 2)) for p in r[:5]])
for x in ('ABRABR', 'ABABRR', 'BBRAAR', 'AABBRR'):
    a, b = halves(x); print(x, 'whole %.2f' % A(x), 'halves %s %.2f, %s %.2f' % (a, A(a), b, A(b)))
