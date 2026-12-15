"""I4 on P1: the rule file's count (PREDICTION.md), applied to p1h.py's result.json. Judging research, 15 Dec 2026.
Refuses unless PREDICTION.md, measure.py, this file and result.json's harness are committed and pushed, and the read-only
worktree /home/claude/mainro is at the main commit the rule names."""
import json
import os
import subprocess
import sys
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), "judging_research", "run12", "experiments"))
import common12 as C12  # noqa: E402

MAIN_PIN = "dc96f0be"
W6 = ["1", "2", "8", "16", "17", "19"]


def tail(k, n):
    return sum(comb(n, j) for j in range(k, n + 1)) / 2 ** n


def verdict(right, wrong):
    q = right + wrong
    if q <= 4:
        return "no reading"
    if tail(right, q) <= 0.05:
        return "passes"
    if tail(wrong, q) <= 0.05:
        return "out"
    return "unsettled"


def selftest():
    assert verdict(4, 0) == "no reading" and verdict(5, 0) == "passes" and verdict(0, 5) == "out"
    assert verdict(4, 1) == "unsettled" and verdict(8, 1) == "passes" and verdict(7, 2) == "unsettled"
    print("count selftest: 3 of 3 (made-up counts)")


def main():
    selftest()
    for f in ("PREDICTION.md", "measure.py", "count.py"):
        if not C12._pushed_clean(os.path.join(HERE, f)):
            raise SystemExit(f"REFUSED: {f} not committed and pushed")
    h = subprocess.run(["git", "-C", "/home/claude/mainro", "rev-parse", "HEAD"], capture_output=True, text=True).stdout
    if not h.startswith(MAIN_PIN):
        raise SystemExit(f"REFUSED: /home/claude/mainro at {h[:8]}, not {MAIN_PIN}")
    res = json.load(open(os.path.join(HERE, "result.json")))
    lead, nts = res["costs"]["lead"], res["costs"]["approach_notes"]
    rows = {}
    for pid, (a, k) in lead.items():
        na, nk = nts[pid]
        if a is None or k is None:
            rows[pid] = "unreadable"
        elif abs(a - k) <= 1e-12:
            rows[pid] = "tie"
        elif na != nk:
            rows[pid] = "apart (" + ("kept longer lead" if k < a else "set aside longer lead") + f"; approach notes {na:.0f} vs {nk:.0f})"
        else:
            rows[pid] = "right" if k < a else "wrong"
    for ids, name in ((list(lead), "all"), (W6, "writer's six")):
        r = sum(rows[i] == "right" for i in ids); w = sum(rows[i] == "wrong" for i in ids)
        print(f"{name}: counted {r + w} (right {r}, wrong {w}) -> {verdict(r, w)}")
    for pid, v in rows.items():
        a, k = lead[pid]
        print(f"  pair {pid:>3}: lead set aside {'-' if a is None else -a:.4}  kept {'-' if k is None else -k:.4}  {v}"
              if a is not None and k is not None else f"  pair {pid:>3}: {v}")
    json.dump(rows, open(os.path.join(HERE, "count.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
