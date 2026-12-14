"""p1h.py: the P1 harness. Any measure, read at the writer's places, set aside against kept, in one command.
(Judging research, 14 Dec 2026; coord/ORDER_never_idle.md, queue item 4.)

    python3 p1h.py <folder> [--dry]
    python3 p1h.py --reproduce <folder of record> <measure.py>     (an adapter for a reading already of record)

<folder> holds:
  PREDICTION.md   the rule file, committed and pushed first. It must name the lv8 pin as "PIN: <8 hex>" on a line of its own.
  measure.py      the reading. It defines
                    cost(R, bars0, sec, fname) -> float or None
                  R is oh_measures.Rec of one side; bars0 the place's bars (0-based set) on that side; sec(tick) the side's
                  clock in seconds from TEMPOS.json (pr09p.clock); fname the record's file name. Higher cost = worse, by the
                  measure's own principle. None = the side cannot be read at the place.
                  Optional: CHANNELS = (names...) and cost returning a dict {name: float or None}; the first is of record.

What it does, exactly as the bench (BENCH.md, B1) and pr09_places.py do:
  places   studies/ears_to_notes/P1/PLACES.json at the pin, each side at its own bars (1-based, inclusive)
  right    set aside's cost above kept's by more than 1e-12; tie within 1e-12; unreadable if either is None
  verdict  all 11: passes at 9 or more right, out at 6 or fewer, else unsettled
           the writer's six (1, 2, 8, 16, 17, 19): passes at 6 of 6, out at 3 or fewer, else unsettled
           (a rule file may set its own count rule; then this verdict is a print and the file's rule decides)
  writes   <folder>/result.json, and prints a line per pair.

The guard refuses before any side is read unless PREDICTION.md, measure.py and this file are committed, unmodified and pushed
on judging-research, and /home/claude/lv8 sits at the pin PREDICTION.md names. --dry prints structure only (files, bars,
tempo) and never calls the measure. --reproduce reads a measure whose rule file and RESULT.md are already committed (a
reading already of record), writes nothing, and prints NOT OF RECORD."""
import importlib.util
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__)); STUDIES = os.path.dirname(HERE)
sys.path[:0] = [HERE, os.path.join(STUDIES, "judging_research", "run12", "experiments")]
import common12 as C12  # noqa: E402

REF = "/home/claude/lv8"; EPS = 1e-12
WRITER6 = ["1", "2", "8", "16", "17", "19"]


