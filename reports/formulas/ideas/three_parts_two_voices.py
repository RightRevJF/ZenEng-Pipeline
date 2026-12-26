"""The split of BUILD_11 with a line underneath (BUILD_11, section 6a). Formulas window, 26 Dec 2026.
MADE-UP tunes only (those of BUILD_8 to BUILD_10); it opens no song. It only calls under_line_votes.py.
For the tune's lines:  NEW = SPARED BY THE TUNE'S OWN EARLIER LINES + SPARED BY THE UNDER-LINE + STILL PAID
  spared by its own lines = NEW - Paid(tune alone);  spared by the under-line = Paid(tune alone) - Paid(tune, under-line sounding)
The under-line is the cheapest in all (BUILD_9); what it costs itself is given beside.
Run: python3 three_parts_two_voices.py
"""
import random, statistics as st
from math import log2
import bass_line_count as B
import under_line_votes as U

if __name__ == "__main__":
    md = st.median
    print("%-10s | new | spared by its own lines | spared by the under-line: on new lines, on returns | still paid | the under-line costs" % "plan")
    for plan in ("ABCDABCD", "ABACABAD", "ABABCDCD", "AABBCCDD", "ABBACDDC", "ABCDDCBA"):
        B.PLAN = U.PLAN = plan; B._under.clear(); rows = []
        for s in range(60):
            K, ends = B.make(random.Random(5000 + s)); tb = B.tune_lines(K); pr0, q, m = B.note_prices(K, None)
            alone = U.both(tb, [((1, 8.0),)] * 8, lambda x: pr0[x], log2(q) + log2(m), votes=False)[0]
            a, out = U.study(K); best = out[0]; pt, pu = best["rows"][best["way"]]
            new = [pr0[t] for t in tb]; ret = [plan.index(plan[i]) < i for i in range(8)]
            rows.append((sum(new), sum(new) - sum(alone), sum(alone[i] - pt[i] for i in range(8) if not ret[i]), sum(alone[i] - pt[i] for i in range(8) if ret[i]), sum(pt), sum(pu)))
        f = lambda k: md([r[k] for r in rows]); pc = lambda k: 100 * md([r[k] / r[0] for r in rows])
        print("%-10s | %.1f | %.1f (%.0f%%) | %.1f, %.1f (%.0f%% together) | %.1f (%.0f%%) | %.1f" % (plan, f(0), f(1), pc(1), f(2), f(3), 100 * md([(r[2] + r[3]) / r[0] for r in rows]), f(4), pc(4), f(5)))
