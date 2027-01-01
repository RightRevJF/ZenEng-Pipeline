"""Judging research, 1 Jan 2027, 18:17 pass: door F's count (test songs, 14:37, at b3f86a8a) read as a hostile reader.
Reads only test songs' derived files on main (studies/math_checks_test_songs/kept_songs/per_song.json and results.json). No PDMX
file or score is fetched or opened. The van Elteren test is recomputed with my own code (scipy ranks), not theirs.

FORECASTS, committed and pushed before the first run:
  D1  60 JOINED and 60 SOLO; mean G +0.051 and -0.037; 36 and 28 above nought: reproduced.
  D2  van Elteren z for "G larger in SOLO", by genre, weight 1/(n+1), ties mid-ranked, normal approximation: -1.26 to two decimals.
  D3  "other classical" holds at least 85 of the 120 songs; the other three genres together hold under 35.
  D4  the sign of G agrees with the sign of (mean step of V - mean step of R) in fewer than two songs in three: dear share (how much a
      line rises) and step size (how far it moves) are not one "plainness".
  D5  the returning line is not the plainer in most JOINED songs by dear share alone beyond chance: 36 of 60 above nought has a
      two-sided sign-test p above .05.
  D6  without weights (plain Mann-Whitney over all 120), the two-sided p is above .05 as well.
  D7  JOINED songs have more lines on average than SOLO (14.4 against 12.3) and more distinct returning lines (n_R).
All beyond D1 and D2 are descriptions of a result already read, not tests; none changes door F's verdict, which is the rule's.
"""
import json, math, subprocess, sys
from collections import Counter, defaultdict
from scipy.stats import rankdata, mannwhitneyu, binomtest, norm

repo = sys.argv[1]
get = lambda p: json.loads(subprocess.run(["git", "-C", repo, "show", f"origin/main:studies/math_checks_test_songs/kept_songs/{p}"], capture_output=True, text=True, check=True).stdout)
ps, res = get("per_song.json"), get("results.json")
S = ps["songs"]; print("per_song keys:", list(ps.keys()))
J = [s for s in S if s["kind"] == "JOINED"]; O = [s for s in S if s["kind"] == "SOLO"]
m = lambda xs: sum(xs) / len(xs)
print(f"D1: n J {len(J)} S {len(O)}; mean G J {m([s['G'] for s in J]):+.4f} S {m([s['G'] for s in O]):+.4f}; above nought J {sum(s['G'] > 0 for s in J)} S {sum(s['G'] > 0 for s in O)}")
print("   results.json:", res["reported_mean_G"], res["reported_G_above_nought"])

st = defaultdict(lambda: {"SOLO": [], "JOINED": []})
for s in S: st[s["genre"]][s["kind"]].append(s["G"])
T = E = V = 0.0
for g, d in st.items():
    a, b = d["SOLO"], d["JOINED"]; n1, n2 = len(a), len(b)
    if not n1 or not n2: continue
    r = rankdata(a + b); w = 1.0 / (n1 + n2 + 1); N = n1 + n2
    Wa = sum(r[:n1]); ties = Counter(a + b).values(); tc = sum(t ** 3 - t for t in ties)
    T += w * Wa; E += w * n1 * (N + 1) / 2; V += w * w * n1 * n2 / 12 * ((N + 1) - tc / (N * (N - 1)))
    print(f"   genre {g}: SOLO {n1}, JOINED {n2}; mean G S {m(a):+.3f} J {m(b):+.3f}")
z = (T - E) / math.sqrt(V)
print(f"D2: my z = {z:.4f}, one-sided p {1 - norm.cdf(z):.4f}, two-sided {2 * (1 - norm.cdf(abs(z))):.4f}; theirs {res['van_elteren_SOLO_larger']}")
gc = Counter(s["genre"] for s in S); print("D3: by genre:", dict(gc))
agree = [s for s in S if s["G"] != 0 and (s["step_V"] - s["step_R"]) != 0]
k = sum((s["G"] > 0) == (s["step_V"] - s["step_R"] > 0) for s in agree)
print(f"D4: sign of G agrees with sign of (step V - step R) in {k} of {len(agree)} ({k / len(agree):.2f})")
for grp, nm in ((J, "JOINED"), (O, "SOLO")):
    a = [s for s in grp if s["G"] != 0 and s["step_V"] != s["step_R"]]
    print(f"    {nm}: {sum((s['G'] > 0) == (s['step_V'] > s['step_R']) for s in a)} of {len(a)}; R smaller steps in {sum(s['step_R'] < s['step_V'] for s in grp)} of {len(grp)}; mean step R {m([s['step_R'] for s in grp]):.2f} V {m([s['step_V'] for s in grp]):.2f}")
for grp, nm in ((J, "JOINED"), (O, "SOLO")):
    pos = sum(s["G"] > 0 for s in grp); nz = sum(s["G"] != 0 for s in grp)
    print(f"D5: {nm} G above nought {pos} of {nz} non-zero; sign test two-sided p {binomtest(pos, nz).pvalue:.3f}; G exactly nought in {len(grp) - nz}")
u = mannwhitneyu([s["G"] for s in O], [s["G"] for s in J], alternative="two-sided")
print(f"D6: plain Mann-Whitney two-sided p {u.pvalue:.3f}")
print(f"D7: mean lines J {m([s['n_lines'] for s in J]):.2f} S {m([s['n_lines'] for s in O]):.2f}; mean n_R J {m([s['n_R'] for s in J]):.2f} S {m([s['n_R'] for s in O]):.2f}; mean n_V J {m([s['n_V'] for s in J]):.2f} S {m([s['n_V'] for s in O]):.2f}")
print("   dear_R mean J {:.3f} S {:.3f}; dear_V mean J {:.3f} S {:.3f}".format(m([s['dear_R'] for s in J]), m([s['dear_R'] for s in O]), m([s['dear_V'] for s in J]), m([s['dear_V'] for s in O])))
sm = [s for s in S if s["n_R"] == 1]; print(f"   songs whose G rests on one returning line: J {sum(s['kind'] == 'JOINED' for s in sm)}, S {sum(s['kind'] == 'SOLO' for s in sm)}")
print(f"   songs with 4 lines or fewer: J {sum(s['n_lines'] <= 4 for s in J)}, S {sum(s['n_lines'] <= 4 for s in O)}")