def _head():
    return subprocess.run(["git", "-C", REF, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()


def _load(path):
    spec = importlib.util.spec_from_file_location("p1h_measure", path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def verdict_all(r):
    return "passes" if r >= 9 else ("out" if r <= 6 else "unsettled")


def verdict_w6(r):
    return "passes" if r == 6 else ("out" if r <= 3 else "unsettled")


def b1(per):
    """per: {pid: (set_aside cost, kept cost)} -> counts and verdicts (BENCH.md's B1)."""
    rows = {}
    for pid, (a, k) in per.items():
        if a is None or k is None:
            rows[pid] = "unreadable"
        elif a - k > EPS:
            rows[pid] = "right"
        elif abs(a - k) <= EPS:
            rows[pid] = "tie"
        else:
            rows[pid] = "wrong"
    ra = sum(v == "right" for v in rows.values()); r6 = sum(rows.get(i) == "right" for i in WRITER6)
    return dict(rows=rows, all=f"{ra} of {len(rows)}", verdict_all=verdict_all(ra), writer6=f"{r6} of 6", verdict_writer6=verdict_w6(r6),
                ties=sum(v == "tie" for v in rows.values()), unreadable=sum(v == "unreadable" for v in rows.values()))


def selftest():
    t = b1({"1": (1.0, 0.0), "2": (0.0, 1.0), "8": (0.5, 0.5), "16": (None, 0.1), "17": (2, 1), "19": (3, 1)})
    assert t["rows"] == {"1": "right", "2": "wrong", "8": "tie", "16": "unreadable", "17": "right", "19": "right"}, t
    assert t["all"] == "3 of 6" and t["writer6"] == "3 of 6" and t["verdict_writer6"] == "out" and t["ties"] == 1
    assert verdict_all(9) == "passes" and verdict_all(7) == "unsettled" and verdict_all(6) == "out"
    assert verdict_w6(6) == "passes" and verdict_w6(4) == "unsettled" and verdict_w6(3) == "out"
    print("p1h selftest: 4 of 4 passed (made-up costs only)")


def read(measure, dry=False):
    import pr09p as RD
    sys.path.insert(0, os.path.join(REF, "studies", "framework", "order_harmony")); import oh_measures as O
    P1 = os.path.join(REF, "studies", "ears_to_notes", "P1")

    def ref_path(p):
        if os.path.isabs(p):
            p = p.replace("/home/claude/zeneng-pipeline/", "")
        for d in (P1, REF):
            f = os.path.join(d, p)
            if os.path.exists(f):
                return f
        return None
    PL = json.load(open(os.path.join(P1, "PLACES.json")))
    chans = tuple(getattr(measure, "CHANNELS", ("cost",))) if measure else ("cost",)
    costs = {c: {} for c in chans}; struct = {}
    for pid, p in PL.items():
        pair = {}
        for s, bk in (("set_aside", "bars_set_aside"), ("kept", "bars_kept")):
            f = ref_path(p[s]); r = json.load(open(f))
            R = O.Rec(r, None, None) if ("lead" in r or "key" in r) else O.Rec(r, "C", None)
            bars0 = set()
            for ln in p["lines"]:
                b = ln.get(bk)
                if b:
                    bars0 |= set(range(b[0] - 1, b[1]))
            pair[s] = (os.path.basename(f), len(R.bars), sorted(bars0)[:1] + sorted(bars0)[-1:], RD.TEMPOS[os.path.basename(f)]["quarter"])
            if not dry:
                v = measure.cost(R, bars0, RD.clock(f, R), os.path.basename(f))
                v = v if isinstance(v, dict) else {chans[0]: v}
                for c in chans:
                    costs[c].setdefault(pid, [None, None])[0 if s == "set_aside" else 1] = v.get(c)
        struct[pid] = pair
    return struct, {c: b1({pid: tuple(x) for pid, x in costs[c].items()}) for c in chans} if not dry else None, costs


def main():
    if "--selftest" in sys.argv:
        selftest(); return
    if "--reproduce" in sys.argv:
        i = sys.argv.index("--reproduce"); folder, mpath = sys.argv[i + 1], sys.argv[i + 2]
        for f in ("PREDICTION.md", "RESULT.md"):
            if not C12._pushed_clean(os.path.join(folder, f)):
                raise SystemExit(f"REFUSED: {folder}/{f} is not committed and pushed: not a reading of record")
        pred = open(os.path.join(folder, "PREDICTION.md")).read()
        if _head()[:8] not in pred:
            raise SystemExit(f"REFUSED: lv8 at {_head()[:8]} is not the pin {folder}/PREDICTION.md names")
        _, V, costs = read(_load(mpath))
        print("NOT OF RECORD (a reproduction of", folder, ")")
        for c, v in V.items():
            print(c, v["all"], v["verdict_all"], "| writer6", v["writer6"], v["verdict_writer6"], "| ties", v["ties"], "| unreadable", v["unreadable"])
        return
    folder = os.path.abspath(sys.argv[1]); dry = "--dry" in sys.argv
    pred = os.path.join(folder, "PREDICTION.md"); mpath = os.path.join(folder, "measure.py")
    m = re.search(r"^PIN: ([0-9a-f]{8})\s*$", open(pred).read(), re.M)
    if not m:
        raise SystemExit("REFUSED: PREDICTION.md names no 'PIN: <8 hex>' line")
    if not _head().startswith(m.group(1)):
        raise SystemExit(f"REFUSED: {REF} is at {_head()[:8]}, not {m.group(1)}")
    if not dry:
        for p in (pred, mpath, os.path.abspath(__file__)):
            if not C12._pushed_clean(p):
                raise SystemExit(f"REFUSED: {p} not committed, unmodified and pushed: nothing read")
    struct, V, costs = read(None if dry else _load(mpath), dry)
    if dry:
        for pid, pr in struct.items():
            print(pid, pr)
        return
    out = dict(rule="PREDICTION.md", pin=m.group(1), harness="p1h.py", costs=costs, B1=V)
    json.dump(out, open(os.path.join(folder, "result.json"), "w"), indent=1)
    for c, v in V.items():
        print(c, v["all"], v["verdict_all"], "| writer6", v["writer6"], v["verdict_writer6"], "| ties", v["ties"], "| unreadable", v["unreadable"])
        for pid, r in v["rows"].items():
            a, k = costs[c][pid]
            fa = "None" if a is None else f"{a:.4f}"; fk = "None" if k is None else f"{k:.4f}"
            print(f"   pair {pid:>3}: set aside {fa}  kept {fk}  {r}")


if __name__ == "__main__":
    main()
