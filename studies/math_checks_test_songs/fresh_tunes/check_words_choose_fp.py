"""check_words_choose_fp.py - test songs, 1 Jan 2027. Counts RULE_words_choose_fp.md on the made-up lines of
check_words_choose.py. Written and committed before it is run. No song, no hearers."""
import itertools
from collections import Counter
import check_words_choose as M

def fp(x, T, s):
    return s * (sum(x[T:]) / len(x[T:]) - sum(x[:T]) / T)

c = Counter()
for a, b in M.pairs:
    for T in range(1, M.N - 1):
        c['pair-places'] += 1
        qa, qb = fp(a, T, -1), fp(b, T, -1); wa, wb = fp(a, T, 1), fp(b, T, 1)
        if abs(qa - qb) < 1e-12: c['fp tied'] += 1
        else:
            c['fp chosen'] += 1
            if (qa > qb) != (wa > wb) and abs(wa - wb) > 1e-12: c['fp swaps'] += 1
        ma, mb = M.fits(a, T, 'Q'), M.fits(b, T, 'Q')
        if ma != mb:
            c['Muse chosen under Q'] += 1
            c['fp same winner under Q'] += (qa > qb) == ma and abs(qa - qb) > 1e-12
            win, lose = (a, b) if ma else (b, a)
            if M.fits(win, T, 'W') == M.fits(lose, T, 'W'):
                c['Muse tied under W'] += 1
                c['fp parts them under W'] += abs(fp(win, T, 1) - fp(lose, T, 1)) > 1e-12
for k, v in c.items(): print(f"{k}: {v}")
print(f"fp tied share: {c['fp tied']/c['pair-places']:.3f}")
print(f"fp swaps share of chosen: {c['fp swaps']/c['fp chosen']:.3f}")
print(f"same winner as the Muse's count under Q: {c['fp same winner under Q']/c['Muse chosen under Q']:.3f}")
print(f"parts the Muse's W-ties: {c['fp parts them under W']/c['Muse tied under W']:.3f}")
