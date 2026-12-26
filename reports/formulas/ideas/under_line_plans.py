"""The line underneath, under five plans of lines (BUILD_10_the_under_line_and_the_plan.md). Formulas window, 25 Dec 2026.

MADE-UP tunes only, by the rule and seeds of bass_line_count.py; it opens no song. No table of chords.
It only calls under_line_votes.study with other plans of the same four kinds of line. For each plan, 60 tunes:
what the tune's four returning lines cost when the tune is heard alone (what its own order leaves unforetold),
what the cheapest under-line is (how many notes, which kinds share a note), which voice is heard first, and what the
pairs' votes are worth.
Run: python3 under_line_plans.py
"""
import random, statistics as st, collections
import bass_line_count as B
import under_line_votes as U

PLANS = ("ABACABAD", "ABCDABCD", "AABBCCDD", "ABABCDCD", "ABBACDDC", "ABCDDCBA")
def shape(o): return " ".join("".join(b) for b in o["part"])
if __name__ == "__main__":
    md = st.median
    for plan in PLANS:
        B.PLAN = U.PLAN = plan; B._under.clear(); res = []
        for s in range(60):
            K, ends = B.make(random.Random(5000 + s)); alone, out = U.study(K)
            tb = B.tune_lines(K); pr0, q, m = B.note_prices(K, None); from math import log2
            pt = U.both(tb, [((1, 8.0),)] * 8, lambda x: pr0[x], log2(q) + log2(m), votes=False)[0]; ret = sum(pt[i] for i in range(8) if plan.index(plan[i]) < i)
            res.append(dict(ret=ret, alone=alone, best=out[0], silent=min(out, key=lambda o: o["apart"]), one=[o for o in out if o["n"] == 1][0]))
        nn = collections.Counter(x["best"]["n"] for x in res); sh = collections.Counter(shape(x["best"]) for x in res); wy = collections.Counter(x["best"]["way"] for x in res)
        ns = collections.Counter(x["silent"]["n"] for x in res)
        print("== %s" % plan)
        print("   in all (medians): the tune alone %.1f; one note held %.1f; cheapest under-line, pairs silent %.1f; pairs voting %.1f; the votes are worth %.2f" % (
              md([x["alone"] for x in res]), md([x["one"]["tot"] for x in res]), md([x["silent"]["apart"] for x in res]), md([x["best"]["tot"] for x in res]), md([x["silent"]["apart"] - x["best"]["tot"] for x in res])))
        retv = [x["ret"] - sum(x["best"]["rows"][x["best"]["way"]][0][i] for i in range(8) if plan.index(plan[i]) < i) for x in res]
        print("   the four returning lines, tune alone: %.2f bits; with the cheapest under-line: %.2f" % (md([x["ret"] for x in res]), md([x["ret"] for x in res]) - md(retv)))
        print("   notes in the cheapest under-line (pairs voting): " + "; ".join("%d: %d tunes" % (k, nn[k]) for k in sorted(nn)) + " | pairs silent: " + "; ".join("%d: %d" % (k, ns[k]) for k in sorted(ns)))
        print("   which kinds share a note, most often: " + "; ".join("[%s] %d" % (k, v) for k, v in sh.most_common(4)))
        print("   heard first: " + "; ".join("%s %d" % (k, v) for k, v in wy.most_common()))
