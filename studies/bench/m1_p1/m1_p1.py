"""m1_p1.py: M1's repaired falsifier on P1 (PREDICTION.md beside this file, committed first).

    python3 m1_p1.py [--dry]

The guard refuses, before any side is read, unless PREDICTION.md and this file are committed, unmodified and pushed on
judging-research, and /home/claude/lv8 sits at the pin. --dry prints structure only (bars and voice notes per side)."""
import collections
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__)); BENCH = os.path.dirname(HERE); STUDIES = os.path.dirname(BENCH)
sys.path[:0] = [BENCH, os.path.join(STUDIES, "judging_research", "run12", "experiments")]
import common12 as C12  # noqa: E402

REF = "/home/claude/lv8"; PIN = "bf26ef54"; DRY = "--dry" in sys.argv
head = subprocess.run(["git", "-C", REF, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
if not head.startswith(PIN):
    raise SystemExit(f"REFUSED: {REF} is at {head[:8]}, not {PIN}")
if not DRY:
    for p in (os.path.join(HERE, "PREDICTION.md"), os.path.abspath(__file__)):
        if not C12._pushed_clean(p):
            raise SystemExit(f"REFUSED: {p} not committed, unmodified and pushed: nothing read")
import pr09  # noqa: E402
sys.path.insert(0, os.path.join(REF, "studies", "framework", "order_harmony"))
import oh_measures as O  # noqa: E402

P1 = os.path.join(REF, "studies", "ears_to_notes", "P1")
WRITER6 = ["1", "2", "8", "16", "17", "19"]


def ref_path(p):
    if os.path.isabs(p):
        p = p.replace("/home/claude/zeneng-pipeline/", "")
    for d in (P1, REF):
        f = os.path.join(d, p)
        if os.path.exists(f):
            return f
    return None


def rec(f):
    r = json.load(open(f))
    return O.Rec(r, None, None) if ("lead" in r or "key" in r) else O.Rec(r, "C", None)


def windows(R):
    """one window per barline b: bars b and b+1. Returns [(b, start, length, content)] for windows with >= 2 notes."""
    v = pr09.voice_notes(R); out = []
    for b in range(len(R.bars) - 1):
        s, e = R.bars[b][0], R.bars[b + 1][1]
        ns = [n for n in v if s <= n["on"] < e]
        if len(ns) < 2:
            continue
        m0 = ns[0]["midi"]
        content = (e - s,) + tuple((n["on"] - s, min(n["dur"], e - n["on"]), n["midi"] - m0) for n in ns)
        out.append((b, s, e - s, content))
    return out


def unit(R):
    W = windows(R)
    by = collections.OrderedDict()
    for b, s, L, c in W:
        by.setdefault(c, []).append((b, s, L))
    if not by:
        return None
    best = max(by.items(), key=lambda kv: (len(kv[1]), -kv[1][0][1]))   # most windows; ties: earliest first window
    c, occ = best
    if len(occ) < 2:
        return None
    L = occ[0][2]
    return dict(content=c, count=len(occ), first_bars=[occ[0][0] + 1, occ[1][0] + 1],
                last_bars=[occ[-2][0] + 1, occ[-1][0] + 1], L=L,
                massed_first=(occ[1][1] - occ[0][1]) <= L, massed_last=(occ[-1][1] - occ[-2][1]) <= L)


def main():
    PL = json.load(open(os.path.join(P1, "PLACES.json")))
    if DRY:
        for pid, p in PL.items():
            print(pid, {s: (os.path.basename(ref_path(p[s])), len(rec(ref_path(p[s])).bars),
                            len(pr09.voice_notes(rec(ref_path(p[s]))))) for s in ("set_aside", "kept")})
        return
    out = dict(rule="PREDICTION.md", pin=PIN, pairs={})
    for pid, p in PL.items():
        side = {}
        for s in ("set_aside", "kept"):
            f = ref_path(p[s]); u = unit(rec(f))
            side[s] = dict(file=os.path.basename(f), unit=None if u is None else {k: v for k, v in u.items() if k != "content"},
                           _content=None if u is None else u["content"])
        a, k = side["set_aside"]["unit"], side["kept"]["unit"]
        row = dict(set_aside=a, kept=k, same_unit=bool(a and k and side["set_aside"]["_content"] == side["kept"]["_content"]))
        if a is None or k is None:
            row["status"] = "not read (a side has no unit)"
        elif a["massed_first"] == k["massed_first"]:
            row["status"] = "does not qualify"
        else:
            row["status"] = "qualifies"; row["right"] = (not k["massed_first"])
        out["pairs"][pid] = row

    def verdict(ids):
        q = [i for i in ids if out["pairs"][i]["status"] == "qualifies"]
        r = sum(out["pairs"][i]["right"] for i in q); w = len(q) - r
        v = "no reading" if not q else ("passes" if r > len(q) / 2 else ("out" if w > len(q) / 2 else "unsettled"))
        return dict(qualifying=q, right=r, wrong=w, verdict=v)
    out["all"] = verdict(list(PL)); out["writer6"] = verdict(WRITER6)
    json.dump(out, open(os.path.join(HERE, "result.json"), "w"), indent=1)
    for pid, row in out["pairs"].items():
        f = lambda u: "none" if u is None else (f"n {u['count']}, first at bars {u['first_bars']}, {'MASSED' if u['massed_first'] else 'spread'}; "
                                                 f"last two at {u['last_bars']}, {'massed' if u['massed_last'] else 'spread'}")
        print(f"pair {pid:>3}: {row['status']}{'' if 'right' not in row else (' RIGHT' if row['right'] else ' WRONG')}; same unit {row['same_unit']}")
        print(f"     set aside: {f(row['set_aside'])}")
        print(f"     kept:      {f(row['kept'])}")
    print("ALL:", out["all"]); print("WRITER6:", out["writer6"])


if __name__ == "__main__":
    main()
