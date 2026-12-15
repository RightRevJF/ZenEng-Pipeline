"""I6 on P1: the rule file's count (PREDICTION.md), applied to p1h.py's result.json. Judging research, 15 Dec 2026.
Each pair's class comes from measure.pair_filter (song-wide), read again here exactly as dry.py reads it (both sides in
file-name order). Refuses unless PREDICTION.md, measure.py, dry.py and this file are committed and pushed (the measure's
import checks the test songs' blob)."""
import json
import os
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(os.path.dirname(os.path.dirname(HERE)), "judging_research", "run12", "experiments")]
import common12 as C12  # noqa: E402
import dry as D          # noqa: E402  (its sides() and measure M)

W6 = ["1", "2", "8", "16", "17", "19"]


def b1(rows):
    ra = sum(v == "right" for v in rows.values()); r6 = sum(rows[i] == "right" for i in W6)
    va = "passes" if ra >= 9 else ("out" if ra <= 6 else "unsettled")
    v6 = "passes" if r6 == 6 else ("out" if r6 <= 3 else "unsettled")
    return ra, va, r6, v6


def direction(a, k):
    """a, k: set-aside and kept NEG_ALIGN -> right / wrong / tie (under the page's 0.005) / unreadable"""
    if a is None or k is None:
        return "unreadable"
    return "tie" if abs(a - k) < D.M.TIE else ("right" if a > k else "wrong")


def main():
    for f in ("PREDICTION.md", "measure.py", "dry.py", "count.py"):
        if not C12._pushed_clean(os.path.join(HERE, f)):
            raise SystemExit(f"REFUSED: {f} not committed and pushed")
    res = json.load(open(os.path.join(HERE, "result.json"))); C = res["costs"]["NEG_ALIGN"]
    PL = json.load(open(os.path.join(D.P1, "PLACES.json")))
    rows = {}
    for pid, p in PL.items():
        infos = [D.M.side_info(R, b, f) for R, b, f in D.sides(p)]
        cls, why, outside = D.M.pair_filter(*infos)
        d = direction(*C[pid])
        rows[pid] = d if cls == "counted" else cls
        a, k = C[pid]
        al = "None" if a is None or k is None else f"set aside {-a:.4f} | kept {-k:.4f}"
        print(f"pair {pid:>3}: {cls} ({why}; {outside}); ALIGN {al}; {d}{'' if cls == 'counted' else ', printed, not counted'}")
    n = sum(v in ("right", "wrong") for v in rows.values())
    print(f"\ncounted pairs (seam, ALIGN differs by 0.005 or more): {n}")
    if n == 0:
        print("VERDICT: none qualify. P1 cannot read I6, and that is no pass.")
    else:
        ra, va, r6, v6 = b1(rows)
        print(f"VERDICT (B1, a pair not counted is not right): all 11 {ra} right -> {va}; writer's six {r6} of 6 -> {v6}")
    json.dump(rows, open(os.path.join(HERE, "count.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
