"""need_reference.py (test songs, 27 Dec): a reference build of need by recency exactly as DROPPING_RULE_offer_test_songs.md
defines it (sections 2 and 8), so that any build of it for judging research's part B can be checked against it on made-up
streams before any reading.  Nothing here is fitted; d = 0.77 is section 5's declared value.
  need(u, t) = sum over the meetings i of u of (t - t_i)^(-d),  t counted in units met since, at the unit's own level
  a unit met before costs  -log2( need(u, t) / (Z + 1) ),  Z = sum over stored units v of need(v, t)   (need_new = 1, section 8)
  a new unit costs         log2(Z + 1) + S                                                       (section 8)
  gain(k) = S + log2 need_k, so gain(1) - gain(k) = log2(need_1 / need_k) = d log2 k for a unit met once (Z cancels)."""
import math
D = 0.77
def need(stream, t, u):
    return sum((t - i) ** -D for i in range(t) if stream[i] == u)
def price(stream, t, S=0.0):
    """bits for stream[t] given stream[:t] (S: the spelled price of a new unit, left as an argument)"""
    Z = sum(need(stream, t, v) for v in set(stream[:t]))
    n = need(stream, t, stream[t])
    return math.log2(Z + 1) + S if n == 0 else -math.log2(n / (Z + 1))
if __name__ == '__main__':
    print('Section 5 check: a line met once, returning at distance k in lines, against distance 1 (gain(1) - gain(k)):')
    for k in range(1, 9):
        fresh = ['x%d' % j for j in range(8)]
        s1 = ['A', 'A']; sk = ['A'] + fresh[:k - 1] + ['A']
        # the stores differ in size, so compare by need alone, as section 8 does: log2(need_1 / need_k)
        print('   k = %d: d log2 k = %.2f;  log2(need_1/need_k) = %.2f' % (k, D * math.log2(k), math.log2(need(s1, 1, 'A') / need(sk, k, 'A'))))
    print('\nSection 3 table, eight units met once at lags 1 to 8, with need_new = 1 (section 8) and with need_new = 0:')
    stream = ['u8', 'u7', 'u6', 'u5', 'u4', 'u3', 'u2', 'u1']   # u1 met last (lag 1) ... u8 first (lag 8)
    t = len(stream); Z = sum(need(stream, t, v) for v in stream)
    for lag in (1, 2, 4, 8):
        n = (lag) ** -D
        print('   lag %d: %.2f bits (need_new = 1);  %.2f (need_new = 0)' % (lag, -math.log2(n / (Z + 1)), -math.log2(n / Z)))
    print('   a new unit: log2(Z + 1) = %.2f bits plus S' % math.log2(Z + 1))
