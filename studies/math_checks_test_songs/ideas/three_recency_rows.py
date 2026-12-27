"""three_recency_rows.py (test songs, 27 Dec, maintainer 16:07 point 2): three made-up rows on which the three recency rules part.
(1) need by recency (DROPPING_RULE_offer_test_songs.md: need = sum (t - t_i)^-d, d = 0.77, lag in all lines since, need_new = 1);
(2) the wait is the price (deep reading: rank k = different lines since, counting itself; chance 1/(k H), H over ranks 1..M+1);
(3) the mark left behind (deep reading: chance (c_k + 1/(k H)) / (n + 1), c_k the returns so far at rank k, 'new' a rank of its own);
and the page's count, count / (N + 1), for reference.  Prices in bits of saying which line comes (no notes of new lines).
Letters are made-up lines.  No song is opened."""
import math
D = 0.77
def ranks_before(seq, t):
    """rank of seq[t] given seq[:t]: different lines since its last meeting, counting itself; None if new"""
    if seq[t] not in seq[:t]: return None
    last = max(i for i in range(t) if seq[i] == seq[t])
    return len(set(seq[last + 1:t])) + 1
def H(m): return sum(1.0 / j for j in range(1, m + 2))
def need_cost(seq, t):
    u = seq[t]; lines = set(seq[:t])
    need = {v: sum((t - i) ** -D for i in range(t) if seq[i] == v) for v in lines}
    return -math.log2(need[u] / (sum(need.values()) + 1.0))
def wait_cost(seq, t):
    k = ranks_before(seq, t); m = len(set(seq[:t])); return math.log2(k * H(m))
def mark_cost(seq, t):
    k = ranks_before(seq, t); m = len(set(seq[:t])); hh = H(m)
    c = {}
    for j in range(t):
        r = ranks_before(seq, j); key = 'new' if r is None else r; c[key] = c.get(key, 0) + 1
    return -math.log2((c.get(k, 0) + 1.0 / (k * hh)) / (t + 1))
def page_cost(seq, t):
    return -math.log2(seq[:t].count(seq[t]) / (t + 1))
def show(name, seq, t, ref=None):
    out = [f(seq, t) for f in (page_cost, need_cost, wait_cost, mark_cost)]
    print('%-34s line %d (%s): page %.2f | need by recency %.2f | the wait %.2f | the mark %.2f' % (name, t + 1, seq[t], *out))
    return out
print('Row a, the clock (all lines since, or different lines since): A B B B B B A, A\'s return against an immediate repeat B B')
a = show('A B B B B B A', 'ABBBBBA', 6); b = show('A B B B B B B (a repeat of B)', 'ABBBBBB', 6)
print('   dearer than the repeat by: need %.2f | wait %.2f | mark %.2f | page %.2f' % (a[1] - b[1], a[2] - b[2], a[3] - b[3], a[0] - b[0]))
print('\nRow b, the plan (two sections with no line in common): A B A B C D C D')
x = show('A B A B C D C D', 'ABABCDCD', 2); y = show('A B A B C D C D', 'ABABCDCD', 6)
print('   C\'s return less A\'s: page %+.2f | need %+.2f | wait %+.2f | mark %+.2f' % tuple(y[i] - x[i] for i in range(4)))
print('\nRow c, frequency (A last heard at the same lag and the same rank; heard four times, or once)')
p = show('A A A A B C D E A', 'AAAABCDEA', 8); q = show('B C D A E F G H A', 'BCDAEFGHA', 8)
print('   four times less once: page %+.2f | need %+.2f | wait %+.2f | mark %+.2f' % tuple(p[i] - q[i] for i in range(4)))
