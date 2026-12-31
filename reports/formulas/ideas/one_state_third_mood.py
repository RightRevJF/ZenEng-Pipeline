"""A third MOOD, built blind, for arrow of time's page 2 (asked 31 Dec 10:55 ET; the maintainer,
11:12: "formulas builds a third MOOD blind, as asked, and the forecast is written before the
run").  Letters for lines; no song opened.

THE PAGE: clash = log2[P(song | ECHO) / P(song | MOOD)].  ECHO: a line comes back because it
was sung.  MOOD: it comes back because this is that sort of stretch.  The page's first MOOD
let no old line return after a change; its second starts afresh at each change and forgets
the stretches before.  It asks for a third, "by your own lights", and whether the round and
the patchwork stay under nothing and what the top form of eight becomes.

MY MOOD, fixed here before anything is run:
  A song goes in stretches, and A SORT OF STRETCH CAN COME AGAIN.  (The page's own fault 4: a
  verse and its refrain ought to be two sorts, each met more than once.)
  1. At each join the stretch ends with chance s (as on the page).
  2. The stretches are shared out among sorts by the even-handed law for sharing things out
     when the number of sorts is not known beforehand (Ewens' law, weight nu): a sharing with
     b sorts of sizes m_1..m_b among k stretches has chance
            nu^b * (m_1 - 1)! ... (m_b - 1)! / [nu (nu + 1) ... (nu + k - 1)].
     It does not care in what order the stretches come.
  3. Each sort has one fair hearer (theta over K lines, as on the page) who hears every line
     of every stretch of that sort, and for whom their order counts for nothing.
  So he works out where the joins were AND which stretches were of one sort.
  Settings: s = 0.2, theta = 1, K = 16 (the page's), nu = 1.  Side settings, also fixed now:
  nu = 4 and nu = 1/4.  ECHO is the page's own, rebuilt from its words and formula.

FORECASTS (written 31 Dec 11:4x ET, before any run; nu = 1 unless said):
  F1  proved: my MOOD has no arrow.  P(form) = P(form backwards) on all 4,140 forms of eight.
  F2  the loop stays under nothing.  A A B A stays above nothing, within 0.3 of the page's +0.41.
  F3  THE ALL-NEW DOES NOT STAY UNDER: eight different lines come out ABOVE nothing (I reckon
      +0.5 to +3).  The page's proof is of its own MOOD, who may start afresh for nothing.
  F4  the patchwork A A B B C C D D does not stay under either: above nothing.
      The round A B C A B C A B stays under nothing.  Blocks A A A A B B B B stay under.
  F5  the top form of eight is no longer A A B A C A D A, and it has at least five different
      lines.
  F6  at nu = 4 (a new sort is cheap) the all-new and the patchwork are lower than at nu = 1;
      at nu = 1/4 they are higher.

RESULT: (to be written after the one run)
"""
import math
from collections import defaultdict

def forms(n):
    def rec(prefix, k):
        if len(prefix) == n:
            yield tuple(prefix); return
        for c in range(k + 1):
            yield from rec(prefix + [c], max(k, c + 1))
    yield from rec([0], 1)

def echo(x, s, th, K):
    al = th / K; L = 0.0
    for t, c in enumerate(x):
        q = 0.0; n = 0
        for r in range(t + 1):
            if r and x[t - r] == c: n += 1
            w = 1.0 if t == 0 else (s * (1 - s) ** r if r < t else (1 - s) ** t)
            q += w * (n + al) / (r + th)
        L += math.log2(q)
    return L

def urn(counts, th, K):
    al = th / K; p = 1.0; n = 0
    for c in counts:
        for i in range(c):
            p *= (i + al) / (n + th); n += 1
    return p

def mood3(x, s, th, K, nu):
    n = len(x); tot = 0.0
    for cuts in range(1 << (n - 1)):
        segs = []; start = 0
        for j in range(n - 1):
            if cuts >> j & 1: segs.append((start, j + 1)); start = j + 1
        segs.append((start, n)); k = len(segs)
        pc = s ** (k - 1) * (1 - s) ** (n - k)
        # urn value for every set of stretches
        U = [1.0] * (1 << k)
        for S in range(1, 1 << k):
            cnt = defaultdict(int)
            for i in range(k):
                if S >> i & 1:
                    for t in range(*segs[i]): cnt[x[t]] += 1
            U[S] = urn(cnt.values(), th, K) * nu * math.factorial(bin(S).count("1") - 1)
        F = [0.0] * (1 << k); F[0] = 1.0
        for S in range(1, 1 << k):
            low = S & -S; rest = S ^ low; sub = rest; acc = 0.0
            while True:
                acc += U[sub | low] * F[rest ^ sub]
                if sub == 0: break
                sub = (sub - 1) & rest
            F[S] = acc
        rising = 1.0
        for i in range(k): rising *= nu + i
        tot += pc * F[(1 << k) - 1] / rising
    return math.log2(tot)

def name(f): return " ".join("ABCDEFGH"[c] for c in f)
def L(sx): return tuple("ABCDEFGHR".index(c) for c in sx)

def main():
    s, th, K = 0.2, 1.0, 16
    cases = ["AAAAAAAA", "ABCABCAB", "ABCDEFGH", "AABBCCDD", "AAAABBBB", "AABA", "ABCA", "ABAC", "ABAA", "AABACADA", "ARBRCRDR"]
    page = {"AAAAAAAA": -0.85, "ABCABCAB": -0.84, "ABCDEFGH": -1.19, "AABBCCDD": -0.99, "AAAABBBB": -1.07,
            "AABA": 0.41, "ABCA": 0.58, "ABAC": 0.34, "ABAA": 0.17, "AABACADA": 2.00, "ARBRCRDR": 1.49}
    for nu in (1.0, 4.0, 0.25):
        print(f"nu = {nu}:", {c: round(echo(L(c), s, th, K) - mood3(L(c), s, th, K, nu), 2) for c in cases})
    print("the page's:", page)
    fs = list(forms(8)); nu = 1.0
    m = {f: mood3(f, s, th, K, nu) for f in fs}
    canon = lambda f: tuple({c: i for i, c in enumerate(dict.fromkeys(f))}[c] for c in f)
    print(f"F1 greatest |mood(form) - mood(backwards)|: {max(abs(m[f] - m[canon(f[::-1])]) for f in fs):.1e}")
    cl = sorted(((echo(f, s, th, K) - m[f], f) for f in fs), reverse=True)
    print("F5 top six of eight:"); [print(f"     {v:+.2f}  {name(f)}") for v, f in cl[:6]]
    print("   lowest three:", [(round(v, 2), name(f)) for v, f in cl[-3:]])
    rank = {f: i + 1 for i, (v, f) in enumerate(cl)}
    print("   A A B A C A D A stands at place", rank[L("AABACADA")], "of", len(cl), "; above nothing:", sum(1 for v, f in cl if v > 0))

if __name__ == "__main__":
    main()
