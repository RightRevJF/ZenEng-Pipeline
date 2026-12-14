"""pr09_places.py: GROUP_SPAN at P1's places at the songs' own tempos (PREDICTION.md beside this file, committed first).

    python3 pr09_places.py [--dry]

The guard refuses, before any side is read, unless PREDICTION.md, this file, ../pr09p.py, ../pr09.py, ../BENCH.md and TEMPOS.json
are committed, unmodified and pushed on judging-research, and /home/claude/lv8 sits at the pin. --dry prints coverage only."""
import os, sys, json, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); BENCH = os.path.dirname(HERE); STUDIES = os.path.dirname(BENCH)
sys.path[:0] = [BENCH, os.path.join(STUDIES, "judging_research", "run12", "experiments")]
import common12 as C12
REF = "/home/claude/lv8"; PIN = "803a4bb6"; DRY = "--dry" in sys.argv; EPS = 1e-12
head = subprocess.run(["git", "-C", REF, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
if not head.startswith(PIN): raise SystemExit(f"REFUSED: {REF} is at {head[:8]}, not {PIN}")
if not DRY:
    for p in (os.path.join(HERE, "PREDICTION.md"), os.path.abspath(__file__), os.path.join(BENCH, "pr09p.py"), os.path.join(BENCH, "pr09.py"),
              os.path.join(BENCH, "BENCH.md"), os.path.join(STUDIES, "ears_to_notes", "P1", "TEMPOS.json")):
        if not C12._pushed_clean(p): raise SystemExit(f"REFUSED: {p} not committed, unmodified and pushed: nothing read")
import pr09p as RD
sys.path.insert(0, os.path.join(REF, "studies", "framework", "order_harmony")); import oh_measures as O
P1 = os.path.join(REF, "studies", "ears_to_notes", "P1")
WRITER6 = ["1", "2", "8", "16", "17", "19"]; NOWHERE5 = ["8", "17", "18", "19", "20"]


def ref_path(p):
    if os.path.isabs(p): p = p.replace("/home/claude/zeneng-pipeline/", "")
    for d in (P1, REF):
        f = os.path.join(d, p)
        if os.path.exists(f): return f
    return None


def main():
    PL = json.load(open(os.path.join(P1, "PLACES.json"))); out = dict(rule="PREDICTION.md", pin=PIN, dry=DRY, pairs={})
    for pid, p in PL.items():
        side = {}
        for s, bk in (("set_aside", "bars_set_aside"), ("kept", "bars_kept")):
            f = ref_path(p[s]); rec = json.load(open(f))
            A = RD.analyse(f, O.Rec(rec, None, None) if ("lead" in rec or "key" in rec) else O.Rec(rec, "C", None))
            bars0 = set()
            for ln in p["lines"]:
                b = ln.get(bk)
                if b: bars0 |= set(range(b[0] - 1, b[1]))
            side[s] = dict(file=os.path.basename(f), tempo=A["bpm"], cost={c: RD.place_cost(A, bars0, c) for c in RD.CHANNELS},
                           groups_at_place=[dict(n=g["n"], span=round(g["span"], 2), words=g["words"]) for g in A["groups"] if g["bars"] & bars0])
        out["pairs"][pid] = side
    if DRY:
        print({pid: {s: (v["file"], v["tempo"], len(v["groups_at_place"])) for s, v in sd.items()} for pid, sd in out["pairs"].items()}); return
    V = {}
    for c in RD.CHANNELS:
        per = {}
        for pid, sd in out["pairs"].items():
            ca, ck = sd["set_aside"]["cost"][c], sd["kept"]["cost"][c]
            per[pid] = dict(set_aside=ca, kept=ck, right=bool(ca is not None and ck is not None and ca - ck > EPS),
                            tie=bool(ca is not None and ck is not None and abs(ca - ck) <= EPS))
        ra = sum(x["right"] for x in per.values()); r6 = sum(per[i]["right"] for i in WRITER6); r5 = sum(per[i]["right"] for i in NOWHERE5)
        V[c] = dict(per=per, all=f"{ra} of {len(per)}", writer6=f"{r6} of 6", nowhere5=f"{r5} of 5", ties=sum(x["tie"] for x in per.values()),
                    verdict_all="passes" if ra >= 9 else ("out" if ra <= 6 else "unsettled"),
                    verdict_writer6="passes" if r6 == 6 else ("out" if r6 <= 3 else "unsettled"))
    out["B1"] = V
    json.dump(out, open(os.path.join(HERE, "result.json"), "w"), indent=1, default=list)
    for c in RD.CHANNELS:
        print(c, V[c]["all"], V[c]["verdict_all"], "| writer6", V[c]["writer6"], V[c]["verdict_writer6"], "| nowhere5", V[c]["nowhere5"], "| ties", V[c]["ties"])
        for pid, x in V[c]["per"].items():
            print(f"   pair {pid:>3}: set aside {x['set_aside']:.3f}  kept {x['kept']:.3f}  {'RIGHT' if x['right'] else ('tie' if x['tie'] else 'wrong')}")
    for s in ("set_aside", "kept"):
        print("song 45,", s, [(g["span"], g["words"]) for g in out["pairs"]["19"][s]["groups_at_place"]])


if __name__ == "__main__":
    main()
