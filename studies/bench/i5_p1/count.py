"""I5 on P1: the rule file's count (PREDICTION.md), applied to p1h.py's result.json. Judging research, 15 Dec 2026.
Each pair's class comes from measure.pair_filter, read again here exactly as dry.py reads it (both sides in file-name
order). Refuses unless PREDICTION.md, measure.py, dry.py and this file are committed and pushed (the measure's import
checks the test songs' blobs)."""
import json
import os
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(os.path.dirname(os.path.dirname(HERE)), "judging_research", "run12", "experiments")]
import common12 as C12  # noqa: E402
import dry as D          # noqa: E402  (its sides() and measure M)

EPS = 1e-12
W6 = ["1", "2", "8", "16", "17", "19"]


def b1(rows):
    ra = sum(v == "right" for v in rows.values()); r6 = sum(rows[i] == "right" for i in W6)
    va = "passes" if ra >= 9 else ("out" if ra <= 6 else "unsettled")
    v6 = "passes" if r6 == 6 else ("out" if r6 <= 3 else "unsettled")
    return ra, va, r6, v6


def side_dir(a, k):
    """a, k: set-aside and kept cost (higher worse) -> right / wrong / tie / unreadable"""
    if a is None or k is None:
        return "unreadable"
    return "tie" if abs(a - k) <= EPS else ("right" if a - k > EPS else "wrong")


def main():
    for f in ("PREDICTION.md", "measure.py", "dry.py", "count.py"):
        if not C12._pushed_clean(os.path.join(HERE, f)):
            raise SystemExit(f"REFUSED: {f} not committed and pushed")
    res = json.load(open(os.path.join(HERE, "result.json"))); C = res["costs"]
    PL = json.load(open(os.path.join(D.P1, "PLACES.json")))
    rows, sq_agree, q = {}, 0, 0
    for pid, p in PL.items():
        infos = [D.M.side_info(R, b, f) for R, b, f in D.sides(p)]
        cls, why = D.M.pair_filter(*infos)
        lb = "n/a" if None in infos else ("equal" if D.M.line_breaks_equal(*infos) else "differ")
        ch = {"counted CO": "CO", "counted AVOID": "NEG_AVOID"}.get(cls)
        d = side_dir(*C[ch][pid]) if ch else None
        rows[pid] = d if ch else cls
        if cls == "counted CO" and d in ("right", "wrong"):
            q += 1; sq_agree += side_dir(*C["CO_SQ"][pid]) == d
        vals = "  ".join(f"{c} {C[c][pid][0]} | {C[c][pid][1]}" for c in ("CO", "CO_MIN", "E", "CO_SQ", "NEG_AVOID"))
        print(f"pair {pid:>3}: {cls} ({why}); line breaks {lb}; {'counted: ' + d if ch else 'not counted'}\n"
              f"      set aside | kept: {vals}")
    n = sum(v in ("right", "wrong") for v in rows.values())
    print(f"\ncounted pairs (right or wrong): {n}")
    if n == 0:
        print("VERDICT: none qualify. P1 cannot read I5, and that is no pass.")
    else:
        ra, va, r6, v6 = b1(rows)
        print(f"VERDICT (B1, a pair not counted is not right): all 11 {ra} right -> {va}; writer's six {r6} of 6 -> {v6}")
        print(f"beside: CO_SQ orders {sq_agree} of {q} counted CO pairs as CO does")
    json.dump(rows, open(os.path.join(HERE, "count.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
